# Reference-locked workflow / 参考图锁定工作流

This is the required workflow. It exists because of a live test on
2026-12-14: text-only character/scene locks did **not** hold a face
across shots, while one retest with a character reference image did.
One success is evidence, not a guarantee for every tool or genre.

这是必备工作流。原因是一次真实实测（2026-12-14）：纯文字人物/场景
锁定跨镜锁不住脸；带角色参考图复测 1 次锁住了。1 次成功是证据，
不是对所有工具、所有题材的保证。

## Steps / 步骤

1. **Character reference first.** Generate the character reference image
   from the pack's character reference prompt. Pick one face, hairstyle
   and outfit; never swap it mid-episode.
   先生成角色定妆图，选定一张脸/发型/服装，全程不换。
2. **Scene reference.** Generate the empty location plate (same place,
   same light) from the scene reference prompt.
   再生成场景定妆图（空镜地点图）。
3. **Attach to every shot.** Every generation carries the character
   reference image (and the scene reference if the tool supports it).
   Paste the shot Prompt verbatim. Director notes never go in the
   prompt box — the compiler keeps them separate by construction.
   每一镜都带角色参考图生成，Prompt 原样粘贴，导演提示绝不进生成框。
4. **One shot at a time, frame-check each.** Check first/middle/last
   frames: face, wardrobe, prop, scene, hands, gibberish text.
   Use the QA checklist in the pack (score 0–2 per item).
   逐镜生成、逐镜抽帧核对，用分镜包里的 QA 清单打分。
5. **Re-roll drift, never chain on it.** Any QA item scoring 0 means
   re-roll that shot from the reference image. Never seed the next
   shot from a drifted clip — drift compounds.
   任一项 0 分就带参考图重抽该镜；绝不拿漂移片段续下一镜。
6. **Edit last.** Subtitles are added in post, never burned in by the
   model. Motion details (ticking backwards) and audio cannot be
   verified from still frames; a human watches the final cut.
   最后剪辑，字幕后期加；动态与音频必须人工看成片终验。

## The four locks / 四重锁定

Every generation prompt repeats, verbatim:

- **Character lock** — age, hair, facial hair, glasses, one signature detail.
- **Wardrobe lock** — colour + garment + one detail.
- **Scene lock** — place + light source.
- **Prop lock** — the exact object, and what it is not
  (e.g. "one cracked brass pocket watch, not a wristwatch").

Locks reduce drift; the reference image is what held the face in
testing. Use both.

四重锁定（人物/服装/场景/道具）每镜原文重复。锁定减少漂移，
实测中真正锁住脸的是参考图。两者都要用。

## Evidence / 证据

| Test | Setup | Result |
|---|---|---|
| 2026-12-14, shots 1 vs 4 | Text locks only, independent generations | Failed: face aged + beard appeared, apron dark green → brownish, pocket watch → wristwatch, gibberish signage |
| 2026-12-14, shot 4 retest | Shot 1 frame attached as character reference | Held: same face/age, no beard, dark-green apron, pocket watch. Residue: purplish light, gibberish signage, older-looking hands |
| 2026-12-19, Grok free tier | Character reference generated in Grok, attached for shot 2 | Held in one test: same face/age/hair, apron, shirt and brass pocket watch. Residue: gaze direction flipped, fan-shaped blur behind the watch. See `../examples/grok-imagine-workflow.md` |

Not verified: backwards-ticking motion, audio, Grok video, Kling and
Runway (their presets are generic guidance, not individually tested),
other genres, multi-character scenes.

未验证：倒走动态、音频、Grok 视频、Kling 与 Runway（预设为通用
指导，未逐一实测）、其他题材、多人同框。Grok 图片工作流已实测
1 次，见 `../examples/grok-imagine-workflow.md`。
