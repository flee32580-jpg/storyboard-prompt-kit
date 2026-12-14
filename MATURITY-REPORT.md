# 成熟版报告 v0.2.0（2026-12-14，本地完成，待 Felix 批准推送）

## 结论先行

项目已从「模板 CLI + 未验证的锁脸说法」跑成「参考图锁定工作流 +
提示词编译器 + QA/恢复体系 + 接单交付体系」。核心卖点不再是
“文字锁定防换脸”（实测已证伪），而是诚实可交付的流程：
定妆图 → 每镜带图 → 逐镜抽帧打分 → 漂移重抽。

诚实边界：图片锁定只有 1 次成功复测。1 次成功不等于所有工具、
所有题材、多人同框都锁得住；倒走动态与音频未验证；乱码招牌
在实测中加了负面词仍出现，是已知残余问题。

## 证据（未新生成视频，复用已有 3 条实测）

| 测试 | 方式 | 结果 |
|---|---|---|
| Shot 1 vs Shot 4 | 纯文字锁定，独立生成 | 失败：变老长胡须、围裙深绿→棕黄、怀表→腕表、招牌乱码 |
| Shot 4 复测 | Shot 1 帧作角色参考图带图重跑 | 锁住：同脸无胡须、深绿围裙、怀表；残余灯光偏紫、招牌乱码、手偏老 |

原始报告与片段：`~/workspace/prompt-experiments/2026-12-14-storyboard-test/`
（不在仓库内，推送清单不含视频文件）。

## 做了什么

### 1. 提示词编译器重构（core.py）
- 生成提示词与导演说明严格分离，Beat 元语言在代码层断言不泄漏。
- 节拍序列重建：任意镜数 hook→setup→…→climax→payoff 单调弧线，
  v0.1 第 5 镜重复 setup 的 bug 根除并有回归测试。
- 四重锁定每镜原文重复：人物 / 服装 / 场景 / 道具。
- 光线措辞按风格/场景推导，夜市霓虹不再输出 natural light。
- 台词与字幕独立字段；首帧/尾帧说明；负面提示词扩充
  （可读文字、招牌字、手部、脸部变形、服装/道具变形等）。

### 2. CLI 能力（兼容 v0.1 用法）
- 新增 `--prop`、`--wardrobe`、`--dialogue`、`--subtitle`、
  `--reference-image`、`--scene-reference-image`、`--tool`
  （generic/grok/kling/runway，注明通用指导未逐一实测，无编造语法）、
  `--genre`、`--strict`、`--list-genres`、`--list-tools`、`--recovery`。
- 角色/场景定妆图提示词每包自动生成；参考图工作流设为必备步骤
  并打印在分镜包顶部。
- 校验警告：缺/薄锁定、缺参考图、缺逐镜动作、台词缺口、尾镜过短、
  总时长过长、画幅格式、风格矛盾词（夜晚vs日光、动漫vs写实、
  古代vs现代、黑白vs高饱和）。
- Markdown/JSON（schema v2）双输出，中英文。

### 3. 想象力加分项（成体系，非堆文件）
- 6 个漫剧题材模板（逆袭/悬疑/治愈/职场/古风/科幻）：6 镜动作
  骨架 + 风格 + 锁定提示 + 开场钩子库，中英双语，代码预设。
- 失败恢复手册：换脸/换装/道具漂移/乱码字/手部/场景跳变/动作
  不对，分别给出救法（`--recovery` 可打印，docs 有摘要）。
- QA 评分清单：逐镜脸 + 服装/道具/场景/动作/手/乱码字 0–2 分，
  判定规则（任一 0 分带图重抽、低于 70% 整镜重抽、不硬续）。
- 接单交付模板 `docs/client-delivery.md`：5 句 intake、交付清单、
  改稿边界、交付话术。

### 4. 示例与文档
- `examples/comic-drama-board.md`、`examples/weekly-report-board.md`
  用新编译器重出；新增 `examples/reference-workflow.md` 引用实测证据。
