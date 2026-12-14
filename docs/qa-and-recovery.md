# QA scoring and failure recovery / QA 打分与失败恢复

## Per-shot QA / 逐镜 QA

Score every shot 0–2 per item (2 = matches reference/locks,
1 = noticeable drift, 0 = wrong):

| Item | What to check |
|---|---|
| Face | Same person as reference: age, hair, facial hair, glasses |
| Wardrobe | Style and colour match the wardrobe lock |
| Prop | Same object, same hand, no transformation |
| Scene | Geography and lighting consistent |
| Action | The action happens; end state matches the last-frame note |
| Hands | No extra/missing fingers, no deformation |
| Text | No gibberish text, watermark, or burned-in subtitles |

Verdict rules:

- Any item = 0 → re-roll that shot from the reference image.
- Total below 70% of max → re-roll the shot.
- Never chain the next shot from a failed shot.
- Motion and audio are not frame-checkable: watch the clip.

判定：任一项 0 分带参考图重抽该镜；总分低于满分 70% 整镜重抽；
绝不拿失败片段续下一镜；动态与音频必须看视频。

The compiler emits this checklist in every pack (`qa_checklist` in
JSON). Print it, score by hand, keep the scores with the episode —
they are your evidence when a client asks why a shot was re-rolled.

## Failure recovery / 失败恢复

Run `python3 -m storyboard_prompt_kit --recovery --language zh`
(or `--language en`) for the current playbook. Summary:

- **Face drift** — stop, re-roll from the character reference; tighten
  the character lock; shorten the action. Text alone was tested and
  did not hold a face.
- **Wardrobe/colour change** — wardrobe lock with colour + garment +
  detail in every shot; reference image must show the full outfit.
- **Prop transforms** — prop lock naming what it is and is not; same
  hand; show the prop in a reference image when possible.
- **Gibberish text** — negative prompt helps but did not eliminate it
  in testing; avoid wordy signs/screens, plan crop/cover in the edit.
  Known residue, not a solved problem.
- **Hands** — fewer hand close-ups, one simple job per hand, re-roll.
- **Scene jumps** — scene reference image + verbatim scene lock; one
  location per episode where possible.
- **Action missing/wrong** — one visible verb + end state per shot;
  split compound actions; verify subtle motion by watching.

中文摘要：换脸就停、带参考图重抽；换装补服装锁定；道具变形补
道具锁定（写清不是什么）；乱码字是已知残余，靠负面词+避开带字
物件+剪辑遮挡；手部问题减少特写重抽；场景跳变用场景参考图；
动作不对就一镜一个动词并看视频验证动态。
