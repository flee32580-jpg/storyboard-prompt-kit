"""Core storyboard compiler.

Design rules learned from the 2026-12-14 live test (see
docs/qa-and-recovery.md and the README evidence table):

1. Generation prompts and director notes are strictly separated.
   Beat names and directing advice NEVER enter the generation prompt.
2. Text locks alone do not hold a face across shots. The reference-image
   workflow (character reference -> attach to every shot -> frame-check
   each shot -> re-roll drifted shots) is a required step, not a tip.
3. Four locks repeat verbatim in every shot: character, wardrobe,
   scene, prop.
4. Style/lighting wording must not contradict itself (a neon night
   market is not lit by "natural light").
5. Honest templates, no fake AI: actions come from the user or from an
   explicit genre skeleton labelled as a starting point.
"""

from __future__ import annotations

import json
import math
import os
import re
from dataclasses import asdict, dataclass, field

from .presets import GENRES, RECOVERY, TOOL_PRESETS

MAX_SHOT_SECONDS = 10
SCHEMA_VERSION = 2

_BEAT_ORDER = [
    "hook", "setup", "inciting", "turn", "midpoint", "build",
    "complication", "escalation", "climax", "payoff",
]

_BEATS: dict[str, dict[str, tuple[str, str]]] = {
    "en": {
        "hook": ("Hook", "Open on the strongest visual moment. No slow establishing shot."),
        "setup": ("Setup", "Show the character, the place, and what is at stake."),
        "inciting": ("Inciting incident", "The event that makes the old routine impossible."),
        "turn": ("Turn", "Something changes: a discovery, a decision, or a complication."),
        "midpoint": ("Midpoint", "New information reframes everything seen so far."),
        "build": ("Build", "Raise the tension with one clear action, not three."),
        "complication": ("Complication", "The plan meets resistance; the cost becomes visible."),
        "escalation": ("Escalation", "Same problem, higher stakes, less time."),
        "climax": ("Climax", "The decisive action. Everything the story promised happens here."),
        "payoff": ("Payoff", "Land the result and hold the final frame a beat longer."),
    },
    "zh": {
        "hook": ("钩子", "直接从最有画面感的一刻开始，不要慢慢铺垫。"),
        "setup": ("铺垫", "交代人物、地点，以及他正在面对什么。"),
        "inciting": ("触发事件", "让旧日常再也回不去的那件事发生。"),
        "turn": ("转折", "让事情发生变化：一个发现、一个决定，或一个麻烦。"),
        "midpoint": ("中点反转", "新信息让前面看到的一切换了含义。"),
        "build": ("推进", "只用一个清楚的动作把张力推高，不要堆三件事。"),
        "complication": ("受阻", "计划遇到阻力，代价变得看得见。"),
        "escalation": ("升级", "同一个问题，赌注更高，时间更少。"),
        "climax": ("高潮", "决定性动作。故事承诺的一切在这里兑现。"),
        "payoff": ("落点", "给出结果，最后一帧多停留一拍。"),
    },
}

_CAMERAS: dict[str, list[str]] = {
    "hook": ["medium close-up, eye-level, slow push-in",
             "extreme close-up on the key object, then tilt up to the face"],
    "setup": ["wide shot that settles into a medium shot",
              "slow lateral tracking shot revealing the location"],
    "inciting": ["medium shot, slight handheld energy, reframing on the event",
                 "over-the-shoulder shot following the action"],
    "turn": ["over-the-shoulder shot following the action",
             "slow arc from profile to three-quarter view"],
    "midpoint": ["close-up on the face, shallow depth of field, minimal movement",
                 "insert shot of the clue object, rack focus to the character"],
    "build": ["close-up on hands and face, shallow depth of field",
              "tracking shot moving with the character, steady pace"],
    "complication": ["medium shot through foreground obstruction, layered depth",
                     "low angle medium shot, character framed against the obstacle"],
    "escalation": ["faster push-in to close-up, tension in the framing",
                   "handheld medium close-up, following the decisive movement"],
    "climax": ["close-up, eye-level, hold on the decisive action without cutting",
               "medium close-up, slow push-in to the reaction"],
    "payoff": ["static medium shot, let the subject move inside the frame, hold the final frame",
               "slow pull-back to a wide shot, settling into stillness"],
}

