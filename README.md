# Storyboard Prompt Kit

Turn **one sentence** into a chain of **10-second storyboard shots** with
copy-ready prompts for AI video models — built for short-video and
AI comic-drama （漫剧） creators.

Most video models generate about 10 reliable seconds at a time. A whole
story pasted into one prompt falls apart: faces drift, wardrobes change,
props jump between hands. This kit does the boring, decisive work first —
split the idea into shots, give each shot one beat and one camera move,
and repeat the character/scene locks in every single prompt. Tested
honestly on 2026-12-14: text locks alone do **not** stop face drift —
the same repairman aged, grew a beard, and his pocket watch became a
wristwatch between shot 1 and shot 4. Locks reduce drift; a character
reference image (roadmap below) is what actually holds a face.

No API key, no dependencies, no fake "AI" — v0.1 is honest templates plus
the continuity checklist I use on my own videos.

## Quick start

```bash
git clone https://github.com/flee32580-jpg/storyboard-prompt-kit.git
cd storyboard-prompt-kit

python3 -m storyboard_prompt_kit \
  "An office clerk stares at a blank weekly report, then lets AI draft it" \
  --seconds 30 \
  --character "man in his 30s, short black hair, light-gray sweater" \
  --scene "small office desk at night, one warm desk lamp" \
  --action "He stares at a blank weekly report, cursor blinking, clock ticking" \
  --action "He types one rough sentence of what he did this week and hits enter" \
  --action "A clean structured draft appears; he reads it, nods, and sends it"
```

You get three 10-second shots (Hook → Turn → Payoff), each with a full
prompt, a negative prompt, and a continuity check. `--action` is optional
and repeatable — one per shot, in order — so each prompt describes only
what happens in that clip instead of repeating the whole idea. Add
`--format json` to feed the shots into your own pipeline,
`--language zh` for Chinese headings, or `--output board.md` to save
the board. See `examples/weekly-report-board.md` for the output above, and
`examples/comic-drama-board.md` for a 60-second, six-shot comic-drama
（漫剧） board — a night-market watch repairman whose repaired watch starts
ticking backwards — with a distinct action written for every shot.

## The workflow this supports

1. **One idea, one sentence.** If it needs a paragraph, it is two videos.
2. **Split into ≤10s shots**, one beat each: hook, setup, turn, build, payoff.
3. **Lock the character and the scene** in words, repeated verbatim per shot.
4. **Generate shot by shot** in your video model of choice, checking the
   first frame of each clip against the last frame of the previous one.
5. **Cut, caption, publish.** The board doubles as your edit checklist.

## Why I am building this

I make AI short videos and comic-drama pieces in my spare time
(~20 hours a week) and take small AI service orders — writing, decks,
summaries, and little tools like this one. Published work:
[my first AI short video on Douyin](https://v.douyin.com/dWbTMtIXIl4/).

The next step is wiring this kit to a real model API end to end —
storyboard expansion, reference images, then video — and reporting
exactly where continuity breaks. Grok is the obvious candidate:
one account covering chat, image, video, voice, and an API is precisely
the shape this workflow needs.

## Roadmap

- [ ] Grok Imagine: generate a character reference frame per shot (first priority after the 2026-12-14 test showed text locks alone cannot hold a face)
- [ ] Grok API: expand a one-line idea into per-shot action and dialogue
- [ ] Grok video: generate each shot and chain last-frame → first-frame
- [ ] Continuity report: face / wardrobe / prop drift scored per cut
- [ ] Export presets for 9:16 short-video platforms

## Development

```bash
python3 -m unittest discover -s tests -v
```

Python 3.10+, standard library only.

## 中文说明

一句话想法 → 拆成每段不超过 10 秒的分镜 → 每段生成可直接复制的视频
提示词，人物和场景锁定会在每段里原样重复，减少换脸、换装、道具乱跳；但
2026-12-14 实测证明纯文字锁定挡不住换脸，真正的解法是角色参考图，
已列入 roadmap 第一项。
适合做 AI 漫剧和短视频的人。`--language zh` 输出中文分镜表。

## License

MIT
