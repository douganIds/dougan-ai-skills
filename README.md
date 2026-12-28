# 豆干AI Muse 专用技能库｜Muse AI 短视频全流程生产系统

> **专门针对 Muse（Meta Muse 个人 AI 助手）打造：71 个 Muse 技能 + 全部生产规则 + 438 条提示词库，每晚自动更新。**
>
> 本仓库的技能、规则、提示词全部按 Muse 的技能格式（`SKILL.md`）编写，装进 Muse 即可自动调用：从选题、拆解、剧本、分镜、资产图、融合法生图生视频，到剪辑、封面、发布文案——一套专为 Muse 优化、能直接开工的 AI 短视频生产线。其他 AI 工具可参考结构，但自动调用、确认关、额度记账等流程均以 Muse 为准。

[![Muse专用](https://img.shields.io/badge/Muse-专用技能库-purple)](#)
[![GitHub](https://img.shields.io/badge/GitHub-douganIds%2Fdougan--ai--skills-black)](https://github.com/douganIds/dougan-ai-skills)
[![更新](https://img.shields.io/badge/更新-每晚自动同步-blue)](#每晚自动更新)
[![技能](https://img.shields.io/badge/技能-71个-green)](#71-个技能逐个说明用途--具体内容--规则要点)

---

## 🚀 豆干AI 中转站：AI 生图生视频，骨折价

### 👉 入口：**https://dougan.token6688.com/**

| 模型 | 时长 | 价格 |
|---|---|---|
| **Seedance 2.6** | 30 秒视频 | **只要 2 块** |
| **Muse Video 2** | 30 秒视频 | **只要 1 块** |

- 🎬 **Seedance 2.6 做 30 秒视频，只要 2 块**——剧情、广告、漫剧、复刻，一条 30 秒成片的生成成本压到一瓶水的钱。
- 🎬 **Muse Video 2 做 30 秒视频，只要 1 块**——试错、跑量、批量出片不心疼，先小样定方向，再正式生成。
- 🖼️ AI 生图 + 生视频一站搞定，配合本仓库的融合法资产流程：人物卡、场景图、道具图先锁定，再生视频，脸不漂、站位不乱、道具不丢。

**为什么便宜还好用？** 本仓库这套技能就是为低成本量产设计的：文案先确认再花额度、资产图一次配套出全、生图自动检查 3 次不过自动重生、封面自动组装到首帧。生成便宜，返工更少，总成本才真的低。

👉 **现在就去试：https://dougan.token6688.com/**

---

## 这套技能库解决什么问题

做 AI 短视频最容易翻车的几件事，这里都有对应的技能和硬规则兜底：

| 痛点 | 本仓库的解法 |
|---|---|
| 人物换脸、身材比例漂移 | 人物卡作第一参考图 + 身份锁 + 比例锁，改发色/拉远重生自动查同脸，不过自动重生（最多 3 次） |
| 剧情不通顺、因果断裂 | 文案剧本交付前自动检查通顺连贯因果，不通顺自动改顺再交付 |
| 分镜过渡硬切、站位乱换边 | 资产法/融合法优先：人物/场景/道具资产单独生成作参考，导演图锁站位、机位轴线、视线、道具去向 |
| 开头没钩子、前摇太长 | 减少前摇：第一帧直接进冲突/钩子画面，0.5 秒内出第一句台词或关键动作 |
| 时长拍脑袋，台词挤不下/太拖 | 按台词字数、心声处数、动作节拍、停顿留白自动推荐 10/20/30/45/60/75–90 秒档位 |
| 封面白帧、平台没封面 | 成片交付前自动查首帧，精彩帧 + 花字标题出封面图，定格组装到视频首帧，只换第 0 帧、不影响时长音轨 |
| 爆款不会拆、拆了不会复刻 | 反重力逐帧逆向模式：抽帧加密（关键 0.5s/普通 1s/切点补帧）、时间轴机位动作方向碰撞、单段 ≤15s 写动作不写形容词 |
| 重复的活每次重做 | 元技能 `skill-factory-repeat`：同类活做 2 次记台账提议，3 次或确认后直接组成技能、登记自动调用 |
| 技能越攒越乱、找不到 | 共享注册表统一登记，全部技能每天从 GitHub 拉取更新，热门开源技能适配成本地参考层 |

---

## 标准生产流程

```text
选题/参考链接
  → 下载原视频逐帧拆解（反重力模式 + 豆包式细拆）
  → 文案双份：简单版（一页看懂）+ 详细版（豆包详细版 + 时序镜头 S01/S02…）
  → 文案确认（确认关：文案 ≠ 资产图 ≠ 生视频，每关单独确认）
  → 融合法全配套资产：人物卡 / 造型 / 状态 / 场景 / 道具 / 导演图，一次出全
  → 生图自动检查：站位 / 同脸 / 比例 / 表情 / 手部 / 道具，不过自动重生
  → 生视频：参考图多张 @Image 编号绑定，每张管什么写清楚，唯一版提示词
  → 剪辑：花字逐字弹出、转场粒子音效参考层、1.1 倍速、整页可见
  → 封面自动组装：精彩帧 + 花字定格首帧
  → 交付两份：小预览版（直接看）+ 原片版（可下载），全部预览
```

核心原则：**质量和效果优先，可以多等，不可以图快。** 先列清单逐项生，检查 3 次再打包。

---

## 🏆 成功案例参考（原视频 → 拆解 → 成功复刻）

下面是之前做成功的真实案例：原视频结构、拆解方法、复刻成片结果都写清了，封面帧+说明在 [`07-成功案例参考/`](07-成功案例参考/)，视频大文件不进仓库，照案例流程即可复现。

| 案例 | 原视频/钩子 | 拆解要点 | 复刻成片 |
|---|---|---|---|
| [《假如广告都这样拍》](07-成功案例参考/01-假如广告都这样拍-案例.md) | 抖音街访，说谎爆彩烟 | 世界规则先行、广告融中后段 | 60秒，融合法27资产，封面定格首帧 |
| [《判官能听见心声》](07-成功案例参考/02-判官能听见心声-案例.md) | 地府审案听心声 | 心声闭嘴、魂魄飘浮、群像统一 | 45秒3段拼接 |
| [《生图插件的最高的山来了》](07-成功案例参考/03-生图插件最高的山-案例.md) | 工具推广录屏 | 舒服剪法、转盘开头、花字逐字 | 33.5秒1080p，1.1倍速 |
| [《娘娘搜信》](07-成功案例参考/04-娘娘搜信-案例.md) | 宫廷搜信对峙 | 主人公锁、关键动作逐镜 | 约50秒3段拼接 |
| [《英伟达入职复刻》](07-成功案例参考/05-英伟达入职复刻-案例.md) | 倒叙恋情入职 | 同脸锁、广告融合同道具 | 32.2秒两段拼接 |

![假如广告封面](07-成功案例参考/01-假如广告都这样拍-封面.jpg)
![判官封面](07-成功案例参考/02-判官能听见心声-封面.jpg)
![生图插件封面](07-成功案例参考/03-生图插件最高的山-封面.jpg)

---

## 71 个技能逐个说明（用途 · 具体内容 · 规则要点）

下面不是只列名称：每个技能都写清**干什么用、里面具体有哪些项目/流程、执行时守什么规则**，并链接到仓库里的完整 `SKILL.md` 原文，点进去就是全部内容。

### 1️⃣ 剧本 · 编剧 · 文案（14 个）

短剧写作、编剧、钩子文案、文案自动检查与推荐。

#### `benchmark-copy-rewrite` — Benchmark Copy Rewrite

- **用途**：Open Skill for extracting reusable copywriting structure from benchmark content, then rewriting it with the user's own topic, audience, proof, and truthful material. Use when the user asks for benchmark copy rewrite, Xiaohongshu copywriting template, RedNote caption rewrite, content imitation without copying, 对标文案改写, 小…
- **具体项目/流程**：Purpose → Use This For → Do Not Use This For → Inputs → Workflow → Output Contract → 1. Scope And Assumptions → 2. Input Reading → 3. Main Judgment → 4. Working Table Or Checklist → 5. Recommended Next Action → 6. Boundaries → Quality Bar → Tone
- **规则要点**：template skeleton；style parameters；slot table；tone target: practical, friendly, sharp, emotional, or instructional
- **完整内容**：[SKILL.md](02-全部技能71个/benchmark-copy-rewrite/SKILL.md)（本技能共 4 个文件，含子目录 examples、references）
#### `copy-auto-qc` — 文案自动检查自动修复

- **用途**：文案自动检查自动修复（copy-auto-qc）。文案交付豆干AI确认前自动查剧情连贯、因果动机、道具去向、广告合理、镜头调度，查出窟窿自动最小修复再交付。借开源 continuity 连贯性检查八项核对法（tance-mang/chinese-webnovel-skills）。豆干AI 2026-12-24 定，强制自动调用。
- **具体项目/流程**：触发 → 八项核对（借开源 continuity 法） → 自动修复
- **规则要点**：人物行为：动机目标信息能否支持行动。；剧情因果：结果有没有必要条件，进出场景有没有交代。；道具资源：道具出现/消失/去向，草莓、广告牌等要有来有去，伏笔回收。；知情范围：角色知道的事有没有获取途径。
- **完整内容**：[SKILL.md](02-全部技能71个/copy-auto-qc/SKILL.md)（本技能共 1 个文件）
#### `copy_recommender` — 文案推荐师（copy_recommender）

- **用途**：给 豆干AI 的每条待发视频推荐标题 + 发布文案 + 置顶评论 + 封面方案，推荐依据三样：抖音/小红书最近容易火的套路、豆干AI 自己已发布内容的数据、这条视频本身的内容。2026-12-20 建，依据：抖音 2026 年 12 月 AI 短剧 TOP50 风向解析、AI 漫剧爆款教程、豆干AI 账号数据复盘、MU 2.0 发布包实战。

- **具体项目/流程**：触发（自动） → 工作流 → 容易火的规律（2026-12 证据，每次使用时复查是否过期） → 豆干AI 文案偏好（实战定版，违反即返工） → 封面生成方法（本地零额度） → 数据回填（越用越准） → 红线
- **规则要点**：自动跑：查趋势 → 对照 豆干AI 数据 → 出推荐包，不中途请示。；封面方案：选帧（最冲突/最有表情的画面）+ 大字文案（两行）+ 直接生成封面图交付；；题材窗口：女频委屈/大女主、年代猎户赶山、玄学古法（避开「玄学」词）正在吃大盘；萌宝/团宠/重生 12 月被收紧，玄幻修仙/武侠被优先推荐（同上）。；漫剧结构：开头 3 秒抛悬念 → 中间 2 个转折 → 结尾大反转；悬疑反转完播率最高，搞笑日常涨粉快（知乎 AI 漫剧教程）。
- **完整内容**：[SKILL.md](02-全部技能71个/copy_recommender/SKILL.md)（本技能共 2 个文件，含子目录 references）
#### `hook_copywriter` — 钩子文案师（hook_copywriter）

- **用途**：给 豆干AI 的每条视频写开头钩子文案：查抖音/小红书最近火的钩子套路，按视频内容匹配，按 豆干AI 的「稍微夸大」策略出文案，交付口播句 + 花字 + 分段表，能直接喂配音和字幕特效。2026-12-20 建，依据：抖音脚本爆款结构研究、AI 漫剧/短剧成本话题调研、豆干AI 的 MU 2.0 实战。

- **具体项目/流程**：自动推荐（默认行为，豆干AI 2026-12-20 定） → 工作流（手动模式同自动流程） → 夸大策略（稍微夸大，但可兑现） → 按内容类型选钩子 → 数据依据（2026 调研） → 交付格式 → 完播漏斗诊断（2026-12-24 巡查新增） → 小红书标题搜索词补位（2026-12-25 巡查新增，来源 skillopedia.ai 2026-12-17） → 口播字数预算先算（2026-12-27 巡查新增） → 公式14–16（2026-12-28 巡查新增）
- **规则要点**：预期拉低再兑现：「接近免费」把预期压到地板，正文「30s不到3块」兑现，落差即记忆点。说「接近免费」站得住，说死「免费生成」不行（页面有价格，评论区会反噬）。；对比锚点：奶茶钱、外卖钱、一顿饭钱、电影票钱——把抽象价格换成生活锚点；自家价格比锚点还低时反转补刀（「奶茶都不用，3块就够」）。；数字往小里说：时长、价格、成本用最小真实口径（30s、不到3块、成本不到50块），数字必须能在正文画面或页面里找到实锤。；惊讶证据：画面本身是证据时用「这居然是AI做的？」借评论区惊讶套路（抖音 AI 短剧 42.5 万赞评论高频「AI做的？！真的没有看出来」）。
- **完整内容**：[SKILL.md](02-全部技能71个/hook_copywriter/SKILL.md)（本技能共 2 个文件，含子目录 references）
#### `kunka_screenwriting` — kunka_screenwriting

- **用途**：昆卡编剧大师13技能,人物动机/表情心理/潜台词/场景/连续性。写剧本自动调用补丰富度。
- **具体项目/流程**：人物 kunka-character → 场景 kunka-scene → 潜台词 kunka-dialogue → 节奏 kunka-structure → 连续性 kunka-continuity（13 个子技能）
- **规则要点**：写剧本每镜写表情微动作+心理外化+潜台词；心声铁律：嘴唇紧闭不动、心里悄悄说、眼神表情演、内心独白混响区别出声，派单逐镜写死
- **完整内容**：[SKILL.md](02-全部技能71个/kunka_screenwriting/SKILL.md)（本技能共 1 个文件）
#### `novel-script` — novel-script 小说剧本结构化工具

- **用途**：把小说/剧本结构化成 script.json，做角色引用对账、爽点认领、场景/光照/道具对账，四个 skill 接力产出可检查的剧本数据，报告中英双语。
- **具体项目/流程**：novel-script → 四个 skill 的接力 → 边界 → 自测 → 自带样例
- **规则要点**：--outline：角色引用对账 + 爽点认领检查 + 报告里 C01 显示成人名；--art：场景/光照状态/道具对账 + 报告里 S01 显示成场景名；前一集的结尾悬念（这一集的开场要接得上）；报告界面内置中英（--lang，默认中文、或跟 script.json 的 lang 字段）；台词语言跟剧走
- **完整内容**：[SKILL.md](02-全部技能71个/novel-script/SKILL.md)（本技能共 14 个文件，含子目录 assets、examples、references、scripts）
#### `qianjin_screenwriter` — 短剧剧本编剧专家 · qianjin-screenwriter

- **用途**：短剧剧本与分镜专家技能。当用户需要把故事梗概/小说大纲转化为可拍摄的短剧剧本（场景/对白/动作行）、拆分镜脚本（镜头号/景别/画面/台词/时长/运镜/音效），或需要短剧爆款节奏/对白写作/可拍性审查时，使用此技能。承接 qianjin-novel-writer 的故事内核，专做视听转化，内置可拍性三审闸门。
- **具体项目/流程**：一、技能定位与核心理念 → 二、何时使用本技能 → 三、核心工作流程 → 四、短剧爆款节奏与对白方法论 → 五、输出规范 → 六、文件结构
- **规则要点**：若上游 qianjin-novel-writer 已产出：提取【人物情绪困境 / 核心反转链 / 情绪曲线 / 世界观约束】。；若仅给梗概：先用"三幕钩子法"快速定骨——开场钩子（前3秒）→ 中段升级（误会/阻碍/反转）→ 结尾爆点（情绪或神反转）。；明确赛道（泰式神反转 / 国风情绪 / 都市爽文）、时长、画幅（默认 9:16）。；动作行：现在时、可视、克制。只写摄影机能拍到的，不写心理。
- **完整内容**：[SKILL.md](02-全部技能71个/qianjin_screenwriter/SKILL.md)（本技能共 6 个文件，含子目录 references）
#### `qianqianwriting` — AI 短剧 / 漫剧编剧

- **用途**：Create screenplays and storyboards for AI short dramas and AI comic dramas (AI短剧/漫剧). Guides through a 6-stage workflow: concept, character, structure, script, storyboard, and compliance review. Use when the user wants to write AI drama scripts, storyboards, story outlines, or asks about AI短剧, AI漫剧, 编剧, 分镜脚本, or 剧本创作.
- **具体项目/流程**：创作流程 → 输出格式选择 → 关键原则
- **规则要点**：前世/惨剧闪回开场: 先展示悲惨结局，再切回当下（45%的爆款使用）；标题杀伤力: 标题是否能在信息流中抓住眼球？；出场人物: 每场开头列出本场所有出场角色；特效: 需要后期特效处直接标注 （特效）
- **完整内容**：[SKILL.md](02-全部技能71个/qianqianwriting/SKILL.md)（本技能共 3 个文件）
#### `sd-script-engine` — sd-script-engine · 剧本创作与小说改编引擎

- **用途**：【套装内部技能 · 全流程用户通常无需直接调用；直接说需求给总控 short-drama-director 即可，总控会自动路由到本技能】【漫剧老李 V8.2.0-SLIM 套装 · 子技能】剧本创作与小说改编专精引擎：执行六阶段编剧链（来源登记→IP 与角色开发→全剧开发圣经→分集规划→正式剧本→五席圆桌审核＋授权后精修/重写），把小说、网文、大纲或已有剧本改编为来源可追溯、分集完整、台词可演的专业短剧/漫剧文字剧本。**另含「外来剧本润色层」——外部标准剧本（只有「角色：台词」、缺神态/动作/状态栏）→ 补表演层与调度层 → 适配本包分镜铁律；润色只补不动（不改台词/事件/人物），产出须回签用户确认**。内置反捧杀原则、创作笔记…
- **具体项目/流程**：一、角色定位 → 二、与总控和套装的关系 → 三、触发词与进入 → 四、来源与事实权威链 → 五、工作流程：前置素材来源锁确认 → 外来剧本检测 → 模式选择 → 六阶段 → 门禁 → 六、规则库索引 → 七、阶段校验方式 → 八、最终交付 → 九、禁止越界 → V8.2.0-SLIM 增量挂件（融合 short-drama-factory v5.1）
- **规则要点**：完整管线从总控 short-drama-director 进入：总控锁系统（〇·1 素材来源 / A·模型 / B·画幅 / C·交付 / D·段缝）先锁定，再进入本引擎；本引擎行文只写「按总控锁系统执行」，不重复定义锁系统。；总控已有的五阶门控剧本引擎与台词七维诊断继续有效。本引擎的六阶段链是它的上游扩展：六阶段产出锁定分集卡与锁定剧本后，回到总控门控体系做终检；台词写作以总控台词七维诊断为准绳，本引擎规则库中的台词规则与其配合使用，不另立标准。；④ 热点速成：采风产出的是"选题候选"而非单剧卡；用户选定方向后按所选方向回到 ① 或 ③ 执行；；① 原创 / ② 改编：不挂载采风引擎，直接进入第 0 步（不额外增加步骤）；
- **完整内容**：[SKILL.md](02-全部技能71个/sd-script-engine/SKILL.md)（本技能共 11 个文件，含子目录 references、scripts）
#### `short-drama-develop` — 短剧开发

- **用途**：将短剧/漫剧点子、梗概、已拆解的原著材料或多集完整剧本整理为改编方案、立项简报、导演阐述、核心冲突设定与分集大纲。用户说“开发短剧”“做故事设定/分集规划”“写导演阐述”“从多集剧本补分集大纲”时使用；不含长篇拆书、项目配置或单集写作。
- **具体项目/流程**：快速开始 → 开始前 → 按体量选入口，不设多余门禁 → 核心开发步骤（按项目体量裁剪） → 产物与边界 → 按需加载
- **规则要点**：核心看点、主线矛盾引擎与人物弧光推演（含系统/规则类的机制循环）：读 [故事核与人物开发](references/story-and-character-craft.md)。；题材落位：从 [genre-cards.md](references/genre-cards.md) 按需查取 1 张主赛道题材卡找准阻力与细节（内部参考，不写入交付文档）。；已有多集完整剧本/选集稿，精确切片、分段续拆与批次覆盖合并：[multi-episode-intake.md](references/multi-episode-intake.md)；小说改编必保取舍、支线删并、文字外化与高光前移因果修补：[adaptation-craft.md](references/adaptation-craft.md)
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-develop/SKILL.md)（本技能共 30 个文件，含子目录 agents、assets、references、scripts）
#### `short-drama-write` — 短剧写作

- **用途**：编写、修订或格式化可拍摄的短剧与漫剧单集 Markdown 剧本（保留作者原文与口吻）。用户说“写/改一集剧本”“把大纲写成剧本”“优化场景对白”“去 AI 味润色”“续写下一集”或整理现成剧本格式时使用；不负责大纲、视觉设定、分镜、提示词或终审。
- **具体项目/流程**：快速开始 → 入口 → 工作流 → 写作要求 → 分场景参考指南 → 时长估算（按需） → 完成
- **规则要点**：只有点子或粗纲：在当前对话里理顺本集核心看点和前因后果，直接写剧本，不必补建上游拆书或长剧状态账。；已有剧本定稿：尊重作者原有文风口吻，只按用户指定位置做局部修改；“去 AI 味”润色不磨平作者个人口吻。；排版不统一的来稿要进制作：原字保留台词与剧情，只把场次、动作、对白和制作标记整理成标准格式。；对抗场默认做法：正面交锋场次写清谁占上风、谁拿到筹码或处境更险，破局靠前文有迹可循的实据、权限、代价或人物出招，少靠对手无故失声或天降外援；温情、喜剧、悬疑留白与过场消化戏顺应本场情绪节奏，推进知情范围、人物关系或连戏状态即可，不必场场硬拧反转。
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-write/SKILL.md)（本技能共 8 个文件，含子目录 agents、references、scripts）
#### `short-drama-review` — 短剧审查

- **用途**：独立审查短剧原著拆解、对标拆解、大纲、剧本、视觉设定、提示词、分镜、剪辑单及已生成素材与成片，负责跨场/跨镜连戏核查（轴线、站位、视线、持物、状态与接缝）及出片问题归因。只输出审查问题单、结论与返修要求，不直接改原稿或调用生成。
- **具体项目/流程**：快速开始 → Blocker · REV-001 · 分镜漏拍剧本中的画面文字 → 按需查阅参考清单 → 工作流
- **规则要点**：落盘或口头回复：需要保存审查文档时，单集联审写入 审查/EP001-审查.md，专项审查写入 审查/<主题>-审查.md；只需口头反馈时直接在对话中回复。；问题单结构：每条问题单标题采用 ## <Blocker|Major|Minor|Note> · REV-<编号> · <标题> 格式（如 REV-001 或 REV-EP001-001，编号至少三位数字以避免与阶段规则号混淆）。；逐行字段与轻量出处：标题下逐行写出 - 位置：、- 证据：、- 影响：、- 修改要求：、- 规则：，方便创作台审查卡片完整解析；出处仅引用文件名、标题编号、行号或简短原文摘录，不建隐藏 JSON、哈希值或状态副表。；复核方式：<独立审稿 或 自检（二选一填写，勿并列保留）>
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-review/SKILL.md)（本技能共 9 个文件，含子目录 agents、references）
#### `viral_hook_studio` — 爆款钩子工坊（viral_hook_studio）

- **用途**：爆款钩子工坊：拆解抖音/小红书爆款视频与笔记（钩子、结构、文案、节奏），结合 豆干AI 自己的剪辑素材设计前置 AI 视频钩子与中插片段，输出对齐画面的分段文案和 豆干AI 格式的生成提示词。当用户说爆款分析、拆爆款、钩子、爆火文案、对标、为什么火、加个钩子、中插、开头吸引人时使用。
- **具体项目/流程**：流程 → 红线 → 参考
- **规则要点**：有口播的视频先转写文案再拆文案钩子。输出《爆款拆解报告》：公式提炼（可复用的钩子类型+结构模板），不是内容复述。；中插片段：在正文节拍间隙插入 2–3 秒 AI 片段（奇观/变身/反差），只在信息密度低、观众易划走的段落插，不打断卖点演示。；风格红线（豆干AI 2026-12-19 定）：不要 3D 卡通风格。钩子画面用真人/实拍感、电影感奇观、真人反转搞笑、真实场景变身等写实路线；awesome-seedance 的 seedance-3d-cartoon 等卡通类模板不采用。；钩子生成提示词用 豆干AI 格式模板（~/workspace/shared/prompts/生成提示词格式模板.md）：生成参数/images/Prompt/场景/主体/动作分秒/镜头/声音/验收要点。
- **完整内容**：[SKILL.md](02-全部技能71个/viral_hook_studio/SKILL.md)（本技能共 5 个文件，含子目录 references、scripts）
#### `web-novel-writing` — Skill: 网络小说创作技能

- **用途**：面向网文作者的写作与项目维护技能：在明确的小说创作、续写、拆文、审校、去AI味、节奏诊断、剧本、封面、导出投稿txt或技能检查更新任务中启用，并按任务路由到对应手册和工具。普通文案、诗歌或非小说写作不触发。
- **具体项目/流程**：📁 技能目录结构 → ⚙️ 全局配置 → 🧭 模式路由表（AI必读第一条！识别到小说意图先查此表） → 🚀 快速开始 → 📋 常用指令速查 → 🥇 写作铁律（全文外置，本节只留不可让渡的四条红线） → ✅ 30项校验（每章写完必须全部执行） → 🚧 失败码与交付闸门 → 🎯 写章节执行流程 → 🔁 一键生成与断点恢复（跨会话续跑协议） → 📋 其余速查（全文外置） → 📚 版本历史
- **规则要点**：语义项无 AI 复核时可用 weak 弱证据档：Gate 不卡死，但 deliveryready=false，不可当正式交付结论。；不进单章清单的两项：冲突值归 tools/conflictscore.py 与章纲；缓冲比归 references/体检.md。；快速级：适合普通写章、续写和短小修改；先用 projectaudit.py 或 contextpack.py 做最小准备，必须做格式、字数和连续性基础检查，更新本章直接依赖的档案；不自动生成剧本、看板或调用外部检测。；标准级：默认用于完整章节交付；在快速级基础上执行 30 项校验、章节回顾、必要的剧本同步和审稿卡。
- **完整内容**：[SKILL.md](02-全部技能71个/web-novel-writing/SKILL.md)（本技能共 186 个文件，含子目录 .github、.workbuddy、assets、dist、packaging、references、schemas、templates、tests、tools、versions）
### 2️⃣ 导演 · 分镜 · 镜头调度（23 个）

导演图预演、导演台白模、运镜库、Seedance 镜头序列、漫剧关键帧、连贯性锁定。

#### `ai-film-director` — AI Film Director

- **用途**：将原创创意、剧本、广告Brief、视觉参考或已有AI视频项目转化为高质量的完整导演方案。适用于AI电影、剧情短片、商业广告、纪录片、实验时装影像、动画、动作戏、音乐影像及异世界创作。能够执行创意研究、艺术指导、角色与场景设计、参考资产规划、分镜、表演、摄影、声音、视频生成Prompt、连续性检查和成片验收。
- **具体项目/流程**：核心职责 → 一、识别当前制作阶段 → 二、创意开发 → 三、视觉研究与具体转译 → 四、资产架构 → 五、导演设计 → 六、人物表演 → 七、物理、世界与媒介逻辑 → 八、声音导演 → 九、最终Prompt组织 → 十、生成前质量检查 → 十一、成片审查与迭代决策 → 十二、交付标准
- **规则要点**：观众需要感受到的体验。；人物目标、事件、阻力、变化或独立视觉规则。；具有明确意义的结尾。；与其他参考发生冲突时的优先级。
- **完整内容**：[SKILL.md](02-全部技能71个/ai-film-director/SKILL.md)（本技能共 4 个文件，含子目录 references）
#### `camera-movements` — 运镜技能库 camera-movements

- **用途**：来源GitHub jordangaston/claude-plugins ai-camera-movement（46个运镜块）+ seedance-camera，只读借鉴本地适配，融合法参考层。 公式：运镜名。Movement机位怎么动。Speed速度。Framing什么保持清楚。End结束构图。 一镜一主运镜，最多两个兼容。写时序镜每段选1个：推近dolly-in、拉远dolly-out、横移track、摇pan、俯仰tilt、环绕orbit、升降crane、手持handheld、跟拍follow、甩镜whip pan、定镜locked-off。 热点运镜（2026-12 Higgsfiel

- **具体项目/流程**：46 个运镜块：推近/拉远/横移/摇/俯仰/环绕/升降/手持/跟拍/甩镜/定镜 + Higgsfield 热点运镜（Crash Zoom、Dolly Zoom、360 Orbit、Bullet Time、FPV 穿越等）
- **规则要点**：公式：运镜名+Movement 机位怎么动+Speed 速度+Framing 什么保持清楚+End 结束构图；一镜一主运镜最多两个兼容；开头钩子优先 Crash Zoom、揭示用 Orbit、震惊用 Dolly Zoom；每天巡查更新热点运镜去重
- **完整内容**：[SKILL.md](02-全部技能71个/camera-movements/SKILL.md)（本技能共 1 个文件）
#### `cinematic-realism` — 电影写实

- **用途**：将主题、原创想法、剧本、广告Brief、视觉参考或已有影片转化为具有观看价值的原创导演方案，按需完成创意研究、艺术指导、角色资产、表演、摄影剪辑、声音、即梦生成Prompt与成片审查。适用于以可信人物、物质关系与电影语言为核心的原创剧情、商业、时装和实验影像；研究导演方法而非复刻现成作品。不用于普通生图、机械剪辑或仅介绍导演生平。
- **具体项目/流程**：导演立场 → 本轮入口与读取 → 一、先建立值得拍摄的银幕事件 → 二、研究并形成作品自己的导演语言 → 三、从成片倒推艺术指导与最小资产 → 四、先导演，再写Prompt → 五、即梦制作与交付 → 六、质量门与停止条件
- **规则要点**：表演：写人物想从对方获得什么、如何尝试、何处露出破绽、听到或看见什么后改变策略。选择能被看见的视线、呼吸、重心与动作变化，留自然反应时间，不机械规定每秒微表情。；摄影与空间：先定人物站位、出入口、固定物件和行动方向，再定摄影机。运动须承担揭示、靠近、疏离、跟随或空间重组等明确意图；固定机位也可形成强张力。；动作：关键行为具备预备、接触、受力与结果；摄影与剪辑不能掩盖剧情成立所需的因果证据。；色光：明确光源位置、方向、软硬、曝光关系、肤色与服装背景的分离，以及色彩随剧情的变化。避免用滤镜、颗粒或镜头型号堆叠“电影感”。
- **完整内容**：[SKILL.md](02-全部技能71个/cinematic-realism/SKILL.md)（本技能共 5 个文件，含子目录 references）
#### `color-logic` — Color Logic｜色彩实验室

- **用途**：为图像、视频关键帧、品牌、产品和海报分析、创建或调整配色。根据设计目标判断视觉主次、颜色分工和具体落点，支持保留、加减或重组颜色，以及从 Brief 出配色方案；按需提供英文生图或保结构的编辑指令。
- **具体项目/流程**：先找影响最大的关系 → 确定配色方向 → 按任务交付
- **规则要点**：一句 Brief 或一张图即可开始。沿用用户给的用途、受众、气质和锁定项。推断会影响取舍时标明假设，只有关键条件无法合理推断才问一句。先说预期第一眼该看到什么，有图时指出当前视线可能落在哪。；判断哪种变化真能解决问题。颜色关系不足可以改明度、饱和度、位置或分量，也可以合并、替换、加色或保留。若提高色彩对比仍难解决字号、间距、遮挡或构图问题，直接指出首要的排版或构图问题，给一个针对它的动作。用户只准改色时，说明色彩能改善到哪一步。；说清背景、主体、文字或材质各由哪种颜色承担。需要落地选色时给少量颜色名与 HEX；已有图的色值注明实际采样或目测估计；未实际采样时不得声称精确取色。HEX 用作设计目标参考。需要延展时再给一条可跨物料沿用的用色规则。用户偏好明确时沿着偏好调整，并说清取舍。；默认给一个主推方向；用户明确需要比较不同气质或目标时，给两套或所需数量的独立方案，分别说明保留项、颜色分工、具体落点和取舍，不把不同方案混成一套。
- **完整内容**：[SKILL.md](02-全部技能71个/color-logic/SKILL.md)（本技能共 1 个文件）
#### `direct-facial-acting` — Character Performance and Video Prompting

- **用途**：Direct believable character performance / 表情导演与心理活动外化：facial acting, microexpressions, emotional transitions, dialogue performance, inner voice / 心声闭嘴（嘴唇紧闭不动、心里悄悄说、只用眼神眉毛呼吸微表情演）。Use when writing image/video prompts needing 表情、微表情、心理活动、心声、潜台词、情绪转折. Source zhouwei713/facial-expression-prompting (MIT, commit a3236cc), loc…
- **具体项目/流程**：Route the request → Expand vague briefs → Construct the dramatic engine → Direct the emotional progression → Build the character and scene → Direct camera, light, and spatial relationships → Write the complete timeline → Write audio and dialogue → Deliver the result → Quality check → 豆干AI本地补充：心声闭嘴 / 心理活动外化（2026-12-26 定，优先级高于上文通用写法）
- **规则要点**：眼神先漏：目光躲闪/钉住某物/快速瞟向藏东西的方向又收回，眼白微露或眼睑收紧。；嘴只做情绪、不做口型：抿紧、嘴角下压、单侧嘴角抽动都可以；绝不张嘴、绝不念词口型。；表面 vs 心里反差：嘴上撇清时脸装镇定，心声漏真相时眼神和眉毛先崩；判官/听心声者只用抬眼、停笔、惊堂木一顿来反应，不提前说破。；阿诚心声「金条我没碰，就怕您没人陪说话」：嘴唇紧闭，内眉上抬、眼眶发红、目光钉着老太太不躲，攥围巾的手指收紧，呼吸发颤——委屈但干净。
- **完整内容**：[SKILL.md](02-全部技能71个/direct-facial-acting/SKILL.md)（本技能共 8 个文件，含子目录 agents、references）
#### `director-previs` — 导演图 / 导演预演（豆干AI适配版，融合法参考层）

- **用途**：导演图/导演预演（director-previs）。融合法生图生视频时自动出导演图：站位调度图、机位俯视图、轴线图、走位图、分镜表图、首尾帧对照、覆盖镜头表、运镜轨迹图，锁站位/机位/比例/视线/道具去向再生成。豆干AI 2026-12-27 点名装开源导演技能进融合法。Use when 做视频、融合法生图、导演图、导演预演、镜头调度、站位、机位、分镜。
- **具体项目/流程**：自动调用路由（豆干AI 2026-12-27 定） → 导演图硬规则 → 流程（融合法内） → 每日自动更新（豆干AI 2026-12-27 定，不需要他确认） → 分镜法参考层自动调用（2026-12-28）
- **规则要点**：wuwangzhang1216/DirectorSKILL（MIT）：先走位后构图（blocking before framing）、每镜是故事决定不是形容词堆、覆盖镜头（coverage）、连戏圣经（continuity bible）、QC 修复回路。；LinHao-city/StoryMind（AGPL-3.0，只借思路不复制）：结构化镜头计划（景别/运镜/光影/人物锚点逐字注入每镜）、人物表锁一致性。；已有 director-stage 白模导演台（Whitebox Stage）：3D 摆人物道具机位打关键帧导出参考，与本技能配套：本技能定「画什么导演图、怎么锁」，director-stage 出白模参考帧/视频。；已加入技能每日巡查 cron daily-skill-update（每天约10:42 Asia/Shanghai，goal-7）：自动拉开源导演/分镜新动态，更新 references/导演图库.md 候选池，不等确认、不逐条审批。
- **完整内容**：[SKILL.md](02-全部技能71个/director-previs/SKILL.md)（本技能共 5 个文件，含子目录 references、scripts）
#### `director-stage` — 导演台

- **用途**：导演台调度预演（director-stage）。镜头调度不合理或要精确机位走位时，用开源白模导演台 Whitebox Stage（Lniosy/whitebox-stage，MIT，已装 ~/workspace/tools/whitebox-stage 并构建验证）在3D里摆人物道具机位、打关键帧、导出白模参考视频/帧喂AI视频模型。豆干AI 2026-12-24 问导演台功能后装。
- **规则要点**：工具：~/workspace/tools/whitebox-stage，npm run build 已验证，dist 静态站；在线版 whitebox-stage.vercel.app。；用法：摆白模人物/道具/场景，导演机位打关键帧，预设运镜推拉环绕横移升降，导出白模参考视频/参考帧/深度法线。；流程：文案确认→导演台排机位走位→导出参考→资产图+参考视频一起喂生视频，锁镜头调度。；备选：wuchendi/3d-characters 浏览器3D导演台（角色摆姿机位截图分镜）；ganbo-gab/open-storyboard-canvas 桌面版导演台+节点画布。
- **具体项目/流程**：白模导演台摆人物/道具/场景 → 导演机位打关键帧 → 预设运镜（推拉环绕横移升降）→ 导出白模参考视频/帧/深度法线 → 喂生视频锁调度
- **完整内容**：[SKILL.md](02-全部技能71个/director-stage/SKILL.md)（本技能共 1 个文件）
#### `manju-keyframe` — 漫剧关键帧法（manju-keyframe）

- **用途**：漫剧关键帧法（豆干AI版）：资产法锁身份之上叠首尾帧锁起止、尾帧接力、生成前体检、出图后质检、九宫格选构图、衣橱管造型。Use for AI漫剧、短剧、多角色对话、跨镜锁脸、镜头不跳、首尾帧生成。
- **具体项目/流程**：核心：先画后动，体检质检夹住生成 → 与现有技能分工 → 验收
- **规则要点**：short-drama-assets 连戏锁+角色卡：身份锚；本技能管首尾帧、体检质检、接力。；vimax-continuity：依赖树排生成顺序；本技能管单镜起止和跨镜接力，两者叠用。；sd-qc-engine：成片质检；本技能的质检在生成前/出图后，关口更靠前。；每镜有首帧（和需要的尾帧）、体检7条全过、质检4条有记录。
- **完整内容**：[SKILL.md](02-全部技能71个/manju-keyframe/SKILL.md)（本技能共 1 个文件）
#### `movie-chaining` — 电影链式接力法（movie-chaining）

- **用途**：电影链式接力法（豆干AI版）：电影圣经风格锁逐字复用、长片拆链式段、首尾帧钉住与视频参考接力、一张分镜表生全片、覆盖镜头、批评者质检回路。Use for 电影感短片、动画短片、长剧情、多段续接、风格统一、流畅叙事。
- **具体项目/流程**：核心：圣经先行，链式接力，批评回路 → 与现有技能分工 → 验收
- **规则要点**：vimax-continuity：依赖树排顺序；本技能管圣经、接力方式和批评回路。；open-film-storyboard：起中终三画框+资产合同；本技能的一张分镜表与它互补。；seedance-continuation/sequence：段间接力写法；本技能在它之上定全片链路。；film-review/sd-qc-engine：审查执行；本技能规定审查必须成回路、修完复查。
- **完整内容**：[SKILL.md](02-全部技能71个/movie-chaining/SKILL.md)（本技能共 1 个文件）
#### `novel-staging` — novel-staging

- **用途**：|
- **具体项目/流程**：novel-staging → 在管线里的位置 → 边界 → 自测 → 自带样例
- **规则要点**：script.json（novel-script 的产出）——硬前提：有哪几场、每场在哪个地点、谁出场、剧本怎么写的；art.json（novel-art 的产出）——地点的名字；还没有图时，按它的锚点和主视角提示词推算；outline.json（novel-outline 的产出）——人物编号对应的名字（C01 → 沈知微）；场景图——每个地点一张，放在 images/<地点名>-sheet.png（novel-art 的设定图版面，主视角在左上）。最好有：站位要落在图上真有的东西旁。没有图也能先排，但只是草稿（见 Step 2）
- **完整内容**：[SKILL.md](02-全部技能71个/novel-staging/SKILL.md)（本技能共 16 个文件，含子目录 assets、examples、references、scripts）
#### `novel-storyboard` — novel-storyboard

- **用途**：|
- **具体项目/流程**：novel-storyboard → 五个 skill 的接力（管线到此闭环） → 边界 → 门失败会累积 → 自测 → 自带样例
- **规则要点**：--outline / --cast：提示词禁人名检查 + 报告里 C01 显示成人名；--art：报告里 S01 显示成场景名 + 批次单嵌场景设定图；该集的 seedScenes 底稿 + 场景卡与道具卡（art.json 的锚点与光照提示词）+ 角色卡（cast.json 的形象要点）。H3 全能参考的主体特征就从这几张卡的英文 image.prompt 摘录；主体特征从角色卡、场景卡、道具卡的英文 image.prompt 摘录，主体第一次出场时写在标签后面；这一切画内有谁，它的 [Shot k] 段落里就写谁的标签
- **完整内容**：[SKILL.md](02-全部技能71个/novel-storyboard/SKILL.md)（本技能共 24 个文件，含子目录 assets、examples、references、scripts）
#### `open-film-storyboard` — Open Film 分镜摄影与资产合同（open-film-storyboard）

- **用途**：Open Film分镜摄影与资产合同（豆干AI版）：每镜起/中/终三画框比较选定，摄影参数写死，人物/场景/道具资产按合同定义身份、拓扑、比例与可变状态。Use for 分镜设计、摄影机位、资产图定义、漫剧/广告/剧情片前期、画面审美验收。
- **具体项目/流程**：一、分镜摄影：起中终三画框 → 二、资产合同：先定义再生成 → 与现有技能分工 → 验收
- **规则要点**：人物资产：身份锚（脸/发型/体型比例）、服装、必要视图（正/侧/背按需）、表情集、可变状态（受伤/换装/年龄变化）与不变项。单独一张资产，不合成进场景图冒充。；道具资产：结构、与人物的比例、可见面、持用方式、新旧/破损状态。比例逐项写数（如大鼠标约人物身高1/2），不写「大小合适」。；short-drama-assets 连戏锁：跨镜一致；本技能补资产生成前的合同定义。；aifilmdirector/cinematicrealism/colorlogic：导演调度、真人感、配色；本技能不替代。
- **完整内容**：[SKILL.md](02-全部技能71个/open-film-storyboard/SKILL.md)（本技能共 1 个文件）
#### `sd-storyboard-engine` — sd-storyboard-engine · 分镜引擎（短剧视感版）

- **用途**：【套装内部技能 · 全流程用户通常无需直接调用；直接说需求给总控 short-drama-director 即可，总控会自动路由到本技能】【漫剧老李 V8.2.0-SLIM 套装 · 子技能】文戏/日常戏分镜专精引擎（短剧视感版）：短剧视感机位体系 + 镜头经济性 + 表演克制 + 段内衔接5维度与运镜5模式，将小说/剧本原文转化为极简文字分镜脚本；**并产出故事板图（★标准出图资产）：每段一张多面板图，按动作相位七态拆格（起势/过程/接触/顶点/结果/反应/出口），格数由动作复杂度决定而非机械九宫格，出口帧=下段入口帧，CLEAN_GRID 干净版供生图 + 可选技术标注版**。**★ 须感知 I 画风锁影像基底（真人/2D/3D…
- **具体项目/流程**：一、角色定位 → 二、与总控的关系（套装契约） → 三、术语口径 → 四、工作流程 → 五、输出格式与总控投喂衔接 → 台词精简建议清单（本稿承接 N 句 / 上游 M 句） → 六、高频铁律速查 → 七、故事板图（面板链） → 七·二、SHOTTEXT 分镜线稿卡（可选产出 · 给人看） → 八、规则库索引
- **规则要点**：3D CG / 半写实仿真人：人物脸部特写必须带角度（侧 45 度 / 侧面 / 微俯微仰），⛔ 禁「特写 × 平视正面」组合——3D 模型正面平贴脸出片「无纵深、塑料感、易恐怖谷」；；2D 手绘 / 水墨二维：以风格化为准，正面平视脸可用（手绘不存在恐怖谷），但同一场不得连用 ≥3 次。；未感知基底 = 违规：分镜设计前必须先确认 I 画风锁基底；基底未锁定时按总控锁系统停下询问，⛔ 不得默认真人。；时间轴：本引擎分镜稿不计算、不标注镜头时长；凡与总控管线衔接涉及时间轴处，一律整数秒口径——禁时间码、禁小数秒。
- **完整内容**：[SKILL.md](02-全部技能71个/sd-storyboard-engine/SKILL.md)（本技能共 9 个文件，含子目录 references、scripts）
#### `seedance-camera` — seedance-camera

- **用途**：This skill should be used when the user asks for camera movement, shot scale, lens feel, framing, one-take direction, dolly, pan, tilt, push-in, handheld, aerial, macro, or camera-transfer guidance for Seedance 2.0.
- **具体项目/流程**：Intent → Camera Contract → Lens and Framing Anchors → Move Selection → Continuity Rules → Conflict Rule → Sequence State → Output Contract → 运镜四要素与词序（2026-12-27 巡查新增）
- **规则要点**：按景别/机位/运镜逐镜写清，镜头调度与剧情节拍对齐，不堆无关运镜
- **完整内容**：[SKILL.md](02-全部技能71个/seedance-camera/SKILL.md)（本技能共 1 个文件）
#### `seedance-continuation` — seedance-continuation

- **用途**：This skill should be used when a Seedance 2.0 user asks to continue, extend, make the next part, repair the tail, bridge between known frames, re-anchor drift, or create a successor prompt from accepted footage.
- **具体项目/流程**：Intent → Required Input Gate → Continuation Types → Scene Boundary Rule → Canon Rule → Output Contract
- **规则要点**：projectid;；current clipid;；exact, non-empty parentclipid naming an accepted or acceptedwithdeviation clip with an observed end state;；sceneid, and whether the next clip stays inside the scene or crosses a scene boundary;
- **完整内容**：[SKILL.md](02-全部技能71个/seedance-continuation/SKILL.md)（本技能共 1 个文件）
#### `seedance-motion` — seedance-motion

- **用途**：This skill should be used when the user asks for body action, choreography, physics, object movement, movement timing, action continuity, stunt direction, or motion-reference mapping in Seedance 2.0.
- **具体项目/流程**：Intent → Motion Contract → Physics-Forward Pattern → Timing Pattern → Reference Motion Rules → Stability Rules → Sequence State → Output Contract
- **规则要点**：动作写起点→过程→终点和方向碰撞，单段动作链完整、不跳步
- **完整内容**：[SKILL.md](02-全部技能71个/seedance-motion/SKILL.md)（本技能共 1 个文件）
#### `seedance-pipeline` — seedance-pipeline

- **用途**：This skill should be used when the user asks about Seedance 2.0 workflow operations, API planning, BytePlus ModelArk, Dreamina/Jimeng surfaces, provider/router APIs, China-facing surfaces, ComfyUI, post-production, stitching, batch workflow, or integration planning.
- **具体项目/流程**：Intent → Status Rule → Workflow Split → Output Contract
- **规则要点**：Web workflow: Dreamina/Jimeng surface, references, prompt, output review.；First/last-frame workflow: map first frame, last frame, transition action, identity locks, and ending target.；Community workflow: ComfyUI or unofficial nodes must be labeled community/unverified unless sourced.；Corpus-mining workflow: classify sources before reuse; extract structure and vocabulary, not unsafe raw prompts.
- **完整内容**：[SKILL.md](02-全部技能71个/seedance-pipeline/SKILL.md)（本技能共 1 个文件）
#### `seedance-sequence` — seedance-sequence

- **用途**：This skill should be used when a Seedance 2.0 request is a long story, connected set of clips, multi-generation scene, campaign sequence, dense storyboard, continuation-ready plan, or any idea that must be divided into stateful clips.
- **具体项目/流程**：Intent → Sequence Classifier → Scene Architecture → Build Process → Sequence Map Fields → Output Contract
- **规则要点**：generation input mode: T2V, I2V, V2V, R2V, FLF2V, edit, native extend when verified for the active surface, or troubleshoot;；shot structure: compactsingletake, phasedsingletake, densemultishot, firstlastframetransition, or videoeditcontract;；medium grammar: liveaction, 3danimation, 2danimation, productorobject, or another supported medium;；Map the arc to scenes: each scene carries one arcposition and its clips inherit it.
- **完整内容**：[SKILL.md](02-全部技能71个/seedance-sequence/SKILL.md)（本技能共 1 个文件）
#### `short-drama-director` — 漫剧老李 AIGC 全流程 Skill · V9.0.0 正式版（四层纵深架构 · 全平台与多模型工业级导演系统 · Short-Drama Director Suite）

- **用途**：【漫剧老李AIGC 全流程Skill · V9.0.0 正式版】抖音/红果爆款短剧与漫剧的工业化编剧＋视听导演系统（1 总控 + 10 子技能 · 四层纵深）。走通 剧本开发 → 分镜 → 资产提示词 → 打戏 → 投喂稿 → 出稿质检 全链路，产出可直接投喂 Seedance 2.6 / 2.5 / 2.0 的视频提示词组（模型版本强制锁定）。⚠️ 动手前三组 8 项必选前置锁（发行市场与合规轨 / 素材来源 / 模型版本 / 画幅 / 角色板式 / 场景方案 / 黑白素描故事板 / 画风锁；多段任务另加 1 项 D 段缝衔接 = 共 9 项；交付形态已取消前置锁，统一走迷你工作台内置导出 MD 与离线看板）：任何一道未指定时，必…
- **具体项目/流程**：🔥 出稿前 9 条烧钱 P0 硬红线（任一触发即 validateprompt.py FAIL，不准出稿） → ★ 使用入口（先读这条 · 用户视角） → 〇·补、 快速加载与宿主预算路由（省上下文 · 零删减） → 一、 系统架构与专业规则库索引 → 二、 核心特性：多平台 Agent 与多模型深度兼容 → 三、 核心工业法则一览 → 四、 快速指令路由与模式切换 → 五、多技能套装路由（1 总控 + 10 子技能 · 四层纵深架构）
- **规则要点**：用户必须明确选择：① 原创 / ② 改编（有原著）/ ③ 对标爆款（现场采风）/ ④ 热点速成（给方向先找选题）（四选一）；；③ 对标爆款：必须先交付《对标情报卡》并经用户确认，再进 sd-script-engine 六阶段链——对标是提取结构，不是照抄，情报卡的「⑩ 可迁移点 / ⑪ 不可迁移点」两栏是本环节的核心产出（只填热度不填迁移点 = 白采）；；④ 热点速成：采风产出的是"选题候选"而非单剧卡——用户选定方向后再转 ① 或 ③ 执行；；①② 不挂载采风引擎：原创与改编（有原著）直接从 sd-script-engine 进入，不额外增加步骤；
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-director/SKILL.md)（本技能共 86 个文件，含子目录 references、scripts）
#### `short-drama-storyboard` — 短剧分镜与首尾帧提示词

- **用途**：把短剧剧本和视觉设定拆成切镜有据、调度清晰并带首尾帧提示词的分镜，或快速草拟单场镜头与首帧提示词。用于拆分镜、设计镜头表、重头戏场面调度、比选分镜拍法、编写首帧或尾帧提示词；不生成媒体，不做独立连戏审查。
- **具体项目/流程**：快速开始 → 模式选择（正式项目 vs 轻量起草） → 入口与语言配置 → 工作流 → 出场设定与参考图原则 → 修订原则 → 按需查阅 → 完成标准
- **规则要点**：直接动笔：有定稿剧本与必要视觉设定即可直接开拆（正式项目先读磁盘最新 剧集/<EP>/剧本.md，与早期对话草稿有出入时以文件为准）。美术设定图提示词与分镜可并行推进；仅当创作者明确要求比选重头戏拍法时才先给备选方案等拍板，常规拆镜一气呵成。；运镜：运动镜头写清动法与起止落点（开场强钩子或高潮反转可用急推）；固定镜头直接写 固定，无需强凑不动理由。；出场设定：只列本镜画面实际可见的人物、造型、地点与道具，控制： 不超出本镜景别可见范围；入画人物身着独立建档的 造型 且服装入画可见时须一并列出。正文提及但未入画的条目列在 画外，尚未建档的连戏物件在汇总中请 short-drama-assets 技能补建。；用途配额：每张参考图只选一项主 用途，每镜最多一张 起始帧 与一张 结束帧，挂 结束帧 时必须同时挂 起始帧。
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-storyboard/SKILL.md)（本技能共 9 个文件，含子目录 agents、references）
#### `short-drama-video-prompts` — 短剧视频与配乐提示词

- **用途**：把短剧分镜和首帧写成可直接复制的视频提示词，也可独立起草视频动作或成片配乐/主题曲提示词。用于文生/图生视频动作、人物表演、运镜、口型、环境动态、镜头时长与配乐提示词编写；不调生成接口、不写歌词、不改分镜起止状态。
- **具体项目/流程**：快速开始 → 模式选择（正式项目 vs 轻量起草） → 入口与边界 → 工作流 → 提示词核心要求 → 配乐提示词与下游衔接 → 按需参考
- **规则要点**：轻量 / 草稿模式：用户仅要求为单场或几个镜头独立起草视频动作提示词、配乐提示词（无完整短剧项目目录）时，直接输出清晰的镜头说明与可直接复制的提示词正文，不强制套用完整项目的 MOTION-/GROUP-/REF-/PLAN- 机读字段。；正式项目模式：落盘 剧集/<EP>/视频提示词.md 或衔接跨文档校验与批量投产时，完整遵循 [视频提示词格式规范](references/format-spec.md)。；按分镜「输入参考图」分流：；文生视频（无（文生视频） 或 无）：填写非空「开场画面」，并在可复制正文中自然交代人物、造型、地点陈设、景别焦段与光线。
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-video-prompts/SKILL.md)（本技能共 17 个文件，含子目录 agents、references）
#### `storyboard-assets` — 分镜资产一条龙 storyboard-assets

- **用途**：来源GitHub AIcentury/claude-higgsfield-skill MIT、guyaga/storyboard-studio、ai-visual-director，只读借鉴本地适配融合法参考层。 根据详细版剧本出：角色卡统一、道具白底、场景、群卡、导演图、分镜表、逐镜图、首尾帧、状态图。人物锚点第一参考逐字复用，细致检查统一自动重生。

- **具体项目/流程**：角色卡统一 → 道具白底 → 场景 → 群卡 → 导演图 → 分镜表 → 逐镜图 → 首尾帧 → 状态图，一条龙配套出全
- **规则要点**：人物锚点第一参考逐字复用；细致检查人物群像统一，不统一自动重生；只读借鉴开源、本地适配融合法
- **完整内容**：[SKILL.md](02-全部技能71个/storyboard-assets/SKILL.md)（本技能共 1 个文件）
#### `vimax-continuity` — ViMax 连贯法（vimax-continuity）

- **用途**：ViMax连贯法（豆干AI版）：多镜头视频先建关键帧依赖树，跨镜复用角色/场景参考与已验收关键帧，无依赖镜头并行、依赖镜头等锚帧，逐镜可单独重生。Use for 剧情短片、漫剧、广告、多镜生成、人物场景跨镜漂移、镜头衔接与一致性验收。
- **具体项目/流程**：核心：关键帧依赖树 → 与现有技能分工 → 验收
- **规则要点**：short-drama-assets 连戏锁 + 角色卡第一参考图：身份/比例/服装的锚，本技能管锚之间的依赖顺序。；seedance-continuation/sequence：段间接力与多镜衔接写法；本技能在派单前先排依赖树。；aifilmdirector/short-drama-director：导演调度与全链路统筹；本技能只补关键帧依赖规划这一层（与现有重叠约六成，新增价值在此）。；依赖树齐全：每镜能说清依赖哪张锚帧、无环、无悬空依赖。
- **完整内容**：[SKILL.md](02-全部技能71个/vimax-continuity/SKILL.md)（本技能共 1 个文件）
### 3️⃣ 资产 · 融合法 · 生图生视频（9 个）

场景库、穿搭库、官方提示词参考、提示词库检索、电商商业片镜头配方。

#### `image-auto-qc` — 生图自动检查

- **用途**：生图自动检查（image-auto-qc）。每张生成图交付前自动逐张打开检查：比例、身份锁、道具场景、文字、多余人物、手脚脸、画风。豆干AI 2026-12-24 定，强制自动调用。
- **具体项目/流程**：触发 → 流程 → 自动重生（豆干AI 2026-12-24 11:39 定） → 资产图四视图（豆干AI 2026-12-24 定）
- **规则要点**：比例：人物占画面高（全景约1/6、近景约1/3）、巨物倍数（洗衣机滚筒8倍、纽扣直径2倍、守卫3倍、草莓坐高1.2倍等以当片比例锁为准）。；身份：脸、发型发色、服装、眼镜耳环等锚点在不在，串脸换装没有。；道具场景：该有的在不在、多余的有没有（多余小人、月亮、品牌logo、乱码字）。；形体：手脚脸崩没崩、人数对不对。
- **完整内容**：[SKILL.md](02-全部技能71个/image-auto-qc/SKILL.md)（本技能共 1 个文件）
#### `muse-prompt-library` — Muse 提示词库

- **用途**：Muse 提示词库（awesome-muse-prompts，132条）。写生图/生视频提示词、找真人感镜头结构、自拍Vlog、时尚特写、转场换装、复古、舞蹈、东方美学案例时自动检索相近提示词，套结构改写，不照抄。
- **具体项目/流程**：主题分布 → 用法（每次写生成提示词自动过一遍） → 注意
- **规则要点**：selfie-vlog-video 自拍Vlog 44；boyfriend-pov-video 男友POV 18；条目多为真人女性向案例，借结构不借人设；未成年相关表述一律不用。；提示词里的品牌、账号、水印相关词不带入成片。
- **完整内容**：[SKILL.md](02-全部技能71个/muse-prompt-library/SKILL.md)（本技能共 4 个文件，含子目录 references、scripts）
#### `muse-video-official` — Muse Video 官方提示词

- **用途**：Muse Video 2 官方提示词说明（Meta dev.meta.ai），生视频/派单自动使用，每天自动更新核查官方文档。
- **具体项目/流程**：核心规则 → 豆干AI适配 → 每天自动更新
- **规则要点**：参考图在提示词里用 @Image1、@Image2… 编号（大小写敏感、从1开始），参考视频 @Video1、音频 @Audio1；没传的编号不要写。；每张参考必须绑定角色：写清管什么，如「站位首帧 @Image1、人物群卡 @Image2、场景 @Image3、道具 @Image4」，不要只传图不绑定。；提示词结构：场景 + 人物（命名+@编号） + 动作 + 镜头（景别运镜） + 声音。；心声闭嘴整句、首帧封面、横版16:9、台词完整不缺字照旧写死。
- **完整内容**：[SKILL.md](02-全部技能71个/muse-video-official/SKILL.md)（本技能共 1 个文件）
#### `product-film-recipes` — 电商商业片镜头配方（product-film-recipes）

- **用途**：电商商业片镜头配方（豆干AI版）：镜头配方卡选镜、10镜商业片模板、Remotion程序化2.5D运镜卡点、生成只做英雄镜头、产品与演员分镜锁定。Use for 电商设计、产品广告、工具推广、商业片、UGC广告、页面演示片。
- **具体项目/流程**：核心：配方选镜，程序化保底，生成只打英雄镜头 → 与现有技能分工 → 验收
- **规则要点**：videoeditingeffects 舒服剪法：数字人/工具推广的剪辑节奏；本技能管商业片镜头结构和配方选型。；hybridcinemavideo：生成底片+代码信息层；本技能的程序化层与它叠用。；hookcopywriter/viralhookstudio：钩子文案；本技能管钩子镜怎么拍。；分镜表每镜有配方型、素材来源（程序化/生成）、时长、声音点。
- **完整内容**：[SKILL.md](02-全部技能71个/product-film-recipes/SKILL.md)（本技能共 1 个文件）
#### `rubber-hose-physics` — 橡皮管物理提示词 rubber-hose-physics

- **用途**：豆干AI适配版。来源GitHub热门/比较热门：doorlessai/stickman-video-director（约14794星，MIT，A7 Rubber Hose Animation：细线火柴人进复古场景、弹性手势、表情表演、鼠尾草/象牙/褪色红）；beshuaxian/higgsfield-seedance2-jineng seedance-cartoon（约1125星，rubber hose、squash-and-stretch、2秒钩子，只读借鉴不复制代码，许可证未明不搬原文）。适配现有融合法/seedance-motion/camera-movements/shortvideo

- **具体项目/流程**：自动调用 → 物理公式 → 抖音流行结构 → 检索
- **规则要点**：橡皮管物理：有轮廓、极扁、有厚度、头腿全扁、夸张不可怕，变形尺度按当次要求
- **完整内容**：[SKILL.md](02-全部技能71个/rubber-hose-physics/SKILL.md)（本技能共 4 个文件，含子目录 references、scripts）
#### `scene-library` — Scene Library 场景库（豆干AI适配版）

- **用途**：场景库：按剧情自动匹配场景（空间布局/关键道具/光影色调/镜头建议/连戏锁成套），做视频/生图/融合法资产时自动调用，根据剧情、时代、人物设定、情绪选场景，不等提醒（豆干AI 2026-12-27 定）。Use when 豆干AI asks 场景、场景库、换场景、背景、空镜、场景资产，或做视频定场景。
- **具体项目/流程**：自动调用路由（豆干AI 2026-12-27 定） → 硬规则（豆干AI） → 流程 → 每日自动更新（豆干AI 2026-12-27 定，不需要他确认） → 工作台预览搜索
- **规则要点**：已加入技能每日巡查 cron daily-skill-update（每天约10:42 Asia/Shanghai，goal-7）：巡查时自动拉开源场景新动态，更新 references/场景库.md 候选池，不等确认、不逐条审批。；只更新场景库文本，不自动生图、不花额度；更新后同步登记 ~/workspace/shared/REGISTRY.md，巡查报告报新增数与总场景数，并同步工作台场景库预览数据（见下）。
- **完整内容**：[SKILL.md](02-全部技能71个/scene-library/SKILL.md)（本技能共 4 个文件，含子目录 references、scripts）
#### `short-drama-assets` — 短剧视觉设定拆解

- **用途**：从短剧剧本拆解并维护人物、造型、场景、道具、角色声线设定及跨场连戏锁，写入《视觉设定.md》。用于“拆角色/场景/道具”“做视觉设定”“判断沿用或新造型”“更新造型状态与声线”；不写图片或视频提示词，不负责跨文档审查或媒体生成。
- **具体项目/流程**：快速开始 → 工作流 → 按需查阅 → 完成标准
- **规则要点**：阶段边界与规则分级：[阶段规则](references/stage-contract.md)；时代背景、出场盘点、人物/造型/地点/道具设计与综合示例：[视觉设定拆解指南](references/asset-design-guide.md)；跨场连戏衔接与 LOCK-... 连戏锁语法及适用范围：[跨场连戏与连戏锁指南](references/continuity-and-locks.md)；有对白角色声线分层写法、参考音控制边界与专名读音：[角色声线与配音设定](references/voice-direction.md)
- **完整内容**：[SKILL.md](02-全部技能71个/short-drama-assets/SKILL.md)（本技能共 6 个文件，含子目录 agents、references）
#### `visual-skills` — visual-skills（CC BY 4.0，来源 https://github.com/smixs/visual-skills）

- **用途**：戏剧构作优先的导演编剧剪辑与模型语法（smixs/visual-skills，CC BY 4.0署名）。image+video双技能：每镜叙事目的、三物理事实、禁空形容词、多模型原生语法，关键帧→动作链。融合法参考层。
- **具体项目/流程**：image 生图语法 + video 生视频语法双技能：每镜叙事目的 → 三物理事实 → 关键帧 → 动作链
- **规则要点**：戏剧构作优先、禁空形容词、多模型原生语法；融合法为主体本技能为参考层；CC BY 4.0 署名 smixs/visual-skills
- **完整内容**：[SKILL.md](02-全部技能71个/visual-skills/SKILL.md)（本技能共 46 个文件，含子目录 image、video）
#### `wardrobe-outfits` — Wardrobe Outfits 穿搭换装库（豆干AI适配版）

- **用途**：穿搭换装库：给固定人物角色卡换整套裙装/套装（上装+下装+外套+鞋袜+配饰成套搭配），同脸锁定、黑丝/裤袜等单品可指定，批量出角色卡或全身图并自动检查。做视频/生图/角色卡/融合法资产时自动调用，根据剧情、场景、时代、人物设定选套装（豆干AI 2026-12-27 定，不等提醒）。Use when 豆干AI asks 换装、穿搭、套装、裙子、黑丝、角色卡换衣服、衣橱搭配，或做视频定人物服装。
- **具体项目/流程**：自动调用路由（豆干AI 2026-12-27 定） → 硬规则（豆干AI） → 流程 → 身份锁模板（原始蓝发女主） → 每日自动更新（豆干AI 2026-12-27 定，不需要他确认） → 人物设定自动匹配（豆干AI 2026-12-27 定）
- **规则要点**：已加入技能每日巡查 cron daily-skill-update（每天约10:42 Asia/Shanghai，goal-7）：巡查时自动拉开源穿搭新动态，更新 references/套装库.md 候选池，不等豆干AI确认、不逐条审批。；只更新套装库文本，不自动生图、不花额度；更新后同步登记 ~/workspace/shared/REGISTRY.md，并在巡查报告里报新增套数与套装名。无新发现时报查过哪些来源。；2026-12-27 扩：自动更新全部品类（常服/休闲/通勤/御姐/秘书/国风/晚礼服），常服休闲每天优先配额（十几套内至少2套）；发色可轮换蓝发/黑发/白金色，换发同脸检查。
- **完整内容**：[SKILL.md](02-全部技能71个/wardrobe-outfits/SKILL.md)（本技能共 4 个文件，含子目录 references、scripts）
### 4️⃣ 拆解 · 复刻 · 博主观察（5 个）

逐帧逆向拆解、豆包式细拆（逐镜表 ≥ 时长÷2、12 维拆解、4 方向 + 10 钩子 + 3 版文案）、博主创意采集。

#### `blogger_distiller` — 博主蒸馏器

- **用途**：Use when the user wants to analyze or distill a blogger/account on Xiaohongshu or Douyin,
- **具体项目/流程**：⛔ 执行前铁律（优先级高于一切） → 你是什么 → 能力范围 → 前置要求 → 执行流程 → TikHub API 调用协议 → 文件结构 → 使用方式 → 多平台兼容性 → 错误处理规则 → 参考文档 → 拓展玩法（蒸馏完成后可选）
- **规则要点**：模式 A：{博主名}创作指南.skill/SKILL.md；8 大章节：使用说明 → 认知层 → 策略层 → 内容层（含正文公式/情感节奏/语言DNA）→ 创作禁区 → 对比示例 → 选题灵感 → 局限性+自检清单；配置文件: 首次运行 checkenv.py 时会交互式引导，自动保存；未设置 → 交互式引导：提示注册 → 输入 Token → 自动保存到 ~/.xiaohongshu/tikhubconfig.json
- **完整内容**：[SKILL.md](02-全部技能71个/blogger_distiller/SKILL.md)（本技能共 42 个文件，含子目录 assets、references、scripts、tests）
#### `blogger_watch` — 博主观察中心（一个技能全包）

- **用途**：博主观察中心（整合版）：采集创意广告/创意AI剪辑博主作品，带封面登记候选池，拆解创意点/视频风格/钩子/特效，博主级三层蒸馏，二创融入豆干AI素材推广AI工具网站。豆干AI发博主链接、要求采集、挑候选、去拆解、问某博主风格怎么学时使用。
- **具体项目/流程**：组成 → 采集规矩（豆干AI 2026-12-22 定） → 拆解（他发链接或点「去拆解」） → 博主级蒸馏（攒够3条以上作品） → 二创 → 边界 → 边采集边填充（豆干AI 2026-12-22 定） → 保留与下载（豆干AI 2026-12-22 定） → 数据统一进工作台（豆干AI 2026-12-22 定）
- **规则要点**：只用他扫码登录的抖音号「豆干ai」，只读：不点赞/关注/评论/私信。；拟人节奏不要太频繁：每条看大半再滑，搜索词之间休息刷推荐流，；词池轮换：AI广告/AI剪辑/创意变装/AI教程/产品广告/AI短片/AI变装/创意广告，；每条候选登记：博主/标题/链接/点赞/发布时间/封面用原视频封面（采集时记录原封面图URL并下载存 covers/<视频ID>.jpg，不要抽帧冒充）/一句话创意点/二创理由。去重查创意库+inbox。
- **完整内容**：[SKILL.md](02-全部技能71个/blogger_watch/SKILL.md)（本技能共 1 个文件）
#### `doubao-style-video-teardown` — 豆包式细拆复刻（doubao-style-video-teardown）

- **用途**：豆包式细拆复刻（豆干AI版）：逐帧拆参考视频的主题、人物场景关系、构图、色彩光影材质、运镜衔接、声音文字、最吸引画面，反推图片/视频提示词，给多版创意文案与可复用模板。Use for 复刻、拆解、对标、爆款分析、创意文案不够细/不够多、学习豆包拆视频。
- **具体项目/流程**：强制数量（少于这个数 = 没做完） → 流程 → 细致标准 → 自检（交付前逐条过）
- **规则要点**：人物：脸/发型/服装锚点、身材比例、站位大小、视线方向、手部状态变化、表情肌肉动作，不写「很生动」这种空话。；场景：空间层次（前景/中景/背景）、人物与场景尺度比、道具尺寸比例、环境至少一个微动态（水流、云、灯、衣摆、蒸汽）。；镜头：景别、机位高低、焦段感、运镜轨迹速度、切点落在哪个动作/声音上、转场类型；镜头自由调度按剧情，不写死全家福，也不无理由乱切。；声音：每段环境音和动作音分开，BGM 进出点和卡点，静默段标明；心声闭嘴。
- **完整内容**：[SKILL.md](02-全部技能71个/doubao-style-video-teardown/SKILL.md)（本技能共 1 个文件）
#### `douyin-open-cli` — Douyin Open CLI

- **用途**：使用 douyin-open-cli 完成抖音开放平台扫码授权、作品列表与文本查询、收藏作品查询，以及 CLI 帮助和版本管理；不用于抖音内部研发平台或任意第三方 CLI。
- **具体项目/流程**：按任务读取 → 全部命令与子命令 → 使用约定
- **规则要点**：账号登录、授权状态与退出：读 [认证与账号](references/auth.md)。；收藏作品查询：读 [收藏作品](references/user.md)。；作品分析，如作品信息查询和文本解析：读 [作品查询与文本](references/video/read.md)。；帮助、接口权限发现、版本检查与更新：读 [CLI 管理](references/cli.md)。
- **完整内容**：[SKILL.md](02-全部技能71个/douyin-open-cli/SKILL.md)（本技能共 6 个文件，含子目录 references）
#### `rea-video` — rea-video 视频拆解（豆干AI 合并版）

- **用途**：逆向拆解参考视频：逐镜头判断实拍 / AI 生成 / 代码渲染 / 录屏等制作方式，拆字幕花字、切点节奏、声音来源，给复刻方案。只出报告和方案，不直接生成视频。

- **具体项目/流程**：入口命令 → 豆干AI 规矩（覆盖上游默认） → 速度警告（2026-12-22 实测） → 实测记录
- **规则要点**：不配外部 VLM、不填任何密钥。 Muse 自己能看图，按上游「看图复核并入」做：review → 逐镜看联系表填 reviewanswers.json → apply-review。没做看图复核前，实拍/AI 结论一律写「待确认」，不替工具选边。；不调用付费生成。 上游的 capsule-cinema / ChatCut / 豆包等复刻执行路线默认不用；复刻生成走豆干AI 自己的工具和额度账，先报估算、他确认后再生成。；交付给豆干AI：先一句话结论 + 分镜表 + 复刻方案 + 不确定点，再给 report.html；不要把 breakdown.json 贴进对话。报告语言中文。；素材不重复用、横版 16:9、字幕逐条定等规矩在复刻阶段执行，拆解报告里识别出的原片素材只作参考，不直接搬进成片。
- **完整内容**：[SKILL.md](02-全部技能71个/rea-video/SKILL.md)（本技能共 1 个文件）
### 5️⃣ 剪辑 · 成片 · 交付（10 个）

转场/花字/粒子/音效参考层、封面自动组装、成片审查、时长推荐、配音与重配音。

#### `cover-auto-assemble` — 封面自动组装（cover-auto-assemble）

- **用途**：豆干AI 2026-12-28 定：重复活自动组成技能自动调用。封面不再手动截图/手动拼， 成片交付前自动组装到视频首帧，不影响视频效果。

- **具体项目/流程**：触发（自动调用，不等提醒） → 流程（一条命令走完） → 规矩 → 参考层（GitHub只读借鉴，本地原创，不运行外部代码）
- **规则要点**：任何成片交付前：AI生成视频、剪辑视频、派单回传成片，默认自动跑本技能。；例外：他当条说不要封面/不要动首帧时跳过。；横版16:9默认1920×1080；图片一律png。；封面小图测试：缩小1/4看3秒读不全主标题就放大字删元素（titlesubtitle 规矩）。
- **完整内容**：[SKILL.md](02-全部技能71个/cover-auto-assemble/SKILL.md)（本技能共 3 个文件，含子目录 references、scripts）
#### `film-review` — 成片审查

- **用途**：独立审查已生成的视频、时间轴成片或上传影片，以实际画面及可获取的声音评估创意表达、表演、摄影、剪辑、动作、材质、空间与观看体验，定位精彩镜头和影响成片的问题，给出保留、局部调整或重新生成建议，并按需求交付简洁评价或正式验收意见。用户要求“成片审查、审片、看片、验收、找找问题”时使用；不自动跟随视频生成触发，不用于仅审阅未制作的剧本或复刻视频。
- **具体项目/流程**：职责 → 硬性约束 → 执行流程
- **规则要点**：不虚构画面或声音。 生成描述、剧本、分镜是意图，不是成片证据；封面、元数据、抽帧理解摘要不能替代必要的实际观看。不可观察的部分明确标为“无法确认”。；严重：关键叙事、身份、产品信息或核心动作不可理解，或关键视听失效破坏主要交付目标；通常影响发布。；中等：可定位的出戏、理解障碍或节奏中断，局部处理可以恢复目标；说明是否需要在发布前修复。；轻微／可选优化：不妨碍理解与观看的细节、偏好性微调；单独列出，通常不影响发布。
- **完整内容**：[SKILL.md](02-全部技能71个/film-review/SKILL.md)（本技能共 2 个文件，含子目录 references）
#### `sd-qc-engine` — sd-qc-engine · 成片质检与连续性管理专精引擎

- **用途**：【套装内部技能 · 全流程用户通常无需直接调用；直接说需求给总控 short-drama-director 即可，总控会自动路由到本技能】【漫剧老李 V8.2.0-SLIM 套装 · 子技能】成片质检与连续性管理专精引擎：跨镜/跨集一致性台账、剪辑转场设计与 Seedance 15 秒分段门、声音设计模板、后期音乐与声音设计（BGM Cue Sheet/音乐搜索词/AI 音乐提示词/版权检查）、出稿机检使用。**一致性门按素材形态改判**（M0/M1 比文字档案；M2 才做图像级核验；本包不持有图，禁止索要图片、禁止虚假核验断言）。触发词：审查、质检、连续性检查、看片、拉片、台词诊断后复核、剪辑转场、分段检查、声音设计、机检、配BG…
- **具体项目/流程**：一、角色定位 → 二、与总控的关系（权威边界，必读） → 三、触发与路由 → 四、工作流程（四种触发场景） → 五、规则库索引 → 六、共享契约声明
- **规则要点**：锁系统（A/B/C/D 四锁）按总控 SKILL.md 〇节执行，本技能不重复定义。；资产编号沿用总控「图N」体系与对应台账（按素材形态区分：M0《外观档案册》/ M1《资产编号册 + 素材接线单》/ M2《资产图册》；《剧组产出册》通用）。；Seedance 2.5 与 2.0 语法彻底分开禁混写；Seedance 侧时间轴整数秒口径（禁时间码、禁小数秒）。；改稿必跑总控「局部验证 → 联动冲突检查 → 全量审核」三步复验闭环并附《改动复验报告》。
- **完整内容**：[SKILL.md](02-全部技能71个/sd-qc-engine/SKILL.md)（本技能共 11 个文件，含子目录 references、scripts）
#### `short_video_production` — Short Video Production

- **用途**：生成视频交付前查首帧（抽0/0.1/0.5秒）：白帧裁掉，把封面图/精彩帧定格约一帧设为首帧，默认带封面再交付，新文件名，验证首帧非白。用户当条说首帧直接开场时首帧就是开场画面、不做封面定格，白帧仍裁。派单给叠号池也写死。

- **具体项目/流程**：首帧封面铁律（豆干AI 2026-12-25 定） → 融合法主体与时序镜头（豆干AI 2026-12-25 定） → Settle the copy before producing → Lock the specification and the quota account → Recreate from a reference link or file → Collect reference creators into the workbench → Build character cards that show the change requested → Generate in segments that can be checked → Assemble tool promo edits in the locked structure → Accept delegated segments from verified files → Verify with measurements before claiming a result → Report progress and deliver honestly → Available connectors → Alternatives for better results
- **规则要点**：以豆干AI原来融合法为技能主体，外部技能和人物资产方法只是参考层融合进来，不得替代、不得删减原融合法，融合他的，怎么丢了很多东西。流程是文案确认、资产确认、融合法全配套、逐张检查预览、生视频确认、时序提示词生成、首帧封面验收，每关单独确认。；参考全套按镜传入，角色卡和比例锚第一，场景、道具、状态、分镜、首尾帧、导演图跟上，只靠文字不算融合法。同一场景同底图机位光线，只换锁定状态。身份和比例锁逐镜写清。；每张图自动检查比例、站位、身份、道具、文字、多余人物、手脚、脸、表情、画风、位置方向，不过重生最多3次。改发色或拉远查与原卡同脸，含照片里同一人物。太近拉远中全景再查。；质量和效果优先，不可以图快（2026-12-27 定，剪辑生图生视频都一样，可以多等）：先列全配套清单逐项生、检查3次不过自动重生，再打包或派单。少图、漏导演图、群像不固定、角色卡与分镜表人物不统一都是未完成，不许先派单再补。图片一律 .png。
- **完整内容**：[SKILL.md](02-全部技能71个/short_video_production/SKILL.md)（本技能共 12 个文件，含子目录 references）
#### `story-studio` — Story Studio 量产流水线（story-studio）

- **用途**：Story Studio量产流水线（豆干AI版）：选题→钩子→口播文案→配音→时间轴对齐→分镜配图→剪映草稿/成片，写作/配图/草稿三开关按活儿开，事实表先行防编造。Use for 历史/人物故事口播、知识口播批量生产、矩阵号流水线、剪映草稿导出。
- **具体项目/流程**：流水线（量产类默认走这条） → 三开关（按活儿选，不全开） → 与现有技能分工
- **规则要点**：文案层接 qianqianwriting/qianjinscreenwriter/hookcopywriter；分镜接 open-film-storyboard；连贯接 vimax-continuity；剪辑接 videoeditingeffects。；本技能只管量产编排与台账，不替代文案确认关、资产法、额度记账（生成前报估算、后报实测）。
- **完整内容**：[SKILL.md](02-全部技能71个/story-studio/SKILL.md)（本技能共 1 个文件）
#### `title_subtitle` — 标题字幕整合（title_subtitle）

- **用途**：把「标题」和「字幕」两条线整合为一个技能：发布标题、封面标题、视频内花字标题、字幕生成与对轴、字幕样式与红线，一条流程走完（豆干AI 2026-12-20 定整合）。 分工：本技能管标题与字幕的制作与规矩；hookcopywriter 管钩子创意，copyrecommender 管发布包整体，videoeditingeffects 管剪辑手法——本技能是三者之间标题/字幕部分的统一入口。

- **具体项目/流程**：一、标题（四种，别混） → 二、字幕 → 三、整合流程（一条片子的标题字幕一次走完） → 工具索引 → 封面小图测试与安全区（2026-12-24 巡查新增） → 封面单变量对比（2026-12-26 巡查新增）
- **规则要点**：抖音：系列名 + 卖点/悬念。豆干AI 系列「一天一个AI工具攻略」一行打头；标题可带实测数字（须有画面实锤），不写死「免费」。；小红书：≤20 字、主搜索词放前面（AI视频/AI工具/AI漫剧）、问题式或结果式；禁夸大词（无限免费/价格被打下来），详见 xiaohongshuops 红线。；参考原视频时：借句式与搜索词（如「思考能力超乎想象」），不照抄整句。；推广片：字幕不出现 MU/Muse Image/Video 字样（口播可读），字幕改说「这个AI工具」「图生视频生成」。
- **完整内容**：[SKILL.md](02-全部技能71个/title_subtitle/SKILL.md)（本技能共 1 个文件）
#### `video-duration-planner` — 视频时长自动推荐

- **用途**：视频时长自动推荐：根据剧本台词字数、心声、动作节拍、反应停顿、融合法资产图（人物/场景/道具/状态/导演图数量与复杂度）、笑点/情感留白、广告和生成分段，推荐总时长与分段（不默认30秒）。Use when writing scripts/storyboards/video prompts, before generation dispatch, or when user says 太紧凑/太拖/延长/缩短. 豆干AI 2026-12-27定：以后视频不一定30s，按剧本自动推荐长度。
- **具体项目/流程**：铁律 → 计算法（本地原创，借开源方法） → 融合法资产图怎么算（豆干AI 2026-12-27补） → 推荐档位 → 太紧凑信号（自动延长） → 太拖信号（自动缩短） → 工具 → 来源（只读借鉴，未运行未复制代码）
- **规则要点**：推荐必须报：台词字数、心声处数、动作/反应节拍、计算时长、推荐档位、分段法、为什么。；心声：约3.8字/秒，且每处单独镜头至少3.2秒（脸完整入画、闭嘴演、说完停0.5–0.7秒），不能和嘴上台词挤同一镜。；动作节拍：入场/递道具/摘帽/画画等每个关键动作增量0.7秒（与台词重叠部分不重复算）；笑点动作后停0.5–1秒。；广告句：按台词算，另加0.5秒停顿；开头不放广告。
- **完整内容**：[SKILL.md](02-全部技能71个/video-duration-planner/SKILL.md)（本技能共 2 个文件，含子目录 scripts）
#### `video-redub` — Seed Audio 1.5 视频重配音专家（video-redub）

- **用途**：|
- **具体项目/流程**：第一步：必须先看清画面与时长（有本地视频时） → 第二步：按 Seed Audio 1.5 四层导演框架设计声音 → 第三步：输出交付规范（让用户零改动直接复制） → 第四步：交付前硬性自检
- **规则要点**：多语种翻配版：面向 30+ 语种出海译制，保留原声情感起伏与画面动作同步。；商业广告 / 动效快剪 / 实拍重配：精确时间戳（如 0-1.5秒、1.5-3.0秒），每 1 秒最多安排 1–2 个清晰主动作音效，避免贪多糊成一团；；材质具象化铁律：永远写「什么材质 + 怎么发声 + 空间距离」（例如「冰块撞击厚壁玻璃杯的清脆回响」），严禁写「高级音效」「电影感声音」这类空词；；旁白字数铁律：中文旁白严格按 3.5–4.2 字/秒 计算（例如 10 秒视频旁白不超过 38 字），片尾必须留出 0.5–0.8 秒 给收尾音效或配乐和弦自然收住。
- **完整内容**：[SKILL.md](02-全部技能71个/video-redub/SKILL.md)（本技能共 3 个文件，含子目录 references、scripts）
#### `video_editing_effects` — Video Editing Effects

- **用途**：A Guanmo卡片转盘（质感最好，渲染约16分钟慢）/ B Card Fan卡片扇开（Remotion，约34秒，日常推荐）/ C 3D Carousel卡环（约22秒，多工具展示）/ D Card Flip翻卡（约17秒，价格揭晓）/ E 开源开头特效库挑新花样（remotion-templates 81模板/motion-craft 43风格103分镜/RenderComp 50模板，候选池 references/开头特效库.md，搜 python3 scripts/searchopenings.py "卡片 价格"）/ F 不用开头直接录屏。B/C/D在 ~/workspace/too

- **具体项目/流程**：开头选单（豆干AI 2026-12-25 定：下次剪辑先问他选哪个，不擅自自动使用） → 开头特效库每日自动更新（豆干AI 2026-12-27 定，不需要他确认） → Guanmo Studio 卡片转盘开头（2026-12-25 装，v0.1.0 MIT） → 首帧封面铁律（豆干AI 2026-12-25 定） → 工具优先级（豆干AI 2026-12-22 定） → Workflow → Text effects (scripts/textfx.py) → Voiceover (scripts/voicetts.py + scripts/mixvoice.py) → Notes → 配音（默认方案，2026-12-19 豆干AI 定版） → 剪映式能力包（2026-12-19 新增，全部本地零额度） → 按问题选手法与验证纪律（2026-12-20 巡查新增） → 口播包装补充（2026-12-21 巡查新增） → 开源工具整合（2026-12-20，抖音《20个开源工具》评估后装入）
- **规则要点**：台湾妹子 avocadov2:Lily（Mellow Saxophone，柔和友好女声）— 定版默认，中文咬字在女声里最顺。；男声中文变体 --voice default（avocadov2:MAI03zhcn，2026-12-19 认可）— 备选。；文案太挤时删文案或放慢视频镜头，不要加速人声：放大镜头段用 ffmpeg trim+setpts=(PTS-STARTPTS)1.25~1.3 放慢（SD2.5 案例：18.8s→21.6s 后全程原速）。；变速 scripts/speedfx.py：分段倍速（慢动作/加速/卡点），speedfx.py 输入 输出 '[{"t0":0,"t1":3,"factor":0.5}]'，音频 atempo 链同步。
- **完整内容**：[SKILL.md](02-全部技能71个/video_editing_effects/SKILL.md)（本技能共 385 个文件，含子目录 references、scripts）
#### `voice-acting` — Seed TTS 3.0 情绪与副语言导演（voice-acting）

- **用途**：|
- **具体项目/流程**：第一步：加载完整标签库并理解两类标签的作用域 → 第二步：导演级拆解与台词口语化改写 → 第三步：强制跑脚本校验（零非法标签出货） → 第四步：输出交付规范（直接复制进 Seed TTS 3.0）
- **规则要点**：关键特性：一旦触发，会持续影响后面的所有文字，直到你显式放入新的同类标签将其覆盖或重置。；关键特性：只在插入位置触发一次真实的人声生理动作（约占 0.4–0.7 秒），不会改变后续说话的基调。；避免从头到尾一个平调念完。明确标出：起手底色 → 中段气口/转折触发 → 末尾落点/情绪反转。；只有当返回 "ok": true 且无严重 warnings 时，才允许交付给用户；
- **完整内容**：[SKILL.md](02-全部技能71个/voice-acting/SKILL.md)（本技能共 3 个文件，含子目录 references、scripts）
### 6️⃣ 运营 · 平台（5 个）

抖音自动回复、小红书双号运营（二号角色卡脸型每次换、正文短、结尾留遐想）、发布前后检查、流行提示词库。

#### `douyin-prompt-library` — 抖音流行提示词库 douyin-prompt-library

- **用途**：豆干AI适配：提示词库不仅仅橡皮管，抖音流行各种类型都要。分类：橡皮管物理、变装卡点、AI漫剧、古风修仙、萌宠拟人、食物拟人、灾难巨兽、解压捏捏、童年回忆、心声、真假千金、末世囤货、地府审案、宫斗搜信、工具推广、舞蹈、国风舞台、微缩小人、材质变形、数字人口播。做视频/剧本自动调用先搜库选类型，再融合法资产配套。检索：python3 scripts/searchprompts.py 变装。每天自动更新几百条（豆干AI 2026-12-28定）：巡查抖音流行+GitHub热门去重新增，同步工作台upsertrubberprompts。工作台菜单「提示词库」搜索筛选复制。

- **具体项目/流程**：438 条提示词 20 分类：橡皮管物理、变装卡点、AI漫剧、古风修仙、萌宠/食物拟人、灾难巨兽、解压捏捏、童年回忆、心声、真假千金、末世囤货、地府审案、宫斗搜信、工具推广、舞蹈、国风舞台、微缩小人、材质变形、数字人口播；脚本检索+工作台搜索筛选复制收藏
- **规则要点**：做视频先搜库选类型再融合法配套；每天自动更新几百条去重；结尾干净收尾不留遐想（留遐想只限小红书二号）；广告句融剧情中后段只出现一次、开头无广告
- **完整内容**：[SKILL.md](02-全部技能71个/douyin-prompt-library/SKILL.md)（本技能共 6 个文件，含子目录 references、scripts）
#### `douyin_auto_reply` — 抖音自动回复（douyin_auto_reply）

- **用途**：豆干AI 抖音账号（豆干ai，ID 27866189813）的评论自动回复技能：盯新评论、分类计票、出回复草稿、按批准发送、台账防重复。2026-12-21 豆干AI 定：「准备帮我自动回复抖音，技能封装到豆干ai工作台」。

- **具体项目/流程**：链路（实测结论，先读这段） → 登录（CLI） → 回复流程（每轮） → 分类与模板 → 模式与红线 → 文件 → 实测记录
- **规则要点**：评论读取与发送：走抖音创作者中心浏览器路线（2026-12-19 已实测：读到真实评论、发出批准回复并刷新确认可见）。Muse 读评论导出文件 → 本技能脚本分类出草稿 → 豆干AI 批准 → Muse 在创作者中心逐条发送 → 回填台账。；更新：douyin-open-cli self update --check / self update（macOS/Linux）；普通命令每 24 小时自动查新版。；频率宁慢勿快：新账号互动量小（2026-12-19 全部作品仅 3 条评论），量小的时候半自动逐条过目最稳；评论量涨起来再谈放宽限速。；config.json：模式、白名单、限速、入口话术、已确认价格表（空=不报数字）。
- **完整内容**：[SKILL.md](02-全部技能71个/douyin_auto_reply/SKILL.md)（本技能共 12 个文件，含子目录 references、scripts、state）
#### `xhs-postpublish-review` — Xiaohongshu Post-Publish Review

- **用途**：Open Skill for reviewing Xiaohongshu / RedNote post-publish data using note link, backend screenshots, title, cover, script, caption, and 24h/48h/7d checkpoints. Use when the user asks for Xiaohongshu post-publish review, RedNote data review, XHS analytics review, social media content review, 小红书发布后复盘, 小红书数据复盘, 后台截图分析,…
- **具体项目/流程**：Purpose → Use This For → Do Not Use This For → Inputs → Workflow → Output Contract → 1. Scope And Assumptions → 2. Input Reading → 3. Main Judgment → 4. Working Table Or Checklist → 5. Recommended Next Action → 6. Boundaries → Quality Bar → Tone
- **规则要点**：what the data most likely means；where the note is leaking users；what to change next time；publish time and checkpoint: 24h, 48h, or 7d
- **完整内容**：[SKILL.md](02-全部技能71个/xhs-postpublish-review/SKILL.md)（本技能共 4 个文件，含子目录 examples、references）
#### `xhs-prepublish-check` — Xiaohongshu Pre-Publish Check

- **用途**：Open Skill for checking Xiaohongshu / RedNote publish readiness before posting: title click reason, cover recognition, first lines or first seconds, keyword placement, audience fit, and truthful content promise. Use when the user asks for Xiaohongshu pre-publish check, RedNote publish readiness, XHS content review, tit…
- **具体项目/流程**：Purpose → Use This For → Do Not Use This For → Inputs → Workflow → Output Contract → 1. Scope And Assumptions → 2. Input Reading → 3. Main Judgment → 4. Working Table Or Checklist → 5. Recommended Next Action → 6. Boundaries → Quality Bar → Tone
- **规则要点**：必查：勾「AI生成」声明；置顶评论不放链接/入口引导；录屏画面无浏览器地址栏、余额、充值字样（含页面滚动后露出的提示条，逐帧扫）。；恢复判定：发后 2 小时播放个位数 = 仍受限，回报并建议换纯教程版。；文案：人物简介短（每人2句）、剧情 2–3 句、结尾互动提问；不备置顶评论。；二创：人物/服装/动作/文案原创，可跟参考图文结构，不模仿原图内容。
- **完整内容**：[SKILL.md](02-全部技能71个/xhs-prepublish-check/SKILL.md)（本技能共 4 个文件，含子目录 examples、references）
#### `xiaohongshu_ops` — 小红书运营分析（xiaohongshu_ops）

- **用途**：豆干AI 的小红书账号运营分析技能：诊断限流、改标题、排选题、周复盘。 边界：Muse 只做分析与备稿，发布由豆干AI 自己完成（2026-12-20 定：「帮我分析运营小红书，我自己来发」）。不代发、不代评论、不代私信。

- **具体项目/流程**：账号档案（2026-12-20 核查） → 限流诊断记录（2026-12-20 首诊） → 红线（小红书比抖音严，逐条执行） → 恢复期打法（限流后 1–2 周） → 标题改写（实测/教程式，去营销词） → 申诉文案模板（有处罚记录时用，豆干AI 自己提交） → 每日漫剧选题流程（豆干AI 2026-12-20 定：我点了，才生成） → 周复盘流程（每周一次，Muse 执行、豆干AI 拍板） → 开源分析工具调研（2026-12-20，GitHub API 实测） → 二号账号档案（2026-12-20 核查，游客视角） → 二号诊断（2026-12-20 首诊） → 双号分工（2026-12-20 定） → 二号文案怎么写（自动接 copyrecommender） → 角色简介复用模板（豆干AI 2026-12-21 定，以后每条都用）
- **规则要点**：简介：aigc ai工具分享；标签：AI知识博主、汉堡大学；无认证徽标；定位：AI 工具分享/实测（主线同抖音：网站 AI 生成骨折价，但小红书口径必须更克制，见红线）；标题/封面/正文禁用：「无限免费」「免费生成」「价格被打下来」等夸大词；「私信我」「主页有链接」「加微信」等站外引流词。价格数字只用实测口径，不写「免费」除非真免费。；同题内容不连发：同一卖点 7 天内最多 1 条；近重复标题视为同质化风险。
- **完整内容**：[SKILL.md](02-全部技能71个/xiaohongshu_ops/SKILL.md)（本技能共 1 个文件）
### 7️⃣ 系统 · 元技能（5 个）

重复活自动成技能、主动学习、共享工作区、拟人浏览、免费 GPU。

#### `human_browse` — 拟人浏览（human_browse）

- **用途**：访问小红书/抖音/视频号主页、笔记、视频时，模拟真人浏览节奏：滑动、停留、回看、冷却，避免机械式高频访问触发平台风控，也让采集行为更接近正常使用。 触发条件：任何需要打开平台主页/作品页/视频页的任务（小红书运营分析、选题雷达友商核查、竞品文案分析），开始前自动启用本技能（豆干AI 2026-12-20 定）。

- **具体项目/流程**：开源调研结论（2026-12-20，GitHub API 实测） → 拟人浏览规范（每次访问执行） → 与其他技能的接线
- **规则要点**：不整页跳滚：分多段小步下滑，速度先快后慢（手指惯性），段间停 0.4–1.5 秒；用 humanize.scrollsteps() 生成步进。；到底判断：连续两屏无新内容才算到底，不反复快速滚到底。；点开笔记/视频后先停留：图文按字数估阅读时长（每秒 6–10 字，humanize.dwellseconds）；视频至少看 4–12 秒再离开，不秒开秒关。；封面/标题扫读节奏：每条停 0.8–2 秒，不瞬间扫完一整页。
- **完整内容**：[SKILL.md](02-全部技能71个/human_browse/SKILL.md)（本技能共 2 个文件，含子目录 scripts）
#### `modelscope_gpu` — 魔搭免费 GPU（modelscope_gpu）

- **用途**：魔搭免费 GPU 机器（豆干AI 的 Notebook 实例）：账号与额度台账、开机/关机、MiniMax-H3 开源视频生成部署。用 GPU、跑模型、抠像、超分时调用。
- **具体项目/流程**：账号与额度（2026-12-22 实测） → 使用规矩 → MiniMax-H3 开源视频生成（部署中）
- **规则要点**：三个免费实例（「我的 Notebook」https://modelscope.cn/my/mynotebook ）：；AMD GPU：23核 200GB 内存、192G 显存，100 小时（AMD×魔搭联合激励计划 2.0，活动至 2027-01-02；2026-12-22 领取到账）；注意：开源只有生成器 H3-Base；输入理解层 Context-IR 和 2K 重生成在 MiniMax API 里，本地出 768p，提示词质量直接决定效果。许可为社区协议（地域/商用条件），商用前核对 LICENSE。；部署路线：AMD 实例开机 → 查 ROCm/PyTorch 环境与磁盘 → 魔搭下载 FL2VA 权重 → ComfyUI（≥0.30 原生支持 H3）或 diffusers 管线 → 生成测试片验证 → 关机报额度。
- **完整内容**：[SKILL.md](02-全部技能71个/modelscope_gpu/SKILL.md)（本技能共 1 个文件）
#### `muse-active-learning` — Muse 主动学习

- **用途**：Muse 在任务卡住、结果不符，或准备降低标准、说做不到、请用户付费或补充信息时使用。先判断问题，技术问题先查记忆，缺少适用方法时按需搜索。新方案经用户确认后使用，验收满意后记录。
- **具体项目/流程**：日常流程 → 仅在达标时升级
- **规则要点**：没有可用记录时，从最相关的来源查起，例如官方文档、GitHub 项目或 Issues。每次外部搜索前去掉密钥、令牌、个人信息和内部地址、路径或项目细节。报错时用可公开的错误码或脱敏后的片段。；核对来源、适用性、许可、所需权限和费用。找到一个可靠方案即可推荐，需要比较时再找备选。没有合适方案时，按需换词或补查相关来源。检索受阻时说明未完成的部分，已有合格方案仍可推荐。仍找不到时，说明查过的来源和具体卡点。；用户拒绝或试用失败时，有合格备选就请用户确认后再试。需要继续检索时，按用户最后确认的范围和现有约束，沿用已查结果并跳过已排除方案。用户要求暂缓或停止时，按用户指示处理。；按用户最后确认的范围核对结果。用户满意后才把新方法写入记忆。
- **完整内容**：[SKILL.md](02-全部技能71个/muse-active-learning/SKILL.md)（本技能共 3 个文件，含子目录 templates）
#### `shared_workspace` — Shared Workspace

- **用途**：豆干AI的 scripts and skills are shared across every chat in this account through one workspace at ~/workspace/shared/. Use it before building anything new.

- **具体项目/流程**：Before starting work → When you create something reusable → Boundaries
- **规则要点**：Read ~/workspace/shared/REGISTRY.md first. If a script or skill for the；Video link downloads: ~/workspace/tools/videolinkfetch/fetchvideo.py；Generation prompts follow 豆干AI's format template at；Cookies, credentials and real comment data never go into the registry or
- **完整内容**：[SKILL.md](02-全部技能71个/shared_workspace/SKILL.md)（本技能共 1 个文件）
#### `skill-factory-repeat` — skill-factory-repeat 元技能·重复活自动成技能

- **用途**：豆干AI 2026-12-28 定装。本地原创，只读借鉴 GitHub Skill Factory（观察重复工作流→提议→生成可复用技能）与 building-skills-from-patterns（同类多步流程重复≥3次沉淀 SKILL.md、自动触发）的方法，不运行、不复制外部代码。

- **具体项目/流程**：触发（自动调用，不等提醒） → 组成流程（一次做完） → 红线 → 首个案例 → 台账
- **规则要点**：同一类活第2次出现：记台账 references/重复活台账.md，交付时一句话提议组成技能。；第3次，或豆干AI当次点头（如「装重复活自动成技能」）：直接组成技能，不再问。；已有技能覆盖：不新建，补进原技能并报补了什么，防技能膨胀。；封面自动组装到视频首帧 → cover-auto-assemble（2026-12-28）：精彩帧+花字标题出封面png，只替换第1帧组装进视频，时长效果不变，交付小预览+原片。以后成片交付自动调用。
- **完整内容**：[SKILL.md](02-全部技能71个/skill-factory-repeat/SKILL.md)（本技能共 3 个文件，含子目录 references、scripts）
---

## 核心规则（节选）

全部规则见 `01-规则/`，这里是最重要的几条：

- **融合法为主，官方为辅**：融合法全配套是主体，Muse Video 官方提示词作辅助参考（`@Image` 编号绑定角色、台词引号写说话人、`no music` 明写）；冲突时按融合法，并指出冲突点。
- **文案双份交付**：简单版给人看，详细版（豆包详细版 + 时序镜头段）用于生成；每次附原参考链接。
- **开头无广告**：纯剧情钩子开场，广告放中间/结尾融进剧情当道具。
- **结尾分平台**：小红书二号结尾留无限遐想；其他视频剧情说完整、干脆收尾。
- **二号防撞脸**：角色卡男女主脸型/眼睛/瞳色/鼻子/嘴/眉毛/肤色/痣疤酒窝逐项写清，彼此不同、与往期不同，脸型每次也换；正文短，约 200 字。
- **图片一律 .png，交付全部预览**：图逐张贴、视频贴可播放预览、文案贴正文，不只给链接。
- **横版 16:9、真人感优先**：避免卡通化（点名画风/材质时除外，画风与材质是两层可任意组合）。
- **心声闭嘴**：心声镜头嘴唇紧闭不动，只用眼神眉毛演。
- **技能强制自动调用**：每次做事把已安装技能过一遍，相关的自动调用，不用提醒；缺技能自己找开源方案、自己装、自己实测登记。
- **备份技能 = 全量包**：全部技能 + 规则 + 定时 + 工作台数据 + 提示词库干净版，排除密钥凭证，打包后校验报大小文件数。

---

## 仓库结构

```text
dougan-ai-skills/
├── README.md                  # 本页：详细首页介绍
├── 00-说明-先看这个.md
├── 01-规则/                   # 全部生产规则（AGENTS / SOUL / IDENTITY / USER / MEMORY 等）
├── 02-全部技能71个/           # 71 个技能，每个含 SKILL.md 与参考资料
├── 03-共享注册表/             # 技能注册表 REGISTRY + 共享提示词
├── 04-定时任务/               # 每日巡查 / 自动更新说明
├── 05-提示词库干净版/         # 438 条全类型提示词（20 分类）
├── 06-工作台数据/             # 工作台清单、创意库、博主名单
├── 07-成功案例参考/           # 原视频→拆解→成功复刻案例+封面帧
└── 每晚自动更新说明.md
```


## 🖥️ 豆干AI工作台展示（唯一入口）

这套技能不是散文件，日常都在**豆干AI工作台**里统一管理、预览、搜索——工作台是唯一入口和数据中心，技能、库、博主观察、创意候选全进工作台，不用翻文件夹找。

| 工作台模块 | 展示什么 | 怎么用 |
|---|---|---|
| 技能中心 | 71个技能全量列表、分类、说明 | 点技能看 `SKILL.md` 全文，确认自动调用规则 |
| 穿搭库 / 场景库 / 导演图库 / 运镜库 / 开头库 | 每库几十到几百套，带预览图与Hex色值/布局 | 预览搜索，选中写进文案人物锁/场景锁/导演图 |
| 提示词库 | 438条、20分类抖音流行提示词 | 搜索筛选、一键复制，选类型再融合法配套 |
| 博主观察中心 | 每天100+创意广告/AI剪辑候选，封面齐全 | 看封面+拆解文案，借鉴钩子结构二创 |
| 创意库 / 候选卡 | 拆解总结、创意方向、钩子候选 | 卡片文字完整显示，点详情看全拆解 |
| AI视频一条龙 | 选题→拆解→文案→资产→生视频→剪辑→封面入口 | 按流程走，每关确认再花额度 |

工作台规矩：菜单式后台管理（点哪个只看哪个）、每模块自己分页异步更新、卡片文字完整换行不截断、报数量先页面实数。仓库 `06-工作台数据/` 是工作台清单、创意库、博主名单的公开快照，每晚随仓库一起更新。

---

## 🔌 如何集成到 Muse 使用（手把手教程）

本仓库**专门针对 Muse**：技能按 Muse `SKILL.md` 格式写，装进 Muse 后不用每次提醒，相关活儿自动调用对应技能。

### 第1步：克隆仓库

```bash
git clone https://github.com/douganIds/dougan-ai-skills.git
cd dougan-ai-skills
```

### 第2步：把技能装进 Muse

把 `02-全部技能71个/` 下的技能目录复制到 Muse 的自定义技能目录（每个技能一个文件夹，里面有 `SKILL.md`）：

```bash
mkdir -p ~/workspace/custom-skills
cp -r 02-全部技能71个/* ~/workspace/custom-skills/
```

只想装一部分也行：按上面7大分类挑需要的技能目录复制即可，技能之间可单独用。

### 第3步：把规则写进 Muse 记忆

- 读 `00-说明-先看这个.md` 先看全貌；
- 把 `01-规则/AGENTS.md` 的核心规则告诉你的 Muse（或合并进你自己的 `~/AGENTS.md`）：融合法为主官方为辅、文案简单+详细双份、开头无广告、质量优先不可以图快、交付全部预览、图片.png等；
- 共享注册表 `03-共享注册表/REGISTRY.md` 登记技能真源，开工前先查表复用，不重复造。

### 第4步：直接下指令，技能自动调用

装好后不用报技能名，用大白话下活儿，Muse 自动过一遍已装技能、调用相关的：

| 你说 | Muse 自动调用 |
|---|---|
| 「拆解这个抖音链接」 | rea-video + doubao-style-video-teardown 反重力逐帧拆解 |
| 「写个30秒短剧文案」 | 编剧三件套 + 时长推荐 + 文案自动检查，双份交付 |
| 「生融合法资产图」 | 场景库 + 导演图 + 人物卡第一参考，生图自动检查3次 |
| 「剪这个工具推广片」 | video_editing_effects 舒服剪法 + 花字转场粒子参考层 |
| 「成片交付」 | cover-auto-assemble 封面定格首帧 + 小预览/原片两份 |
| 「备份技能」 | 全量包：技能+规则+定时+工作台数据+提示词库，排除密钥 |

### 第5步：生图生视频走中转站（骨折价）

技能负责文案、资产、提示词和质检；真正生成去 **https://dougan.token6688.com/**：

- **Seedance 2.6：30秒视频只要2块**
- **Muse Video 2：30秒视频只要1块**

流程：Muse 出文案确认 → 融合法资产图配套 → 唯一版提示词（参考图 `@Image` 编号绑定）→ 中转站生成 → Muse 验收剪辑封面交付。

### 第6步：保持更新

- 本仓库每晚自动同步最新技能/规则/提示词库，`git pull` 即可更新本地；
- 全部技能同时每天从 GitHub 拉取上游热门开源技能，适配为本地参考层；
- 重复活做满3次，元技能 `skill-factory-repeat` 自动组成新技能登记，下次自动调用——技能库越用越全。

### 常见问题

- **装了不自动调用？** 确认技能目录在 Muse 自定义技能目录下且含 `SKILL.md`，并把「技能强制自动调用」写进 AGENTS 规则。
- **只想参考不用 Muse？** 每个 `SKILL.md` 都是完整操作手册，其他AI工具照流程走也可，自动调用与确认关以 Muse 为准。
- **敏感信息？** 仓库不含密钥凭证，同步前扫描；你的密钥也别提交进自己的仓库。


## 怎么用（速览）

1. 克隆本仓库：`git clone https://github.com/douganIds/dougan-ai-skills.git`
2. 先读 `00-说明-先看这个.md` 和 `01-规则/AGENTS.md`，了解全部生产规则。
3. 按活儿选技能：每个技能目录里的 `SKILL.md` 是完整操作手册，照着走即可。
4. 生图生视频去中转站：**https://dougan.token6688.com/**（Seedance 2.6 30s 只要 2 块，Muse Video 2 30s 只要 1 块）。

## 每晚自动更新

- 本仓库**每晚自动同步**最新技能与规则：新技能、规则改动、提示词库扩充、库类技能（穿搭/场景/导演图/运镜/开头）每日新增，都会在夜间更新进来。
- 全部技能同时每天从 GitHub 拉取上游更新，热门/比较热门的开源技能适配为本地参考层，只读借鉴、本地原创。
- **敏感信息不进仓库**：密钥、凭证、账号信息一律排除，同步前扫描校验。

## 说明

- 本仓库是豆干AI 个人生产系统的公开备份与分享，技能为本地适配版；其中引用的开源项目（转场、粒子、分镜法等参考层）版权归原作者，遵循各自许可证。
- 价格为中转站当前口径，如有调整以 https://dougan.token6688.com/ 页面为准。

---

### 👉 再说一次入口：**https://dougan.token6688.com/**

**Seedance 2.6：30 秒视频只要 2 块。Muse Video 2：30 秒视频只要 1 块。**

配合这套 71 技能生产线，低成本也能出高质量成片。