_NEGATIVE = (
    "no readable text, no signage lettering, no subtitles burned into the image, "
    "no watermark, no logo, no extra fingers, no missing fingers, no deformed hands, "
    "no face morphing, no age change, no facial hair change, no wardrobe change, "
    "no clothing colour change, no prop transformation, no duplicate character, "
    "no jump cut inside the shot, no camera teleport"
)

_META_LEAK_WORDS = ("beat:", "hook —", "direction:", "director")

_CONTRADICTIONS = [
    (("night", "neon", "夜市", "霓虹", "夜晚", "深夜"),
     ("natural light", "daylight", "sunlight", "阳光", "日光", "白天"),
     "night_vs_daylight"),
    (("anime", "cartoon", "动漫", "卡通", "二次元"),
     ("photorealistic", "live-action", "realistic texture", "真人实拍", "写实照片"),
     "anime_vs_photoreal"),
    (("ancient", "period drama", "wuxia", "古风", "古代", "江湖"),
     ("smartphone", "neon sign", "led screen", "手机", "霓虹灯牌"),
     "period_vs_modern"),
    (("black and white", "monochrome", "黑白"),
     ("vivid colour", "vivid color", "saturated neon", "高饱和", "色彩鲜艳"),
     "mono_vs_vivid"),
]


def beat_sequence(count: int) -> list[str]:
    """Sane beat keys for ``count`` shots: hook first, payoff last, setup
    never after the turn, climax immediately before payoff, monotonic
    stage order (escalation may repeat for long boards)."""
    if count < 1:
        raise ValueError("count must be positive")
    table = {
        1: ["hook"],
        2: ["hook", "payoff"],
        3: ["hook", "turn", "payoff"],
        4: ["hook", "setup", "climax", "payoff"],
        5: ["hook", "setup", "turn", "build", "payoff"],
        6: ["hook", "setup", "turn", "build", "climax", "payoff"],
        7: ["hook", "setup", "turn", "build", "complication", "climax", "payoff"],
        8: ["hook", "setup", "inciting", "turn", "build", "complication", "climax", "payoff"],
        9: ["hook", "setup", "inciting", "turn", "midpoint", "build",
            "complication", "climax", "payoff"],
        10: ["hook", "setup", "inciting", "turn", "midpoint", "build",
             "complication", "escalation", "climax", "payoff"],
    }
    if count in table:
        return list(table[count])
    middle = ["setup", "inciting", "turn", "midpoint", "build", "complication"]
    return ["hook"] + middle + ["escalation"] * (count - 9) + ["climax", "payoff"]


def _lighting_for(style: str, scene_lock: str) -> str:
    text = f"{style} {scene_lock}".lower()
    if any(w in text for w in ("night", "neon", "夜市", "霓虹", "夜晚", "lantern", "灯笼")):
        return "warm practical night lighting from bulbs and lanterns, deep shadows"
    if any(w in text for w in ("morning", "dawn", "sunrise", "清晨", "黎明", "golden hour", "黄昏")):
        return "soft golden-hour natural light"
    if any(w in text for w in ("daylight", "daytime", "白天", "office", "办公室")):
        return "soft diffused daylight from practical sources"
    if any(w in text for w in ("suspense", "悬疑", "low-key", "shadow", "阴影")):
        return "low-key cinematic lighting, controlled shadows"
    return "soft cinematic lighting, realistic texture"


@dataclass
class Shot:
    index: int
    duration_seconds: float
    beat: str
    beat_key: str
    direction: str
    camera: str
    action: str
    prompt: str
    negative_prompt: str = _NEGATIVE
    dialogue: str = ""
    subtitle: str = ""
    first_frame: str = ""
    last_frame: str = ""
    generation_instruction: str = ""
    continuity: list[str] = field(default_factory=list)