- README 成熟版：证据表、完整工作流、局限、roadmap 更新；
  2026-12-14 诚实更正保留并强化，未回退。
- `CHANGELOG.md`、`docs/workflow.md`、`docs/qa-and-recovery.md`。
- 版本号 0.1.0 → 0.2.0（pyproject 与包内一致）。

### 5. 接单包对齐
`~/workspace/proactivity/storyboard-monetize/接单包-可直接用.md`：
定价不变（前 3 单 49/99/199）；交付物与新工作流对齐（定妆图
提示词、带图说明、QA 表、台词字幕表）；文案不承诺不换脸；
状态改为待 Felix 选平台发布。

## 测试结果

- 单元测试 36 个，全部通过（`python3 -m unittest discover -s tests -v`
  → Ran 36 tests, OK）。覆盖节拍序列（1–24 镜单调性）、无元语言
  泄漏、夜景无 natural light、四重锁定重复、台词/字幕分离、
  参考图指令、定妆图提示词、工作流/QA、校验警告、风格矛盾、
  题材骨架、工具预设诚实标注、JSON schema v2、CLI 列表/strict/全流程。
- 实跑验证：README 快速开始命令、参考图示例命令、中文题材 JSON、
  `--list-genres/--list-tools/--recovery`、`--strict` 退出码 2。
- 全仓过度承诺词 grep（保证/永不/不换脸/don't drift/guarantee 等）：
  命中均为否定句（“不承诺…/not a guarantee”），无过度承诺。
- 示例中无 `Beat:` 泄漏，夜市示例无 natural light。
- 本次新生成视频：0 条（复用已有实测证据，省额度）。

## 示例输出质量自评

- 优点：提示词干净可直接粘贴，四重锁定与带图指令齐全，警告能
  在生成前拦住缺锁定/缺参考图/风格矛盾，QA 与恢复流程可执行。
- 不足：题材骨架动作是模板腔，必须按故事改写（包内已警告）；
  首帧/尾帧说明是通用模板，不如人工分镜具体；定妆图提示词未
  实测生成过图片；工具预设未逐一实测，只给通用指导；
  示例包里参考图路径是占位，会触发“路径不存在”警告（诚实但
  略显毛坯，客户版应换真实路径后重出）。

## 剩余风险与局限

1. 图片锁定仅 1 次成功复测，样本小；换工具/题材/多人同框未测。
2. 倒走等细微动态与音频未验证，成片必须人工终验。
3. 乱码招牌负面词压不住，靠避开带字物件+剪辑遮挡。
4. 定妆图本身生成质量未测，脸选错后面全错，需人工挑图。
5. 接单变现未验证：没人付费前，49/99/199 只是测试价。
6. 公开 X 帖仍写着 “locks repeated so faces don't drift”，
   day 3 更正草稿未发（Felix 已选先不发帖）。

## 待 Felix 批准事项

1. 推送以下文件到公开仓库 flee32580-jpg/storyboard-prompt-kit
   （未推送，等批准）：
   - README.md（修改）
   - CHANGELOG.md（新增）
   - MATURITY-REPORT.md（新增，本文件）
   - pyproject.toml（版本号 0.2.0）
   - storyboard_prompt_kit/__init__.py（修改）
   - storyboard_prompt_kit/cli.py（修改）
   - storyboard_prompt_kit/core.py（重构）
   - storyboard_prompt_kit/presets.py（新增）
   - tests/test_core.py（扩充）
   - examples/comic-drama-board.md（重生成）
   - examples/weekly-report-board.md（重生成）
   - examples/reference-workflow.md（新增）
   - docs/workflow.md（新增）
   - docs/qa-and-recovery.md（新增）
   - docs/client-delivery.md（新增）
   未改动：LICENSE、.gitignore、storyboard_prompt_kit/__main__.py。
2. 是否发 day 3 X 更正帖（草稿在
   ~/workspace/proactivity/2026-12-14-evening/诚实更正包-README与X.md）。
3. 接单包挂哪个平台（状态：待选平台，未挂单）。
