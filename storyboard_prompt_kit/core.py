"""Core storyboard and prompt-building logic.

The kit is deliberately template-based: it needs no API key and never
pretends a language model wrote the storyboard. It turns one idea into
short, generatable shots with the continuity details video models tend
to lose between clips.
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass, field

MAX_SHOT_SECONDS = 10

_BEATS = {
    "en": [
        ("Hook", "Open on the strongest visual moment. No slow establishing shot."),
        ("Setup", "Show the character, the place, and what is at stake."),
        ("Turn", "Something changes: a discovery, a decision, or a complication."),
        ("Build", "Raise the tension with one clear action, not three."),
        ("Payoff", "Land the result and hold the final frame a beat longer."),
    ],
    "zh": [
        ("钩子", "直接从最有画面感的一刻开始，不要慢慢铺垫。"),
        ("铺垫", "交代人物、地点，以及他正在面对什么。"),
        ("转折", "让事情发生变化：一个发现、一个决定，或一个麻烦。"),
        ("推进", "只用一个清楚的动作把张力推高，不要堆三件事。"),
        ("落点", "给出结果，最后一帧多停留一拍。"),
    ],
}

_CAMERAS = [
    "medium close-up, eye-level, slow push-in",
    "wide shot that settles into a medium shot",
    "over-the-shoulder shot following the action",
    "close-up on hands and face, shallow depth of field",
    "static medium shot, let the subject move inside the frame",
]

_NEGATIVE = (
    "no text, no subtitles, no watermark, no extra fingers, "
    "no face change, no wardrobe change, no jump cut inside the shot"
)


@dataclass
class Shot:
    index: int
    duration_seconds: float
    beat: str
    direction: str
    camera: str
    action: str
    prompt: str
    negative_prompt: str = _NEGATIVE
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

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    def to_markdown(self) -> str:
        zh = self.language == "zh"
        title = "分镜提示词" if zh else "Storyboard prompts"
        lines = [
            f"# {title}: {self.idea}",
            "",
            f"- {'总时长' if zh else 'Total'}: {self.total_seconds:g}s",
            f"- {'单镜头上限' if zh else 'Max shot length'}: {self.shot_seconds:g}s",
            f"- {'风格' if zh else 'Style'}: {self.style}",
            f"- {'画幅' if zh else 'Aspect ratio'}: {self.aspect_ratio}",
        ]
        if self.character_lock:
            lines.append(f"- {'人物锁定' if zh else 'Character lock'}: {self.character_lock}")
        if self.scene_lock:
            lines.append(f"- {'场景锁定' if zh else 'Scene lock'}: {self.scene_lock}")
        for shot in self.shots:
            lines += [
                "",
                f"## Shot {shot.index} · {shot.beat} · {shot.duration_seconds:g}s",
                "",
                f"**{'导演提示' if zh else 'Direction'}:** {shot.direction}",
                "",
                f"**Prompt:** {shot.prompt}",
                "",
                f"**Negative:** {shot.negative_prompt}",
            ]
            if shot.continuity:
                lines += ["", f"**{'连贯性检查' if zh else 'Continuity check'}:**"]
                lines += [f"- {item}" for item in shot.continuity]
        return "\n".join(lines) + "\n"


def _beat_for(position: int, total: int, language: str) -> tuple[str, str]:
    beats = _BEATS[language]
    if total == 1:
        return beats[0][0] + " + " + beats[-1][0], beats[0][1] + " " + beats[-1][1]
    if position == 0:
        return beats[0]
    if position == total - 1:
        return beats[-1]
    if total == 3:
        return beats[2]
    # Middle shots cycle through setup / turn / build.
    return beats[1 + (position - 1) % 3]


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
) -> Storyboard:
    """Split ``idea`` into shots of at most ``shot_seconds`` each.

    ``shot_seconds`` is capped at 10 because that is the clip length most
    current video models generate reliably in one pass; longer ideas are
    split into a chain of shots instead of one fragile long prompt.

    ``actions`` optionally gives each shot its own action (one per shot),
    so a prompt describes only what happens in that clip instead of
    repeating the whole idea in every shot.
    """
    idea = idea.strip()
    if not idea:
        raise ValueError("idea must not be empty")
    if total_seconds <= 0:
        raise ValueError("total_seconds must be positive")
    if not 0 < shot_seconds <= MAX_SHOT_SECONDS:
        raise ValueError(f"shot_seconds must be between 0 and {MAX_SHOT_SECONDS}")
    if language not in _BEATS:
        raise ValueError("language must be 'en' or 'zh'")

    count = math.ceil(total_seconds / shot_seconds)
    if actions is not None:
        actions = [a.strip() for a in actions]
        if len(actions) != count:
            raise ValueError(
                f"actions must give one action per shot: {count} shots, "
                f"{len(actions)} actions"
            )
        if any(not a for a in actions):
            raise ValueError("actions must not contain empty entries")
    shots: list[Shot] = []
    remaining = float(total_seconds)
    for i in range(count):
        duration = min(float(shot_seconds), remaining)
        remaining -= duration
        beat, direction = _beat_for(i, count, language)
        camera = _CAMERAS[i % len(_CAMERAS)]
        action = actions[i] if actions is not None else idea
        parts = [
            f"Subject and action: {action}",
            f"Beat: {beat.lower()} — {direction.rstrip(chr(46))}",
            f"Camera: {camera}",
            f"Style: {style}, natural light, realistic texture",
            f"Format: {aspect_ratio}, {duration:g} seconds, one continuous shot",
        ]
        if character_lock:
            parts.append(f"Character lock (identical in every shot): {character_lock}")
        if scene_lock:
            parts.append(f"Scene lock (identical in every shot): {scene_lock}")
        continuity = [
            "Same face, hair, and wardrobe as the previous shot"
            if language == "en" else "与上一镜头同一张脸、同一发型、同一服装",
            "Props stay in the same hand and place unless the action moves them"
            if language == "en" else "道具不换手、不乱放，除非动作本身移动了它",
        ]
        shots.append(
            Shot(
                index=i + 1,
                duration_seconds=duration,
                beat=beat,
                direction=direction,
                camera=camera,
                action=action,
                prompt=". ".join(parts) + ".",
                continuity=continuity if i else continuity[:1],
            )
        )
    return Storyboard(
        idea=idea,
        total_seconds=float(total_seconds),
        shot_seconds=float(shot_seconds),
        style=style,
        aspect_ratio=aspect_ratio,
        character_lock=character_lock.strip(),
        scene_lock=scene_lock.strip(),
        language=language,
        shots=shots,
    )