@dataclass
class Storyboard:
    idea: str
    total_seconds: float
    shot_seconds: float
    style: str
    aspect_ratio: str
    character_lock: str
    scene_lock: str
    language: str
    shots: list[Shot]
    wardrobe_lock: str = ""
    prop_lock: str = ""
    reference_image: str = ""
    scene_reference_image: str = ""
    tool: str = "generic"
    genre: str = ""
    character_reference_prompt: str = ""
    scene_reference_prompt: str = ""
    workflow: list[str] = field(default_factory=list)
    tool_guidance: list[str] = field(default_factory=list)
    qa_checklist: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    schema_version: int = SCHEMA_VERSION

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    def to_markdown(self) -> str:
        zh = self.language == "zh"
        t = _labels(zh)
        lines = [f"# {t['title']}: {self.idea}", ""]
        lines.append(f"- {t['total']}: {self.total_seconds:g}s")
        lines.append(f"- {t['max_shot']}: {self.shot_seconds:g}s")
        lines.append(f"- {t['style']}: {self.style}")
        lines.append(f"- {t['aspect']}: {self.aspect_ratio}")
        lines.append(f"- {t['tool']}: {self.tool}")
        if self.genre:
            lines.append(f"- {t['genre']}: {self.genre}")
        for label, value in (
            (t["character_lock"], self.character_lock),
            (t["wardrobe_lock"], self.wardrobe_lock),
            (t["scene_lock"], self.scene_lock),
            (t["prop_lock"], self.prop_lock),
            (t["reference_image"], self.reference_image),
            (t["scene_reference_image"], self.scene_reference_image),
        ):
            if value:
                lines.append(f"- {label}: {value}")
        if self.warnings:
            lines += ["", f"## ⚠️ {t['warnings']}", ""]
            lines += [f"- {w}" for w in self.warnings]
        lines += ["", f"## {t['workflow']}", ""]
        lines += [f"{i}. {s}" for i, s in enumerate(self.workflow, 1)]
        lines += ["", f"## {t['character_ref']}", "",
                  f"```text\n{self.character_reference_prompt}\n```",
                  "", f"## {t['scene_ref']}", "",
                  f"```text\n{self.scene_reference_prompt}\n```"]
        if self.tool_guidance:
            lines += ["", f"## {t['tool_guidance']}", ""]
            lines += [f"- {g}" for g in self.tool_guidance]
        for shot in self.shots:
            lines += ["",
                      f"## Shot {shot.index} · {shot.beat} · {shot.duration_seconds:g}s",
                      "", f"**{t['direction']}** {shot.direction}",
                      "", f"**{t['instruction']}** {shot.generation_instruction}",
                      "", f"**Prompt:** {shot.prompt}",
                      "", f"**Negative:** {shot.negative_prompt}"]
            if shot.dialogue:
                lines += ["", f"**{t['dialogue']}** {shot.dialogue}"]
            if shot.subtitle:
                lines += ["", f"**{t['subtitle']}** {shot.subtitle}"]
            lines += ["", f"- {t['first_frame']}: {shot.first_frame}",
                      f"- {t['last_frame']}: {shot.last_frame}"]
            if shot.continuity:
                lines += ["", f"**{t['continuity']}:**"]
                lines += [f"- {item}" for item in shot.continuity]
        lines += ["", f"## {t['qa']}", ""]
        lines += [f"- [ ] {item}" for item in self.qa_checklist]
        lines += ["", t["honesty"], ""]
        return "\n".join(lines)


