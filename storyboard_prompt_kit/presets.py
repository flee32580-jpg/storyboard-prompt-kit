"""Genre templates, hook library, tool guidance, and recovery playbook.

Everything here is plain data. Tool presets are generic writing guidance
only: they were not individually tested against each vendor's current
model, and they deliberately contain no invented proprietary syntax
(no fake flags, weights, or parameter codes).
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# Genre templates: a 6-shot action skeleton per comic-drama genre.
# ``{idea}`` is replaced with the user's one-sentence idea in the hook shot.
# Skeletons are starting points to edit, not finished scripts.
# ---------------------------------------------------------------------------

GENRES: dict[str, dict] = {
    "comeback": {
        "name_en": "Comeback / underdog reversal",
        "name_zh": "逆袭打脸",
        "style": "cinematic comic-drama, dramatic contrast lighting",
        "character_hint": "protagonist with one unmistakable visual signature (scar, old jacket, cheap watch)",
        "scene_hint": "the place where the protagonist was humiliated, revisited at the end",
        "prop_hint": "one object that proves the reversal (contract, key, trophy, old photo)",
        "actions_en": [
            "Cold open on the humiliation: {idea}; the protagonist says nothing and walks away",
            "Alone, the protagonist studies the one object everyone else overlooked",
            "A small, decisive action nobody notices changes the balance of power",
            "The antagonist celebrates early; the protagonist quietly closes the trap",
            "The proof is revealed in front of everyone; the room goes silent",
            "The protagonist leaves without gloating; final frame on the object, now theirs",
        ],
        "actions_zh": [
            "冷开场就是受辱一刻：{idea}；主角一言不发转身离开",
            "独处时，主角盯着所有人都忽略的那件东西",
            "一个没人注意的小动作，悄悄扭转了局面",
            "反派提前庆祝，主角不动声色地收网",
            "证据当众揭开，全场安静",
            "主角不炫耀地离开，最后一帧落在那件东西上——现在归他了",
        ],
        "hooks_en": [
            "Open on the slap / the thrown contract / the laughed-at moment, not the backstory",
            "First frame: the protagonist's name crossed out on a list",
            "Start with the antagonist's victory speech, then cut to the quiet smile",
        ],
        "hooks_zh": [
            "开场就是耳光/摔合同/被嘲笑那一刻，不要交代前史",
            "第一帧：名单上主角的名字被划掉",
            "先给反派的胜利宣言，再切主角安静的笑",
        ],
    },
    "suspense": {
        "name_en": "Suspense / mystery",
        "name_zh": "悬疑反转",
        "style": "cinematic suspense, low-key lighting, deep shadows",
        "character_hint": "protagonist whose face reads well in half-shadow; one nervous habit",
        "scene_hint": "one enclosed location with a door/window that matters",
        "prop_hint": "one clue object that changes meaning twice (note, key, recording, watch)",
        "actions_en": [
            "Cold open on the impossible detail: {idea}",
            "The protagonist checks the obvious explanation; it does not hold",
            "A second detail contradicts the first; someone is lying",
            "The protagonist sets a trap to force the truth into the open",
            "The clue object means the opposite of what everyone assumed",
            "Final frame: the protagonist understands — and chooses what to do with it",
        ],
        "actions_zh": [
            "冷开场给不可能的细节：{idea}",
            "主角验证最显而易见的解释，站不住脚",
            "第二个细节与第一个矛盾——有人在撒谎",
            "主角设局，逼真相自己走出来",
            "线索物的含义与所有人以为的正好相反",
            "最后一帧：主角全懂了，并做出选择",
        ],
        "hooks_en": [
            "Open on the object behaving wrong (ticking backwards, ringing unplugged)",
            "First line of dialogue is a lie the audience can already spot",
            "Start at the locked door, from the wrong side",
        ],
        "hooks_zh": [
            "开场让物件行为异常（倒着走、没插电却响）",
            "第一句台词就是观众能识破的谎言",
            "从锁着的门、错误的那一侧开始",
        ],
    },
    "healing": {
        "name_en": "Healing / slice of life",
        "name_zh": "治愈日常",
        "style": "warm slice-of-life, soft golden practical light",
        "character_hint": "gentle protagonist, worn but cared-for clothes, unhurried hands",
        "scene_hint": "a small lived-in place: stall, kitchen, repair bench, bus stop",
        "prop_hint": "one repaired / shared / returned object carrying the emotion",
        "actions_en": [
            "A small kindness interrupts an ordinary bad day: {idea}",
            "The protagonist notices what the other person actually needs",
            "A quiet, skilled action: mending, cooking, fixing, waiting",
            "Almost nothing happens — and that is the point; let the moment breathe",
            "The object changes hands; both people are slightly less alone",
            "Final frame: the place at rest, warmer than we found it",
        ],
        "actions_zh": [
            "一个小善意打断了普通倒霉的一天：{idea}",
            "主角注意到对方真正需要什么",
            "一个安静熟练的动作：缝补、做饭、修理、等待",
            "几乎什么都没发生——这正是重点，让时刻呼吸",
            "物件易手，两个人都不再那么孤单",
            "最后一帧：这个地方安静下来，比开始时更暖",
        ],
        "hooks_en": [
            "Open on hands fixing something small, in close-up",
            "Start with the last customer / last bus / last bowl of soup",
            "First frame: a note left where only the right person will find it",
        ],
        "hooks_zh": [
            "开场特写一双手修一件小东西",
            "从最后一个客人/末班车/最后一碗汤开始",
            "第一帧：一张只会被对的人发现的纸条",
        ],
    },
    "workplace": {
        "name_en": "Workplace / office",
        "name_zh": "职场日常",
        "style": "realistic live-action, office practical light, muted palette",
        "character_hint": "ordinary employee, one recognisable sweater/shirt, tired but decent",
        "scene_hint": "one desk, one screen, one clock — keep the geography tiny",
        "prop_hint": "the deliverable itself: report, deck, message thread, badge",
        "actions_en": [
            "Cold open on the deadline panic: {idea}",
            "The protagonist tries the old way; it visibly fails",
            "One small new method / tool / sentence breaks the deadlock",
            "Doubt: check the result twice before trusting it",
            "The deliverable lands; a colleague's reaction sells the win",
            "Final frame: lights off, bag on shoulder, evening reclaimed",
        ],
        "actions_zh": [
            "冷开场就是赶 deadline 的慌：{idea}",
            "主角用老办法，肉眼可见地失败",
            "一个小小的新方法/工具/一句话打破僵局",
            "怀疑：发送前检查两遍",
            "成果落地，同事的反应替你说出胜利",
            "最后一帧：关灯背包，夜晚夺回来了",
        ],
        "hooks_en": [
            "Open on the blank document and the blinking cursor",
            "First frame: 23:47 on the office clock, one desk still lit",
            "Start with the boss's message arriving, in close-up",
        ],
        "hooks_zh": [
            "开场就是空白文档和闪烁的光标",
            "第一帧：办公室时钟 23:47，只剩一张桌子亮着",
            "从老板消息弹出的特写开始",
        ],
    },
    "period": {
        "name_en": "Period / wuxia / historical",
        "name_zh": "古风江湖",
        "style": "cinematic period drama, lantern light, ink-wash palette",
        "character_hint": "period-accurate costume in one signature colour; hair and headpiece locked",
        "scene_hint": "one period location: inn, ferry, courtyard, mountain pass",
        "prop_hint": "one period object: sword, token, letter, wine cup, hairpin",
        "actions_en": [
            "Cold open on the token / letter / challenge arriving: {idea}",
            "Ritual and restraint: tea poured, sword untouched, words weighed",
            "A name from the past is spoken; the room's temperature changes",
            "One precise move instead of a brawl — skill shown by economy",
            "The debt / promise / identity is settled in a single gesture",
            "Final frame: departure into mist, object left behind on purpose",
        ],
        "actions_zh": [
            "冷开场就是信物/书信/挑战送到：{idea}",
            "礼数与克制：斟茶、剑未出鞘、字字斟酌",
            "一个旧名字被说出口，屋里的温度变了",
            "一招定胜负而非混战——以简驭繁显功力",
            "恩怨/承诺/身份在一个动作里了结",
            "最后一帧：雾中离去，物件被有意留下",
        ],
        "hooks_en": [
            "Open on the sword being placed on the table, not drawn",
            "First frame: rain on roof tiles, one lantern still burning",
            "Start with the toast nobody dares to drink",
        ],
        "hooks_zh": [
            "开场是剑放在桌上，而不是出鞘",
            "第一帧：雨打瓦片，只剩一盏灯笼亮着",
            "从没人敢喝的那杯酒开始",
        ],
    },
    "scifi": {
        "name_en": "Sci-fi / near future",
        "name_zh": "科幻未来",
        "style": "cinematic near-future, clean surfaces, one accent light colour",
        "character_hint": "protagonist in simple future workwear; one analogue object they refuse to give up",
        "scene_hint": "one believable near-future interior, not a spaceship bridge",
        "prop_hint": "the device / message / recording that should not exist",
        "actions_en": [
            "Cold open on the impossible message arriving: {idea}",
            "The protagonist verifies it the slow, human way",
            "The system / company / AI responds — politely, and wrongly",
            "A choice between the efficient answer and the human one",
            "The analogue object does what the system could not",
            "Final frame: one small light left on, on purpose",
        ],
        "actions_zh": [
            "冷开场就是不可能的消息抵达：{idea}",
            "主角用缓慢的人类方式去验证",
            "系统/公司/AI 回应了——礼貌，且错误",
            "在高效的答案和人类的答案之间做选择",
            "那件模拟时代的物件做到了系统做不到的事",
            "最后一帧：一盏小灯被有意留着",
        ],
        "hooks_en": [
            "Open on a message timestamped tomorrow",
            "First frame: the robot waiting politely outside a closed door",
            "Start with the last human doing a job machines took over",
        ],
        "hooks_zh": [
            "开场是一条时间戳为明天的消息",
            "第一帧：机器人礼貌地等在关着的门外",
            "从最后一个做着被机器取代的工作的人开始",
        ],
    },
}

# ---------------------------------------------------------------------------
# Tool presets: generic guidance, no invented proprietary syntax. The
# Grok image workflow was tested once on 2026-12-19 (see
# examples/grok-imagine-workflow.md); Grok video and the other vendors'
# guidance were not individually tested, so "tested" stays False.
# ---------------------------------------------------------------------------

TOOL_PRESETS: dict[str, dict] = {
    "generic": {
        "name": "Generic (any image-to-video / text-to-video model)",
        "tested": False,
        "guidance": [
            "Attach the character reference image to every shot, not just the first.",
            "Paste the generation prompt as-is; keep director notes out of the prompt box.",
            "If the tool accepts a negative prompt field, use the Negative line there; otherwise append it as a final sentence.",
            "Generate one shot, frame-check it, and only then move to the next shot.",
        ],
    },
    "grok": {
        "name": "Grok (Imagine / video)",
        "tested": False,
        "guidance": [
            "Tested once on Grok's free tier (2026-12-19, image workflow): start from the character reference image so the face is anchored before motion is added. Grok video guidance below is not individually tested.",
            "Keep one action per clip; describe the end state so the last frame can seed the next shot.",
            "If a shot drifts, regenerate that shot from the reference image instead of continuing the chain.",
        ],
    },
    "kling": {
        "name": "Kling",
        "tested": False,
        "guidance": [
            "Generic guidance, not individually tested: prefer image-to-video from the reference frame over pure text-to-video for recurring characters.",
            "If start/end frame controls are available in your plan, use the previous shot's last frame as the start frame.",
            "Keep camera language simple (one move per shot) to reduce morphing.",
        ],
    },
    "runway": {
        "name": "Runway",
        "tested": False,
        "guidance": [
            "Generic guidance, not individually tested: anchor recurring characters with a reference image / first frame rather than text alone.",
            "Describe motion and camera separately from appearance; appearance comes from the reference.",
            "Re-roll single shots that drift; do not try to fix a drifted face in the edit.",
        ],
    },
}

# ---------------------------------------------------------------------------
# Failure recovery playbook (also rendered in docs/qa-and-recovery.md).
# ---------------------------------------------------------------------------

RECOVERY: list[dict] = [
    {
        "failure_en": "Face drift / a different person",
        "failure_zh": "换脸 / 变了个人",
        "fix_en": "Do not continue the chain. Regenerate that shot with the character reference image attached; if it still drifts, tighten the character lock (age, hair, facial hair, glasses) and shorten the action. Text alone was tested on 2026-12-14 and did not hold a face; the reference image did (one retest).",
        "fix_zh": "不要接着往下生成。带角色参考图重抽这一镜；还漂就收紧人物锁定（年龄、发型、胡须、眼镜）并缩短动作。2026-12-14 实测纯文字锁不住脸，参考图锁住了（1 次复测）。",
    },
    {
        "failure_en": "Wardrobe / colour change",
        "failure_zh": "换装 / 衣服变色",
        "fix_en": "Name the wardrobe with colour + garment + one detail in every shot (wardrobe lock), and make sure the reference image shows the full outfit. Regenerate the drifted shot only.",
        "fix_zh": "每镜都写清服装锁定（颜色+款式+一个细节），参考图要能看到完整服装。只重抽漂移的那一镜。",
    },
    {
        "failure_en": "Prop transforms (pocket watch -> wristwatch)",
        "failure_zh": "道具变形（怀表变腕表）",
        "fix_en": "Add a prop lock naming the exact object and what it is not ('cracked brass pocket watch, not a wristwatch'), keep it in the same hand, and show it in the reference/scene image when possible.",
        "fix_zh": "加道具锁定，写清是什么、不是什么（如“裂纹黄铜怀表，不是腕表”），固定同一只手，尽量让道具出现在参考图里。",
    },
    {
        "failure_en": "Gibberish text / signage",
        "failure_zh": "乱码字 / 招牌文字",
        "fix_en": "Keep 'no readable text, no signage lettering' in the negative prompt, avoid asking for signs/books/screens with words, and plan to cover or crop signage in the edit. This still happened in testing despite the negative prompt, so treat it as a known residue, not a solved problem.",
        "fix_zh": "负面提示词保留“no readable text, no signage lettering”，避免要求带字的招牌/书本/屏幕，剪辑时预留遮挡或裁切。实测中加了负面词仍出现，属于已知残余问题，不是已解决。",
    },
    {
        "failure_en": "Hands / extra fingers",
        "failure_zh": "手部畸形 / 多指",
        "fix_en": "Reduce hand close-ups, give hands a simple job (holding one object), and re-roll rather than repair. Check hands explicitly in QA scoring.",
        "fix_zh": "减少手部特写，让手只做一个简单动作（拿住一件东西），重抽而不是修图。QA 打分时单独查手。",
    },
    {
        "failure_en": "Scene jumps / geography breaks",
        "failure_zh": "场景跳变 / 空间对不上",
        "fix_en": "Use the scene reference image, repeat the scene lock verbatim, and keep one location per episode where possible. Regenerate from the scene reference, not from the drifted clip.",
        "fix_zh": "用场景参考图，场景锁定原文重复，一集尽量只用一个地点。从场景参考图重抽，不要从漂移的片段续。",
    },
    {
        "failure_en": "Action does not happen / wrong motion",
        "failure_zh": "动作没发生 / 动错了",
        "fix_en": "One action per shot, written as a visible verb with an end state. Split compound actions across shots; if a subtle motion (ticking backwards) matters, verify it by watching the clip — frame checks cannot prove motion or audio.",
        "fix_zh": "一镜一个动作，写成看得见的动词加结束状态。复合动作拆到多镜；倒走这类细微动态必须看视频验证，抽帧证明不了动态和音频。",
    },
]
