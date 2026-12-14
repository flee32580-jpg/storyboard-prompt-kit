# Client delivery template / 接单交付模板

For selling storyboard prompt packs as a service. The honest boundary
up front: you deliver prompts + reference workflow + QA, not generated
video, and no honest seller can promise a face will never drift —
the workflow below is how drift is caught and fixed.

卖分镜提示词包服务时用。先把边界说清：交付的是提示词+参考图
工作流+QA 核对，不含视频生成；没人能诚实承诺永不换脸，能做的是
用流程抓住漂移并重抽。

## Intake questions / 接单只问 5 句

1. 一句话故事是什么？（谁、在哪、发生什么、结尾反转）
2. 时长和画幅？（默认 60 秒、9:16）
3. 主角长什么样、穿什么？有参考图发我，没有我帮你定锁定描述并给
   定妆图提示词。
4. 风格偏哪种？（写实/国漫/电影感/治愈……）
5. 用哪个工具生成？（即梦/可灵/Runway/Grok……按工具给带图说明）

## Deliverable checklist / 交付清单

- [ ] 分镜包（Markdown 或 JSON）：逐镜 Prompt + Negative，导演提示
      与生成提示词严格分离
- [ ] 四重锁定齐全：人物 / 服装 / 场景 / 道具，每镜原文重复
- [ ] 角色定妆图提示词 + 场景定妆图提示词
- [ ] 带图生成说明：每镜带角色参考图、逐镜抽帧核对、漂移重抽规则
- [ ] 台词与字幕表独立成字段（字幕后期加）
- [ ] QA 打分清单（脸/服装/道具/场景/动作/手/乱码字）
- [ ] 明确写清：不含视频生成与配音剪辑；效果取决于客户工具；
      参考图流程降低换脸风险，但不承诺永不漂移

## Revision boundary / 改稿边界

小改 = 改动作/台词/镜头，不换故事主线、不换主角设定；换主线或
换主角算新单。改稿次数按档位（见接单包），超次数另议。

## Handover message / 交付话术（复制改）

> 分镜包交付了：先用第 1 页的定妆图提示词生成角色参考图，选定
> 一张后每一镜都带这张图生成，Prompt 原样粘贴（导演提示不要粘）。
> 逐镜生成、逐镜看首中尾帧，脸/衣服/道具对不上的那镜带参考图
> 重抽，不要接着往下生成。字幕后期加。生成效果还取决于你用的
> 工具，某一镜怎么抽都漂的话把截图发我，我帮你改锁定描述。