def _labels(zh: bool) -> dict[str, str]:
    if zh:
        return {
            "title": "分镜提示词包", "total": "总时长", "max_shot": "单镜头上限",
            "style": "风格", "aspect": "画幅", "tool": "目标工具", "genre": "题材模板",
            "character_lock": "人物锁定", "wardrobe_lock": "服装锁定",
            "scene_lock": "场景锁定", "prop_lock": "道具锁定",
            "reference_image": "角色参考图", "scene_reference_image": "场景参考图",
            "warnings": "警告（先处理再生成）",
            "workflow": "必备工作流（参考图锁定）",
            "character_ref": "角色定妆图提示词（先生成这张图）",
            "scene_ref": "场景定妆图提示词",
            "tool_guidance": "工具使用说明（通用指导，未逐一实测）",
            "direction": "导演提示（不要粘进生成框）：",
            "instruction": "生成指令：",
            "dialogue": "台词：", "subtitle": "字幕（后期加，不要烧进画面）：",
            "first_frame": "首帧", "last_frame": "尾帧",
            "continuity": "连贯性检查", "qa": "逐镜 QA 打分清单（每项 0–2 分）",
            "honesty": "> 诚实说明：纯文字锁定经 2026-12-14 实测挡不住换脸；带角色参考图复测 1 次锁住了。1 次成功不等于所有工具、所有题材都锁得住。逐镜抽帧核对，不过关就带参考图重抽这一镜，不要硬续。",
        }
    return {
        "title": "Storyboard prompt pack", "total": "Total", "max_shot": "Max shot length",
        "style": "Style", "aspect": "Aspect ratio", "tool": "Target tool",
        "genre": "Genre template",
        "character_lock": "Character lock", "wardrobe_lock": "Wardrobe lock",
        "scene_lock": "Scene lock", "prop_lock": "Prop lock",
        "reference_image": "Character reference image",
        "scene_reference_image": "Scene reference image",
        "warnings": "Warnings (fix before generating)",
        "workflow": "Required workflow (reference-image locking)",
        "character_ref": "Character reference prompt (generate this image first)",
        "scene_ref": "Scene reference prompt",
        "tool_guidance": "Tool guidance (generic, not individually tested)",
        "direction": "Direction (do not paste into the generator):",
        "instruction": "Generation instruction:",
        "dialogue": "Dialogue:", "subtitle": "Subtitle (add in post, do not burn in):",
        "first_frame": "First frame", "last_frame": "Last frame",
        "continuity": "Continuity check", "qa": "Per-shot QA checklist (score each 0-2)",
        "honesty": "> Honesty note: text-only locks were tested on 2026-12-14 and did not hold a face; one retest with a character reference image did. One success does not prove every tool or genre will hold. Frame-check every shot; re-roll drifted shots from the reference instead of chaining on.",
    }


def _workflow(zh: bool, reference_image: str) -> list[str]:
    if zh:
        steps = [
            "先用下面的角色定妆图提示词生成角色参考图，选一张脸、发型、服装都对的定下来，全程不换。",
            "再生成场景定妆图（同一地点、同一光线），作为场景参考。",
            "每一镜都带上角色参考图生成（有场景参考图也带上），把该镜 Prompt 原样粘贴，导演提示不要粘进去。",
            "逐镜生成、逐镜抽帧核对（首帧/中帧/尾帧）：脸、服装、道具、场景、手、乱码字。",
            "某一镜漂移就停在那一镜，带参考图重抽这一镜；不要拿漂移的片段续下一镜。",
            "全部通过后再剪辑，字幕后期加，不要让模型把字烧进画面。",
            "动态细节（如倒走）和音频抽帧验不了，必须人工看成片终验。",
        ]
    else:
        steps = [
            "Generate the character reference image first (prompt below); pick one face/hairstyle/outfit and never swap it mid-episode.",
            "Generate the scene reference image (same place, same light).",
            "Attach the character reference image to EVERY shot (scene reference too, if supported); paste the shot Prompt verbatim and keep director notes out.",
            "Generate one shot at a time and frame-check it (first/middle/last frame): face, wardrobe, prop, scene, hands, gibberish text.",
            "If a shot drifts, stop there and re-roll that shot from the reference; never chain the next shot from a drifted clip.",
            "Edit only after every shot passes; add subtitles in post instead of burning them in.",
            "Motion details (e.g. ticking backwards) and audio cannot be verified from stills; a human must watch the final cut.",
        ]
    if reference_image:
        steps[0] += (f"（已指定参考图：{reference_image}）" if zh
                     else f" (reference already specified: {reference_image})")
    return steps


