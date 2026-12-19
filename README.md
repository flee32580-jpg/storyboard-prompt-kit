# Storyboard Prompt Kit

Turn **one sentence** into a **reference-locked storyboard prompt pack**
for AI video models — built for short-video and AI comic-drama （漫剧）
creators who are tired of faces changing between clips.

Most video models generate about 10 reliable seconds at a time. A whole
story pasted into one prompt falls apart: faces drift, wardrobes change,
props transform. This kit does the boring, decisive work first — split
the idea into shots with a sane beat sequence, repeat four locks
(character / wardrobe / scene / prop) verbatim in every generation
prompt, keep director notes strictly out of those prompts, and make
the character reference image a required step, not a tip.

## Evidence, not promises

Tested live on 2026-12-14 with the night-market watch-repairman board
in `examples/`:

| Test | Setup | Result |
|---|---|---|
| Shots 1 vs 4 | Text locks only, independent generations | **Failed**: face aged, beard appeared, apron dark green → brownish, pocket watch → wristwatch, gibberish signage |
| Shot 4 retest | Shot 1 frame attached as character reference | **Held**: same face/age, no beard, dark-green apron, pocket watch. Residue: purplish light, gibberish signage |
| Grok free tier, 2026-12-19 | Character reference generated in Grok, then attached for shot 2 | **Held in one test**: same face/age/hair, apron, shirt and brass pocket watch. Residue: gaze direction flipped, fan-shaped blur behind the watch |

Text locks alone do **not** stop face drift — locks reduce drift; a
character reference image is what held the face in testing. These
small-sample results are evidence, not a guarantee for every tool or
genre. Backwards-ticking motion and audio were not verified (frame
checks cannot prove motion). The Grok image workflow above was tested
once; Grok video and the Kling/Runway presets remain generic guidance,
not individually tested. Full workflow:
[docs/workflow.md](docs/workflow.md); Grok write-up:
[examples/grok-imagine-workflow.md](examples/grok-imagine-workflow.md).

No API key, no dependencies, no fake "AI" — honest templates plus the
continuity workflow, QA scoring and failure-recovery playbook.

## Quick start

```bash
git clone https://github.com/flee32580-jpg/storyboard-prompt-kit.git
cd storyboard-prompt-kit

python3 -m storyboard_prompt_kit \
  "An office clerk stares at a blank weekly report, then lets AI draft it" \
  --seconds 30 --genre workplace \
  --character "man in his 30s, short black hair, clean-shaven" \
  --wardrobe "light-gray crew-neck sweater" \
  --scene "small office desk at night, one warm desk lamp, bookshelf behind" \
  --prop "one laptop with a blank document, not a phone" \
  --reference-image reference/clerk-character.png \
  --action "He stares at a blank weekly report, cursor blinking, clock ticking" \
  --action "He types one rough sentence of what he did this week and hits enter" \
  --action "A clean structured draft appears; he reads it, nods, and sends it"
```

You get a pack containing: validation warnings, the required
reference-image workflow, character + scene reference prompts, tool
guidance, then per shot — director note (never paste this into the
generator), generation instruction, copy-ready Prompt, Negative,
dialogue/subtitle fields, first/last frame notes, continuity checks —
and a per-shot QA scoring checklist at the end.

Useful flags:

- `--prop`, `--wardrobe` — the other two locks (character + scene existed in v0.1)
- `--dialogue` / `--subtitle` — repeatable, per shot, kept as separate fields
- `--reference-image`, `--scene-reference-image` — recorded in the pack;
  every shot's instruction tells you to attach them
- `--genre comeback|suspense|healing|workplace|period|scifi` — at 6 shots,
  supplies an editable action skeleton + style; `--list-genres` shows hooks
- `--tool generic|grok|kling|runway` — generic guidance, no invented
  vendor syntax; the Grok image workflow was tested once (above), Grok
  video and Kling/Runway guidance were not individually tested
- `--language zh` — Chinese headings, directions, warnings and workflow
- `--format json` — schema v2, for your own pipeline
- `--strict` — exit non-zero when validation warnings are present
- `--recovery` — print the failure-recovery playbook

Examples: `examples/comic-drama-board.md` (60s, 6 shots, the tested
repairman), `examples/weekly-report-board.md` (30s workplace),
`examples/reference-workflow.md` (how the test was run),
`examples/grok-imagine-workflow.md` (2026-12-19: the reference-locked
workflow run on Grok's free tier — face, wardrobe and prop held across
a scene change in one test; gaze direction flipped, see the write-up).

## The workflow this supports

1. **One idea, one sentence.** If it needs a paragraph, it is two videos.
2. **Split into ≤10s shots** with a real beat arc:
   hook → setup → turn → build → climax → payoff (scaled sanely for
   any shot count; setup never reappears after the turn).
3. **Generate the character reference image first**, then the scene
   reference. One face, one outfit, one location — locked.
4. **Attach the reference to every shot**, paste the Prompt verbatim,
   frame-check first/middle/last frames, score with the QA checklist.
5. **Re-roll drift from the reference.** Any QA item scoring 0 means
   that shot is regenerated; never chain the next shot from a drifted
   clip.
6. **Cut, caption in post, publish.** Subtitles are never burned in
   by the model.

## Why I am building this

I make AI short videos and comic-drama pieces in my spare time
(~20 hours a week) and take small AI service orders — writing, decks,
summaries, and little tools like this one. Published work:
[my first AI short video on Douyin](https://v.douyin.com/dWbTMtIXIl4/).

The next step is wiring this kit to a real model API end to end —
reference images, then video, with drift scored per cut — and
reporting exactly where continuity breaks. Grok is the obvious
candidate: one account covering chat, image, video, voice, and an
API is precisely the shape this workflow needs.

## Roadmap

- [ ] Grok Imagine: generate the character reference frame automatically (first priority — testing showed text locks alone cannot hold a face)
- [ ] Grok video: generate each shot with the reference attached, chain last-frame → first-frame, frame-check between shots
- [ ] Grok API: expand a one-line idea into per-shot action and dialogue
- [ ] Continuity report: face / wardrobe / prop drift scored per cut from extracted frames
- [ ] More genre skeletons and hook libraries, driven by real orders
- [ ] Export presets for 9:16 short-video platforms

## Development

```bash
python3 -m unittest discover -s tests -v
```

Python 3.10+, standard library only. See [CHANGELOG.md](CHANGELOG.md),
[docs/qa-and-recovery.md](docs/qa-and-recovery.md) and
[docs/client-delivery.md](docs/client-delivery.md).

## 中文说明

一句话想法 → 拆成每段不超过 10 秒的分镜 → 生成可直接复制的视频
提示词包：人物/服装/场景/道具四重锁定每镜原文重复，导演提示与
生成提示词严格分离，附角色定妆图与场景定妆图提示词、带图生成
说明、逐镜 QA 打分清单和校验警告。

诚实说明：2026-12-14 实测证明纯文字锁定挡不住换脸（变老、长胡须、
围裙变色、怀表变腕表）；带角色参考图复测 1 次锁住了同脸。
2026-12-19 又在 Grok 免费版跑了 1 次定妆图带图生成，脸、服装和
怀表保持一致，但视线方向反了。小样本成功不等于所有工具、所有
题材都锁得住，逐镜抽帧核对、漂移带图重抽是必备流程。`--language zh` 输出中文分镜包，
`--list-genres --language zh` 看题材模板与开场钩子，
`--recovery --language zh` 看失败恢复手册。适合做 AI 漫剧和
短视频的人。

## License

MIT
