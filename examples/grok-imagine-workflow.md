# Grok Imagine workflow test (2026-12-19)

This kit was built to feed a reference-locked workflow. On 2026-12-19 we ran
that workflow on Grok's free tier to check whether it holds there. Small
sample, honest results: one character reference, one shot generated from it.

## Method

1. Generated the prompt pack with this tool (`--tool grok`, 3 shots, 9:16):
   a night-market watch repairman whose repaired pocket watch ticks backwards.
2. In Grok (free account, image creation in chat; `grok.com/imagine`
   redirected to the home page that day), generated the character reference
   image from the pack's character-reference prompt. First result kept, no
   rerolls. Output: 720×1280 (9:16), matching the prompt.
3. Used that reference image as the input/reference for shot 2 (image-edit
   prompt with the reference attached), pasting the pack's shot prompt.

Total: 2 image generations. No paywall or limit message appeared.

## Results

| Check | Reference image | Shot 2 (from reference) |
|---|---|---|
| Face / age / hair | East Asian man, mid-40s, short black hair graying at temples, clean-shaven | Same face, same age, same hair — recognizably the same person |
| Wardrobe | Dark green canvas apron over gray work shirt | Identical apron and shirt |
| Prop | — | Brass pocket watch, white dial; not a wristwatch |
| Hands | Cropped out of frame | Fingers normal, no obvious extra/missing fingers |
| Text | No text, no watermark | No gibberish signage, no watermark; dial numerals mostly legible |
| Scene | Workshop-like background (prompt asked for plain background — not followed) | Night-market stall, warm lamp light; blurred bystanders present |

![Character reference generated in Grok](assets/grok-character-reference.jpg)
![Shot 2 generated from the reference](assets/grok-shot2.jpg)

## What did not work

- **Gaze direction flipped.** The shot prompt said "he looks up, startled";
  Grok produced him looking *down* at the watch, startled. Expression landed,
  direction did not.
- **Motion artifact.** A fan-shaped blur behind the watch reads as a motion
  trail — possibly the "hands move backwards" instruction rendered literally.
- **Background instruction ignored** on the reference (workshop clutter
  instead of plain background). Harmless here, but it means the reference
  carries scene information into later shots.

## Conclusion (bounded)

In this single test, attaching the character reference held face, age,
hairstyle, wardrobe and prop across a scene change on Grok's free tier.
That supports the kit's core workflow — reference first, attach to every
shot — and is consistent with our earlier finding that text locks alone do
not hold a face. One sample does not prove it always holds, and motion
(backwards ticking) and audio remain untested. Treat the workflow as
reducing drift risk, not eliminating it, and frame-check every shot.