def _qa_checklist(zh: bool, count: int) -> list[str]:
    if zh:
        items = [f"Shot {i}：脸与参考图同一人（年龄/胡须/眼镜不变）__ /2"
                 for i in range(1, count + 1)]
        items += [
            "每镜服装款式与颜色与服装锁定一致 __ /2",
            "道具是同一个物件、同一只手、没有变形 __ /2",
            "场景地理与光线前后一致 __ /2",
            "动作真的发生了，结束状态与尾帧说明一致 __ /2",
            "手部正常，无多指/缺指/畸形 __ /2",
            "无乱码字、无水印、无烧进画面的字幕 __ /2",
            "判定：任一项 0 分 = 带参考图重抽该镜；总分低于满分 70% = 整镜重抽；不要硬续下一镜",
        ]
        return items
    items = [f"Shot {i}: same person as the reference (age/facial hair/glasses unchanged) __ /2"
             for i in range(1, count + 1)]
    items += [
        "Wardrobe style and colour match the wardrobe lock in every shot __ /2",
        "Prop is the same object, same hand, no transformation __ /2",
        "Scene geography and lighting stay consistent __ /2",
        "The action actually happens; end state matches the last-frame note __ /2",
        "Hands are normal: no extra/missing fingers, no deformation __ /2",
        "No gibberish text, no watermark, no burned-in subtitles __ /2",
        "Verdict: any 0 = re-roll that shot from the reference; below 70% of max = re-roll the shot; never chain on from a failed shot",
    ]
    return items


def _reference_prompts(idea, style, aspect, character, wardrobe, scene, prop, lighting):
    char_bits = [character or "the protagonist of the story"]
    if wardrobe:
        char_bits.append(f"wearing {wardrobe}")
    character_prompt = (
        "Character reference sheet, single person, front-facing three-quarter portrait, "
        f"{', '.join(char_bits)}. Neutral expression, looking at camera, plain "
        f"uncluttered background, {lighting}, {style}, sharp facial detail, "
        f"{aspect} vertical composition. This exact face, hairstyle and outfit "
        "must stay identical in every later shot. No text, no watermark, no other people."
    )
    scene_bits = [scene or f"the main location of: {idea}"]
    if prop:
        scene_bits.append(f"with {prop} placed naturally in frame")
    scene_prompt = (
        "Scene reference image, empty location plate with no people, "
        f"{', '.join(scene_bits)}. {lighting}, {style}, {aspect} vertical "
        "composition, clear geography that later shots can match. "
        "No readable text, no signage lettering, no watermark."
    )
    return character_prompt, scene_prompt


