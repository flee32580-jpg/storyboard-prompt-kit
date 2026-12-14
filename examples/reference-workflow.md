# Reference-image workflow example / 参考图工作流示例

The night-market watch repairman, run the mature way. Full generated
pack: `comic-drama-board.md` in this folder (regenerated with the
v0.2 compiler). Reference image paths in that pack
(`reference/repairman-character.png` etc.) are placeholders — replace
them with your generated reference files.

夜市修表匠，成熟版跑法。完整分镜包见同目录 `comic-drama-board.md`
（v0.2 编译器重出）。包里的参考图路径是占位，换成你生成的定妆图。

## What the 2026-12-14 test showed / 实测证据

1. Shots 1 and 4 generated from text locks only, independently:
   the repairman aged, grew a beard, his dark-green apron turned
   brownish, and the cracked pocket watch became a wristwatch.
   纯文字锁定独立生成第 1、4 镜：变老、长胡须、围裙变色、怀表变腕表。
2. Shot 4 regenerated with a frame from shot 1 attached as the
   character reference: same face and age, no beard, dark-green
   apron, pocket watch restored. Residue: purplish light, gibberish
   signage, older-looking hands.
   带第 1 镜帧作角色参考图重跑第 4 镜：同脸、无胡须、深绿围裙、
   怀表回来。残余：灯光偏紫、招牌乱码、手偏老。
3. Not verified: the backwards-ticking motion and audio (frame
   checks cannot prove motion), other tools, other genres.
   未验证：倒走动态与音频、其他工具、其他题材。

## Run it yourself / 自己跑

```bash
python3 -m storyboard_prompt_kit \
  "A night-market watch repairman fixes a stranger's broken watch, and it starts ticking backwards" \
  --seconds 60 --genre suspense \
  --style "cinematic comic-drama, warm neon night market" \
  --character "man in his late 40s, short gray-streaked hair, clean-shaven, round glasses" \
  --wardrobe "dark green work apron over a dark red shirt" \
  --scene "crowded night-market repair stall, hanging warm bulbs, glass counter with old watches" \
  --prop "one cracked brass pocket watch, not a wristwatch" \
  --reference-image reference/repairman-character.png \
  --action "A stranger's hand places a cracked pocket watch on the glass counter; the repairman looks up" \
  --action "He opens the watch case with tweezers; every gear inside is perfectly still" \
  --action "He replaces one tiny gear and winds the crown; the second hand twitches" \
  --action "The watch starts ticking backwards; he freezes and stares at it" \
  --action "He looks up to return it, but the stranger is gone; only a folded note remains" \
  --action "He unfolds the note, smiles faintly, and puts the backwards watch in his own pocket"
```

Then follow the workflow printed at the top of the pack: character
reference first, attach it to every shot, frame-check each shot,
re-roll drift from the reference. See `docs/workflow.md`.