def _collect_warnings(zh, *, style, scene_lock, character_lock, wardrobe_lock,
                      prop_lock, reference_image, actions, dialogues, count,
                      total_seconds, shot_seconds, aspect_ratio) -> list[str]:
    w: list[str] = []

    def add(en: str, zh_text: str) -> None:
        w.append(zh_text if zh else en)

    if not character_lock:
        add("No character lock: add --character (age, hair, facial hair, glasses, one signature detail).",
            "缺人物锁定：加 --character（年龄、发型、胡须、眼镜、一个标志性细节）。")
    elif len(character_lock) < 25:
        add("Character lock looks thin; add age, hairstyle, facial hair and one signature detail.",
            "人物锁定偏薄：补年龄、发型、胡须和一个标志性细节。")
    if not wardrobe_lock:
        add("No wardrobe lock: add --wardrobe (colour + garment + one detail) or clothes will drift.",
            "缺服装锁定：加 --wardrobe（颜色+款式+一个细节），否则衣服容易漂移。")
    if not scene_lock:
        add("No scene lock: add --scene so geography and light stay put.",
            "缺场景锁定：加 --scene，固定地点与光线。")
    if not prop_lock:
        add("No prop lock: add --prop naming the key object and what it is not.",
            "缺道具锁定：加 --prop，写清关键物件是什么、不是什么。")
    if not reference_image:
        add("No reference image yet: generate the character reference first and attach it to every shot. Text locks alone were tested and did not hold a face.",
            "还没有角色参考图：先生成定妆图并每镜带图。纯文字锁定实测挡不住换脸。")
    elif not os.path.exists(os.path.expanduser(reference_image)):
        add(f"Reference image path does not exist locally: {reference_image} (fine if it lives on the customer's side, check the path).",
            f"参考图路径在本地不存在：{reference_image}（若在客户那边请核对路径）。")
    if actions is None:
        add("No per-shot --action given: every shot repeats the whole idea. Write one action per shot for usable prompts.",
            "没给逐镜 --action：每镜都在重复整句想法。逐镜写动作提示词才可用。")
    if dialogues and len(dialogues) < count:
        add(f"Dialogue given for {len(dialogues)} of {count} shots; remaining shots are silent.",
            f"只给了 {len(dialogues)}/{count} 镜台词，其余镜头无台词。")
    remainder = total_seconds - shot_seconds * (count - 1)
    if count > 1 and remainder < 3:
        add(f"Last shot is only {remainder:g}s; consider rounding the total length.",
            f"最后一镜只有 {remainder:g} 秒，建议把总时长取整。")
    if total_seconds > 120:
        add("Total over 120s: consider splitting into episodes; drift risk grows with shot count.",
            "总时长超过 120 秒：建议拆集，镜数越多漂移风险越高。")
    if not re.fullmatch(r"\d+:\d+", aspect_ratio or ""):
        add(f"Aspect ratio '{aspect_ratio}' is not in W:H form (e.g. 9:16).",
            f"画幅 '{aspect_ratio}' 不是 W:H 格式（如 9:16）。")
    text = f"{style} {scene_lock}".lower()
    contradiction_text = {
        "night_vs_daylight": (
            "Style/scene mixes night/neon with daylight wording; the compiler does not emit daylight wording for night scenes, but clean up the style text.",
            "风格/场景同时有夜晚霓虹和日光词；编译器不会给夜景输出日光措辞，但建议清理风格文本。"),
        "anime_vs_photoreal": (
            "Style mixes anime/cartoon with photorealistic wording; pick one rendering family.",
            "风格同时有动漫和写实照片措辞，二选一。"),
        "period_vs_modern": (
            "Style mixes period setting with modern objects; remove the anachronism unless it is intentional.",
            "风格同时有古代场景和现代物件，非有意穿越请删掉。"),
        "mono_vs_vivid": (
            "Style mixes monochrome with vivid colour wording; pick one.",
            "风格同时有黑白和高饱和措辞，二选一。"),
    }
    for group_a, group_b, key in _CONTRADICTIONS:
        if any(x in text for x in group_a) and any(x in text for x in group_b):
            en, zh_text = contradiction_text[key]
            add(en, zh_text)
    return w


def build_storyboard(
    idea: str,
    total_seconds: float = 30,
    shot_seconds: float = MAX_SHOT_SECONDS,
    style: str = "realistic live-action",
    aspect_ratio: str = "9:16",
    character_lock: str = "",
    scene_lock: str = "",
    language: str = "en",
    actions: list[str] | None = None,
    wardrobe_lock: str = "",
    prop_lock: str = "",
    dialogues: list[str] | None = None,
    subtitles: list[str] | None = None,
    reference_image: str = "",
    scene_reference_image: str = "",
    tool: str = "generic",
    genre: str = "",
) -> Storyboard:
    """Compile one idea into a reference-locked storyboard prompt pack.

    Backward compatible with v0.1 callers. New in v0.2: wardrobe/prop
    locks, dialogue/subtitle fields, reference-image workflow, tool
    presets, genre skeletons, validation warnings, QA checklist.
    """
    idea = (idea or "").strip()
    if not idea:
        raise ValueError("idea must not be empty")
    if total_seconds <= 0:
        raise ValueError("total_seconds must be positive")
    if not 0 < shot_seconds <= MAX_SHOT_SECONDS:
        raise ValueError(f"shot_seconds must be between 0 and {MAX_SHOT_SECONDS}")
    if language not in _BEATS:
        raise ValueError("language must be 'en' or 'zh'")
    if tool not in TOOL_PRESETS:
        raise ValueError(f"tool must be one of: {', '.join(sorted(TOOL_PRESETS))}")
    if genre and genre not in GENRES:
        raise ValueError(f"genre must be one of: {', '.join(sorted(GENRES))}")
    zh = language == "zh"

    character_lock = character_lock.strip()
    wardrobe_lock = wardrobe_lock.strip()
    scene_lock = scene_lock.strip()
    prop_lock = prop_lock.strip()
    style = style.strip() or "realistic live-action"
    count = math.ceil(total_seconds / shot_seconds)

    genre_used_skeleton = False
    if genre:
        preset = GENRES[genre]
        if style == "realistic live-action":
            style = preset["style"]
        if actions is None and count == 6:
            skeleton = preset["actions_zh" if zh else "actions_en"]
            actions = [a.format(idea=idea) for a in skeleton]
            genre_used_skeleton = True

    if actions is not None:
        actions = [a.strip() for a in actions]
        if len(actions) != count:
            raise ValueError(
                f"actions must give one action per shot: {count} shots, "
                f"{len(actions)} actions")
        if any(not a for a in actions):
            raise ValueError("actions must not contain empty entries")

    dialogues = [d.strip() for d in (dialogues or [])]
    if len(dialogues) > count:
        raise ValueError(
            f"dialogues must not exceed shot count: {count} shots, "
            f"{len(dialogues)} dialogues")
    subtitles = [s.strip() for s in (subtitles or [])]
    if len(subtitles) > count:
        raise ValueError(
            f"subtitles must not exceed shot count: {count} shots, "
            f"{len(subtitles)} subtitles")

    warnings = _collect_warnings(
        zh, style=style, scene_lock=scene_lock, character_lock=character_lock,
        wardrobe_lock=wardrobe_lock, prop_lock=prop_lock,
        reference_image=reference_image, actions=actions, dialogues=dialogues,
        count=count, total_seconds=total_seconds, shot_seconds=shot_seconds,
        aspect_ratio=aspect_ratio)
    if genre and count != 6 and actions is None:
        warnings.append(
            "题材骨架是 6 镜版，当前镜数不是 6，未套用骨架动作，请逐镜写 --action。"
            if zh else
            "Genre skeleton is written for 6 shots; current shot count differs, so skeleton actions were not applied. Provide --action per shot.")
    if genre_used_skeleton:
        warnings.append(
            "逐镜动作来自题材骨架模板，请按你的故事改写后再生成，不要原样交付。"
            if zh else
            "Per-shot actions come from the genre skeleton; rewrite them for your story before generating or delivering.")

    lighting = _lighting_for(style, scene_lock)
    beats = beat_sequence(count)
    shots: list[Shot] = []
    remaining = float(total_seconds)
    for i, beat_key in enumerate(beats):
        duration = min(float(shot_seconds), remaining)
        remaining -= duration
        beat_name, direction = _BEATS[language][beat_key]
        if count == 1:
            beat_name = "钩子+落点" if zh else "Hook + Payoff"
            direction = _BEATS[language]["hook"][1] + " " + _BEATS[language]["payoff"][1]
        cameras = _CAMERAS[beat_key]
        camera = cameras[i % len(cameras)]
        action = actions[i] if actions is not None else idea
        dialogue = dialogues[i] if i < len(dialogues) else ""
        subtitle = subtitles[i] if i < len(subtitles) else dialogue

        parts = [
            action.rstrip(".。"),
            f"Camera: {camera}",
            f"Style: {style}, {lighting}",
            f"Format: {aspect_ratio}, {duration:g} seconds, one continuous shot, no cuts",
        ]
        if character_lock:
            parts.append(f"Same character in every shot: {character_lock}")
        if wardrobe_lock:
            parts.append(f"Same wardrobe in every shot: {wardrobe_lock}")
        if scene_lock:
            parts.append(f"Same location in every shot: {scene_lock}")
        if prop_lock:
            parts.append(f"Same prop in every shot: {prop_lock}")
        if dialogue:
            parts.append(
                f'The character says: "{dialogue}" with natural lip movement, '
                "no subtitles burned into the image")
        prompt = ". ".join(p.strip() for p in parts if p.strip()) + "."
        leaked = [w for w in _META_LEAK_WORDS if w in prompt.lower()]
        if leaked:
            raise AssertionError(f"director meta-language leaked into prompt: {leaked}")

        if reference_image:
            instruction = (
                f"带角色参考图 {reference_image} 生成这一镜，粘贴下面的 Prompt 原文；生成后抽帧核对，不过关带图重抽。"
                if zh else
                f"Attach character reference image {reference_image}, paste the Prompt below verbatim, then frame-check; re-roll from the reference if it drifts.")
        else:
            instruction = (
                "先按角色定妆图提示词生成参考图，再带图生成这一镜；不要只靠文字生成。"
                if zh else
                "Generate the character reference image first, then attach it for this shot; do not generate from text alone.")
        if scene_reference_image:
            instruction += (
                f" 同时带场景参考图 {scene_reference_image}。"
                if zh else f" Also attach scene reference image {scene_reference_image}.")

        first_frame = (
            f"开场构图：{camera}；动作起始状态——{action}" if zh else
            f"Opening composition: {camera}; action at its starting state — {action}")
        last_frame = (
            "结束状态定格一拍，人物/服装/道具位置清楚可辨，可作下一镜首帧参考" if zh else
            "End state held for a beat, character/wardrobe/prop positions clearly readable, usable as the next shot's first-frame reference")
        continuity = (
            ["与参考图同一张脸：年龄、发型、胡须、眼镜不变",
             "服装款式与颜色不变", "道具是同一个物件、同一只手",
             "场景地理与光线不变", "手部正常，无乱码字"] if zh else
            ["Same face as the reference image: age, hair, facial hair, glasses unchanged",
             "Wardrobe style and colour unchanged",
             "Prop is the same object in the same hand",
             "Scene geography and lighting unchanged",
             "Hands normal, no gibberish text"])
        shots.append(Shot(
            index=i + 1, duration_seconds=duration, beat=beat_name,
            beat_key=beat_key, direction=direction, camera=camera,
            action=action, prompt=prompt, dialogue=dialogue, subtitle=subtitle,
            first_frame=first_frame, last_frame=last_frame,
            generation_instruction=instruction, continuity=continuity))

    character_ref, scene_ref = _reference_prompts(
        idea, style, aspect_ratio, character_lock, wardrobe_lock,
        scene_lock, prop_lock, lighting)
    return Storyboard(
        idea=idea, total_seconds=float(total_seconds),
        shot_seconds=float(shot_seconds), style=style, aspect_ratio=aspect_ratio,
        character_lock=character_lock, scene_lock=scene_lock, language=language,
        shots=shots, wardrobe_lock=wardrobe_lock, prop_lock=prop_lock,
        reference_image=reference_image.strip(),
        scene_reference_image=scene_reference_image.strip(),
        tool=tool, genre=genre,
        character_reference_prompt=character_ref,
        scene_reference_prompt=scene_ref,
        workflow=_workflow(zh, reference_image.strip()),
        tool_guidance=list(TOOL_PRESETS[tool]["guidance"]),
        qa_checklist=_qa_checklist(zh, count), warnings=warnings)


def recovery_playbook(language: str = "en") -> list[dict[str, str]]:
    """Failure-recovery entries in one language."""
    zh = language == "zh"
    return [{"failure": e["failure_zh" if zh else "failure_en"],
             "fix": e["fix_zh" if zh else "fix_en"]} for e in RECOVERY]
