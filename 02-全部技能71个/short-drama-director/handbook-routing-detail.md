# 总控手册细节：权威归属、指令与阶段路由

> 权威归属、命令路由、阶段必读与按需触发的长表。主手册 `references/master-handbook.md` 留摘要；查阶段必读什么、何时读哪份规则、命令对应哪条管线时读本文件。路径相对技能根目录，子技能为同级 custom-skills 下的 `sd-*`；本地只装有 sd-script-engine、sd-storyboard-engine、sd-qc-engine（2026-12-26 核实），其余引用到时如实说明未装、不假装已读。本地规则优先：融合法为主体、开工锁降级为参考、不替代文案≠资产≠视频确认分关（2026-12-25，见主手册首节）；下表「必须指定/停下询问」按此理解。无 C 交付形态前置锁，md 主档、P4 结尾选导出形态。

### 套装目录总览（1 总控 + 10 子技能 · 四层纵深）

| 层 | 技能 | 职责一句话 |
|---|---|---|
| **L0** | `short-drama-director` | 总控：开工锁 / 素材形态 / 55 份规则库 / 七段式 / 机检门位 / P0~P2 门禁 |
| **L1** | `sd-decision-engine` | 情境映射 E01~E15 + 80/15/5 权重 + 情绪锚点表 + 构图雷区 A/B 双态白名单 |
| **L2** | `sd-recon-engine` | 素材采风（〇·1 锁 ③④）：信源分级 + 采风四步 + 对标情报卡十三项 + 证据纪律 |
| **L2** | `sd-script-engine` | 剧本：六阶段链 + 反捧杀 + 创作笔记 + 五视角审稿 + 会诊警报 + 台词七维 + 节奏矩阵 |
| **L2** | `sd-asset-engine` | 资产：三清单 + 九宫格/立绘/道具 + 场景连续性 + 道具单实例锁 + 人群调度 |
| **L2** | `sd-storyboard-engine` | 文戏分镜：机位 + 段内衔接 5 维 + 运镜 5 模式 + 故事板图 + SHOT_TEXT 卡 + 剧情分镜格 |
| **L2** | `sd-combat-engine` | 通用打戏（R2）：八类自然句 + 铁律 + 招式库 + 摄影机行为锁 + 战场群战速查 |
| **L2** | `sd-xuanhuan-engine` | 玄幻仙侠打戏（R3）：黄金颗粒度 + 双向力量互换 + 尺度四件套（独立仓库） |
| **L2** | `sd-real-engine` | 真人写实打斗（R1）：11 环动力链 + 真实格斗招式库 + 多人战斗调度（独立仓库） |
| **L3** | `sd-feed-engine` | 投喂适配：A/B/C 模式 + 投喂层闸门（独有七类）+ 素材映射/人物锚定 + 多段衔接 + 工程语言清洗 |
| **L3** | `sd-qc-engine` | 质检：连续性台账 + 剪辑转场分段门 + 声音设计 + 后期音乐 + 机检手册 |

### 现行规则域总览 · 唯一权威归属表（每个规则域只能有一个 SOURCE OF TRUTH）

> 本节是**唯一总览视图**，行号沿用原包（缺号为原包未设该域）。铁律：**一条规则只能有一个权威文件**，其余文件一律"引用不重定义"。改规则时只改「唯一权威」文件 + 本表一行，**禁止在别处再写一遍**（同一件事写三遍＝执行时三套口径）。「其余文件的角色」列只写**边界**，不写细则。

| # | 规则域 | 唯一权威（SOURCE OF TRUTH） | 其余文件的边界 |
|---|---|---|---|
| 2 | 素材来源（〇·1） | `sd-recon-engine/SKILL.md` + 其 references | 总控 §〇·1 只管锁的判定与挂载条件 |
| 3 | 锁系统（〇·1/A/B/D/I） | **总控 `SKILL.md` §〇 与主手册开工锁节（唯一）** | 子技能一律"引用不定义" |
| 4 | 模型版本契约与七段式 | `references/model-adapters.md` §5 | 主手册模型硬差异节只做能力概览 |
| 6 | 画幅 | `references/aspect-ratio-adaptation.md` | 其余文件只写"按 B 锁执行" |
| 7 | 段缝衔接（D 锁 ①②③） | `references/segment-splicing.md` | sd-feed / sd-storyboard 各留薄指针 |
| 7b | **技巧型转场（D 锁 ④）** | **`references/creative-transition-library.md`** | **按剧情选用非必用**（法则 20·★） |
| 8 | 画外声（OS / VO） | `references/vo-os-weaving.md` | — |
| 9 | 生产顺序（P0~P5） | `references/asset-first-pipeline.md` | 子技能只写自己阶段的硬产出 |
| 10 | 剧本引擎与台词七维 | `sd-script-engine/` | 主手册法则要点节只列骨架 |
| 12 | 资产（三清单/四格板/道具/场景） | `sd-asset-engine/` + `references/asset-spatial-ledger.md` | 「图N」编号口径以 `asset-first-pipeline.md` 为准 |
| 13 | 文戏分镜与机位 | `sd-storyboard-engine/` | `camera-specs-15rules.md` 只保留规格 |
| 14 | 打戏三档 | R3→`sd-xuanhuan-engine` / R1→`sd-real-engine` / 通用→`sd-combat-engine` | 主手册与本文件末节保留档位判定表 |
| 15 | 投喂封装与投喂层闸门 | `sd-feed-engine/` | 七段式字段写法仍以 `model-adapters.md` §5 为准；**闸门与 C 系的分工表**在 `feed-mode-and-gates.md` §二·分工表 |
| 16 | 连续性/剪辑转场/声音/后期音乐 | `sd-qc-engine/` | P0~P2 门禁仍以 `quality-gate-review.md` 为准 |
| 17 | 出稿机检 | `scripts/validate_prompt.py` | 使用手册在 `sd-qc-engine/references/machine-check-manual.md` |
| 18 | 包级自检 | `scripts/check_package.py` | 打包时跑 |
| 19 | 版本口径 | 总控 `SKILL.md` frontmatter + `README.md` | **全包只允许一个版本串**（以 frontmatter 常量为准，不在正文写死）；沿革不参与 CURRENT 判定 |
| **20** | **场面调度与站位决策** | **`references/blocking-direction.md`** | 站位"怎么写进提示词"归 `asset-spatial-ledger.md` §三 + `model-adapters.md` §5.0；本域只管**怎么决定** |
| **21** | **故事板图 · SHOT_TEXT 卡 · 剧情分镜格** | **`storyboard-sheet-template.md`**（§十一 = SHOT_TEXT）/ **`plot-deduction-grid.md`**（剧情分镜格） | 五宫格场景图归 `sd-asset-engine`（纯场景无人）；HTML 看板归 `storyboard-board-lite.md`；15 格 PREVIS 归 `sd-combat-engine/`；**六者互不替代** |
| **22** | **场景空间事实与状态变体** | **`asset-spatial-ledger.md` §四** | 玄幻战力尺度归 `sd-xuanhuan-engine`；本域管坐标系 / SET_STATE / 空气介质 / 尺度参照 / 年代锚 |
| **23** | **素材存在形态与接线单** | **`references/asset-delivery-modes.md`** | `asset-first-pipeline.md` 只写门禁速查表；「图N」要素归 `asset-spatial-ledger.md`；引用红线归 `asset-mapping-and-rules.md` |
| **25** | **画风锁知识库（方案通称 F 锁）** | **`references/style-bible/`** 8 份 + `scripts/style-lock-ladder.py` / `style-lock-recommend.py` | 〇节 I 锁只写锁纪律与流程；11 槽位/成品块/判据细则引用不重定义；**交付层零人名铁律归本域** |
| **26** | **表演（行为与动机层）** | **`references/acting-direction.md`** | 面部微表情归 `facs-*` 三份；神态纪律归 `shot-economy-and-acting.md` §五·五 §六；**三层正交互补，本域只管「行为与动机」** |
| **27** | **台词语感（拟人化/口语化/称呼）＋ 对白密度** | **`sd-script-engine/references/dialogue-naturalization.md`** | 台词**诊断**归 `dialogue-doctor-7d.md` + `roundtable-review.md` §1.12；台词**量**归 `dialogue-speed-check.md`；方言**口音**归 `dialect-voice-control-dictionary.md`（外挂，不进本表） |
| **28** | **交付层形态与踩坑红线** | **`references/delivery-pitfalls.md`** | 主手册交付规约只写件数/分层/命名硬门；资产字段以 `sd-asset-engine/references/` 三模板为上位权威 |
| **29** | **成片穿帮防治与复盘归因** | **`references/blooper-prevention-playbook.md`** | 机检 C35~C39 只在手册登记口径；**★画幅-剧型分档（§十·10.0）在该文件唯一权威**（16:9 半精品要意境 vs 9:16 竖屏只要台词钩与冲突） |
| **30** | **群像行为调度** | **`short-drama-director/references/crowd-behavior-direction.md`** | 三层闸门 + 停顿-恢复曲线 + 投喂层三槽位；`GRP-N` 锁长相（资产层）/ `blocking-direction.md` 锁点位（调度层）/ `short-drama-camera-system.md` §六 锁景别（分镜层）/**该文件锁行为**；**机检 C40 唯一权威在该文件**，C25b 是其反面 |

> **📎 外挂参考资料（非规则域，不占本表行）**：`references/dialect-voice-control-dictionary.md`（全国 50 套方言 AI 配音控制词典）是**资料查询表**——**不进本表、不设门禁、不参与机检**，只服务「对白语气位」的音质维，按需调用。

**冲突裁决顺序**：① 本表「唯一权威」列 → ② 总控锁系统 → ③ 子技能内文 → ④ 示例 / 演示产物。**示例永远不覆盖规则**。

> **维护纪律**：改动规则或数值口径，必须同步三处——本表对应行 + 该行「唯一权威」文件 + 机检脚本（若涉及可机检项）。**三处不同步 = 变更不可见**；同时在 `CHANGELOG.md` 追加一条。
>
> **★ 元规则一（同概念单一权威）**：**同一概念在包内出现 ≥2 处时，必须指定唯一权威，其余处一律写成指针**。实证：`人物声音卡` 曾有**三个互不覆盖的版本**。**改动或新增时必问：这个概念还有几处写了？** 本条无法机检，靠人工自查并在此登记。
>
> **★ 元规则二（挂载即生效）**：**"写了规则"≠"规则会生效"**——**决定生效的是它「在不在某阶段的必读清单或按需触发台账上」，不是它被标了什么标记**。故：**新增任何规则文件，必须同步落一处挂载**（阶段必读清单 / 按需触发台账 / 其子技能 SKILL.md 的引用位），否则由 `check_package.py` `[E*30]` **打包即 FAIL**。**权威标记（★）只是"它重要"的声明，不构成"它会被读到"的保证。**
>
> **★ 元规则三（禁令必须配供给）**：写禁令前先分两类——**边界加固型**（已有正向定义，禁令只防越界，允许裸写）vs **抽象目标型**（只有一个"不许 X"，没有"怎么做才对"，**必须同时补正向供给**）。**判据（一句话）**：**把这条禁令整句删掉——执行者还知道该怎么做吗？** 知道 → 边界加固型；不知道 → 抽象目标型，必须补方法/素材/示例/量化标准。实证：`台词机械化`与`反派降智`两次事故都是抽象目标型裸写。
>
> **★ 元规则四（断言只能锁「唯一权威常量」，不得锁「字面数字/字面串」）**：**把某个数字/口径写死进断言文案或断言条件，等于给这个数字上了锁——即使它是错的，也永远改不掉；而真值一旦变化，断言会反过来"证明"错值是对的。** 计数类断言必须引用**同一个常量**（`f"{EXPECTED_REFS} 份规则库"`），旧值用**显式防回归**（`"<旧值>" not in skill`）。实证：同一文件内规则库份数出现两个值，而 3 处断言把过时值写死——**断言在为错值背书**。**判据：这个断言里的数字，改了会不会导致别的提交失败？** 会 → 必须收口到一个常量。
## 快速指令路由与模式切换

| 常用指令 | 对应功能与底层库调用 |
|---|---|
| **`/写剧本`** 或 **`初始化项目`** | 启动五阶门控剧本引擎，输出前提、因果节拍表与标准排版剧本。 |
| **`/剧组产出册`** 或 **`/生成台账`** | 启动 P2 数字资产包：输出《完整资产清单》→ **按素材形态产出**（M0 外观档案 / M1 出图提示词+编号+接线单 / M2 分批出图）→ 交付对应台账（CHR/AUD/PRP/SCN/Uxx）。 |
| **`/数字资产包`** 或 **`/资产图册`** | P2 核心入口：提取全部实体 → 建案清单确认 → **按形态产出并交付**（M0《外观档案册》/ **M1《资产编号册 + 素材接线单》** / M2《资产图册》）。 |
| **`/素材形态`** 或 **`/接线单`** | **素材形态域**：`/素材形态` 查看或切换 M0/M1/M2；`/接线单` 只出《素材接线单》（图号→用途→你该挂哪张→只控制什么/不控制什么），不改提示词。权威 = `references/asset-delivery-modes.md`。 |
| **`/只要提示词`** | 强制降 **M0**：去掉稿件里所有图号槽位，一致性改由**文字锁**（外观档案复述块）承担。 |
| **`/我图出好了`** | 升级 **M2**：登记《资产图册》并切换到图像级核验。 |
| **`/方言配音`** 或 **`/方言`** | **外挂参考**：按地区调取 `references/dialect-voice-control-dictionary.md` 的控制口径，写进对白语气位（音质维）。**非规则域、不改任何既有规则**。 |
| **`/情绪曲线`** 或 **`/情绪节拍`** | 启动 12 节拍情绪量化引擎，输出全片张力诊断表并生成情绪波折折线图。 |
| **`/角色资产板`** 或 **`/角色遗传推导`** | P2c·第一批：T1 男女主锁定脸模 → 亲缘推导 T2/T3 → 交付按选定板式的角色资产出图提示词；用户明确下达出图口令时才直接出图（见主手册 E 条）。 |
| **`/顶视图`** 或 **`/机位调度`** | 绘制空间俯视平面机位调度图，标注 CAM1~CAM4 编号与 180° 动作轴线。 |
| **`/做分镜`** | 自动路由文戏微表情流或武戏 15 格动力链 PREVIS，应用三手法六式衔接；**多段任务先过 D 锁（段缝衔接方式四选一，④ 技巧型转场见 `creative-transition-library.md`），段缝两侧逐对标接缝式（`segment-splicing.md`）**。**镜长按法则 17 由剧情倒推，禁等分；出稿机检 C13 拦镜长雷同。** |
| **`/台词诊断`** 或 **`台词体检`** | 启动台词专科医生，输出角色语言指纹、七维诊断与三段式改写。 |
| **`/微表情`** 或 **`/表情诊断`** | 启动 FACS 微表情引擎：空泛情绪词 → AU 配方替换（四区拆解+强度三档+时序+英文 kernel）；可产出角色情绪库 / FACS cue 表，或按自检清单做表情审查。 |
| **`/表演档案`** 或 **`/表演指导`** | 启动**表演指导层**（`references/acting-direction.md`）：按五支柱（目标/障碍与代价/战术/节拍/潜台词）为角色写**表演主档案**（含「然而，当 X——」破功句 + Voice 声线锁）→ P3 落成逐镜**节拍表** → P4 只投喂压缩版（≤2 句进镜行）。**与 `/微表情`（FACS 面部层）正交互补：本命令管「行为与动机」。** |
| **`/语速自检`** 或 **`台词语速检查`** | 启动 dialogue-speed-check 语速自检：拆句 $\rightarrow$ 计数 $\rightarrow$ 套档 $\rightarrow$ 判定。 |
| **`/生成视频提示词`** | 输出 Seedance 2.6 / 2.5 / 2.0 分层独立三层解耦提示词组（每组时长按模型契约: 2.5 ≤30s / 2.0 ≤15s）（⚠️ 画幅必须以用户指定 16:9 或 9:16 为准，禁止默认回落竖屏）。**投喂前必过清单（按序）：① `seedance-render-engine`（三层解耦+时长预算）→ ② `aspect-ratio-adaptation`（画幅回填）→ ③ `camera-specs-15rules`（镜头五要素+景别阶梯）→ ④ 有对白必过 `dialogue-speed-check`（语速自检）+ `wenxi-micro-expression`（金句发酵）+ `model-adapters.md` §5.2（**语气位必写**，2.0/2.5 同规格）；有 OS/VO 必过 `vo-os-weaving`（声画分离/配额）→ ⑤ 战斗段**先定档**（`sd-combat-engine/references/tier-and-finisher-system.md` 〇节）**再取库**：R3玄幻 → `sd-xuanhuan-engine` / R2武侠现代 → `sd-combat-engine` / R1写实 → `sd-real-engine`→ ⑥ 出稿前过 `quality-gate-review` → ⑦ **出稿机检**跑 `scripts/validate_prompt.py <稿> --model 2.5\|2.0`，P0 FAIL 清零才交付。完整执行序列见 `references/prompt-feeding-checklist.md`。** |
| **`/导出工作流参数`** | 导出适用于 WorkBuddy / 豆包工作流 / Canvas / API 的结构化载荷（⚠️ 载荷内 `aspect_ratio` 回填用户指定画幅）。 |
| **`跳过确认，直接出整集`** | **极速直出模式**：后台静默执行全套工业约束，前台直接输出无后台词污染的成品。**软推断范围仅 〇·1 素材来源（须在首行说明）；A 模型 / B 画幅仍须用户指定或确认，不得推断**（见下文极速直出编排）。 |
| **`/看板`** 或 **`编译看板`** | 把项目 md 一键编译为**单文件离线分镜看板**（`scripts/build_board_lite.py`，双击即开；规范见 `references/storyboard-board-lite.md`）。 |
| **`/审查`** | 启动 P0/P1/P2 独立质检门禁与声音三层相对电平诊断；**改稿复验入口**——修改类任务必须跑「局部验证 → 联动冲突检查 → 全量审核」三步闭环并附《改动复验报告》。 |
| **`/拉片诊改`** 或 **`/验片`** | 启动**多模态成片/废图逆向诊断协议**（`references/quality-gate-review.md` §四）：对照 12 类实拍高频翻车症状→C 码根因矩阵，精准定位跑片崩坏原因并直接产出打好补丁的 V2 重抽提示词。 |
| **`/状态台账`** 或 **`/编译投喂`** | 调用 `scripts/sd_core.py --init-state` 维护跨阶段 `project_state.json`，并用 `scripts/compile_feed.py` 一键编译零格式错误的七段式投喂稿与《素材接线单》。 |

---

## 多技能套装路由（1 总控 + 10 子技能 · 四层纵深架构）

> ⚠️ **本章是「总控的内部调度机制」，不是「用户操作手册」。** 用户全流程使用时**只跟总控对话一次**，本表的全部路由由总控自动完成，用户无需阅读、无需手动指定任何一行。本章只服务于「总控内部如何按阶段分流」以及「点名单模块的进阶用户」。

> **架构分工**：跨阶段共享权威（锁系统〇节 / 七段式 `model-adapters.md` / 画幅 / 段缝 / FACS / **55 份规则库** / `scripts/` 机检全家桶）**保留在本总控**；领域专精规则下沉到 **10 个子技能**。
>
> **打戏三档分流**：通用武侠物理打斗 → `sd-combat-engine`；R3 玄幻仙侠斗法 → `sd-xuanhuan-engine`（完整规则库权威）；R1 真人写实克制 → `sd-real-engine`（完整规则库权威）。后两者同时保有独立开源仓库，可脱离套装单独分发。

### 四层纵深架构总览

```
L0 · 总控层   short-drama-director（〇·1 素材来源 / 锁系统 A~H / 法则 / 路由 / 机检权威）
                    ↓ 素材来源分流 + 路由
L1 · 决策层   sd-decision-engine（情境映射 E01~E15 / 80·15·5 / 情绪锚点表 / 雷区 A·B 白名单）
                    ↓ 选型依据
L2 · 生产层   ★sd-recon-engine（素材采风 · 〇·1 锁 ③④ · 出《对标情报卡》）· sd-script-engine（剧本）
              sd-asset-engine（资产）· sd-storyboard-engine（文戏）· sd-combat-engine（打戏）
              sd-xuanhuan-engine（玄幻）· sd-real-engine（真人）
                    ↓ 产出
L3 · 交付层   sd-feed-engine（投喂 A/B/C 模式 + 投喂层闸门）· sd-qc-engine（质检/声音/后期音乐）
```

### 套装成员与管线映射

```
总控 short-drama-director（〇·1 素材来源 → 锁系统 A/B/D/I → 全流程编排 → 看板输出）
  ├─ L0 调度环（总控内 · P3 第一环）
  │   ★ references/blocking-direction.md 场面调度与站位决策层（文字平面图 → 摆位 → 节拍闭环 → 权力几何 → 道具账 → 镜头策略模式）
  ├─ L1 决策层
  │   ⓪ sd-decision-engine   决策引擎（P3 前置：情境映射 + 情绪锚点表 + 雷区判定）
  ├─ L2 生产层
  │   ① sd-recon-engine      ★采风引擎（〇·1 锁 ③④：P1 之前出《对标情报卡》——信源分级 + 采风四步 + 十三项字段 + 六条证据纪律）
  │   ② sd-script-engine     编剧引擎（P1 上游扩展：六阶段编剧链 + 反捧杀 + 台词七维 + **★外来剧本润色层〔成型外部剧本 → 补表演层/调度层 → 适配分镜铁律，只补不动 + 回签〕**）
  │   ③ sd-asset-engine      资产引擎（P2 资产锁定执行层 + 连续性/群像）
  │   ④ sd-storyboard-engine 分镜引擎（P3 文戏/日常戏 + 段内衔接5维 + 运镜5模式 + **★故事板图/面板链** + SHOT_TEXT 分镜线稿卡）
  │   ⑤ sd-combat-engine     打戏引擎（P3 通用打戏/武侠 + 摄影机行为锁速查）
  │   ⑥ sd-xuanhuan-engine   玄幻引擎（P3 R3 玄幻仙侠专精：法术/剑阵/法相/尺度几何）
  │   ⑦ sd-real-engine       真人引擎（P3 R1 真人写实专精：格斗/警匪/多人战斗）
  └─ L3 交付层
      ⑧ sd-feed-engine       投喂引擎（P4 投喂适配：A/B/C 模式 + 投喂层闸门）
      ⑨ sd-qc-engine         质检引擎（P5 执行层：连续性/剪辑/声音/后期音乐/机检手册）
```

### ★ 强制读取清单（每个阶段动手前必读 · 治「子技能只挂名不执行」）

> **病根**：**「自动路由」并不会真的自动发生**——SKILL.md 是被读到才生效的文档，不是运行时代码。不显式读子技能文件 = 该层规则不存在。
> **铁律**：下表列出的文件，**动手写该阶段产物前必须实际读取**（不是凭记忆、不是凭总控摘要）。读完再写，缺一即视为该阶段未执行。
> **预算现实性（必读）**：P3 文戏路径若按全量列读合计约 **12 万 token**，而 §预算铁律 自定「单批 ≤8000 token」——**必读量比预算大 15 倍，物理上读不完**。故各阶段只列**最小必读集**，其余走《按需规则文件 · 触发条件台账》现查。**打戏段仍须按档全量读本档核心库**（不可切片）；非打戏段不要求通读打戏库。
>
> ⛔ **不设摘要层（用户裁定 · 原「运行态微核」已整环移除）**：本包曾编译过一份 `agent-system-core.md`（运行态微核）作为压缩入口，**已删除**。原因：它的速查表部分是**手写副本**、不随全库自动同步——2026-10-13 改锁后它仍输出旧口径（C「不阻塞」/ I「可默认」），**而它排在原文之前、又被指定为「先读」→ 成了执行者读到的第一口径，直接导致锁被跳过**。
> **现行铁律：一律读原文。** 下表文件**必须实际打开读到**；⛔ 不接受任何形式的摘要 / 压缩稿 / 编译产物替代原文——**摘要的位置越靠前，它漂移时的害处越大**。

| 阶段 | 触发时机 | **必读（最小集 · 显式读取）** | 该阶段硬产出（漏 = 未执行） |
|---|---|---|---|
| **P0·1** 素材来源 | 任务最开始（先于一切创作） | 总控 §〇·1；③④ 读 `sd-recon-engine/SKILL.md` + `source-ladder.md` + `recon-evidence.md`（成卡时加读 `intel-card.md`） | 素材来源回显 + **写入 P0A 基准表**；③④ 另出《对标情报卡》并经用户确认后才进 P1 |
| **P0A** 立项 | 〇·1 锁定后 | 总控 〇节（锁）+ `asset-first-pipeline.md` + **`asset-delivery-modes.md`（素材形态 M0/M1/M2 判定 + 接线单）** | 锁回显（〇·1 / A/B/C/D）+ P0A 基准表（**含素材来源、素材形态两字段**）；**素材形态默认 M1**（不符降 M0，交回图升 M2） |
| **P0B** 决策 | 分镜前 | `sd-decision-engine/SKILL.md` + `context-mapping.md` + `emotion-anchor-table.md` + `forbidden-zone-whitelist.md`（★构图雷区 A/B 双态白名单） | 情绪锚点表（情境 ID + 80/15/5 锁定机位组合 + 构图雷区 A/B 清单） |
| **P1** 剧本 | 素材来源锁定后（③④ 须先出情报卡） | `sd-script-engine/SKILL.md` + `six-stage-pipeline.md` + **`dialogue-naturalization.md`（台词拟人化引擎：称呼表 / 书面→口语对照 / 撒碎屑四法 / 认症表 / 阶段⑤ 过站）+ 总控 `dialogue-doctor-7d.md`（台词七维诊断 · 定稿前体检）**——前者管「怎么写」、后者管「哪里不对」，缺任一即台词必机械；按需 `roundtable-review.md`；输入是成型外部剧本时先读 `external-script-polish.md` | 可追溯分集剧本 + 无爽点捧杀；外来剧本另出 `POLISHED_SCRIPT.md` + `POLISH_CONFIRM_CARD.md` + `POLISH_FINDINGS.md` |
| **P2** 资产 | 剧本就绪后 | `sd-asset-engine/SKILL.md` + 必读 `sd-asset-engine/references/scene-grid-template.md`（九宫格）· `character-portrait-templates.md`（立绘）· `prop-template.md`（道具）+ 总控 `asset-spatial-ledger.md` §四（场景出图分工 + 空间事实五件事含**年代锚 ERA_ANCHOR**）+ 剧本层《世界锚卡》《人物锚卡》随 HANDOFF 交接 + `asset-delivery-modes.md` | 按形态产出（M0 外观档案复述块 / **M1 出图提示词 + 图号 + 接线单** / M2 分批锁定）；三清单；每场景坐标系与 SET_STATE 状态变体；每角色年龄锚+体型锚+身份外观（C26c/C26d）；**五宫格提示词须含 8 字段**（内容分配/锁定模式/摄影机矩阵/摄影机参数/光照曝光/标注要求/画面纯净/风格分支）；**场景母版与九宫格两类都出、互不替代**；写完必跑 `check_asset_blocks.py` FAIL 清零 |
| **P3** 分镜 | 资产锁定后 | **⓪ ★表演环：总控 `references/acting-direction.md`**（不读＝表演层未启动）；**① 调度环** 总控 `blocking-direction.md`（先建坐标系→摆位→节拍闭环→权力几何→道具账→定镜头策略）；**② 分镜环** `sd-storyboard-engine/SKILL.md` + `short-drama-camera-system.md` + `shot-economy-and-acting.md` + `scene-space-adaptation.md` + `segment-linkage.md`；**③ 图形化环** `storyboard-sheet-template.md`（★故事板图 + SHOT_TEXT 卡）+ `plot-deduction-grid.md`（★剧情分镜格 · **条件必出**）；**④ 穿帮防治环** 总控 `blooper-prevention-playbook.md`（C35/C36/C37 权威 · 写画面主体/站位声明/禁止项前必读）；**打戏按档全量读本档核心库，禁只读引擎 SKILL.md 与招式库**——R1 `sd-real-engine`：`r1-combat-core.md` + `kinetic-chain-11.md`〔11 环动力链〕+ `defense-evasion-rules.md`〔防守三态〕+ `impact-physics.md`〔受击物理〕+ `camera-action-specs.md` + `render-adapters.md`；R3 `sd-xuanhuan-engine`（**xuanhuan-combat-director V2.6.0 Ultimate 全量 9 份库强制必读**）：`core-combat-laws.md` + `camera-specs-15modes.md` + `close-quarters-engine.md` + `xuanhuan-elements-vfx.md` + `grand-scale-domains.md` + `arsenal-moves-library.md` + `arsenal-parameter-library.md` + `character-scene-presets.md` + `epic-battlefield-protocols.md`；R2 `sd-combat-engine`：`combat-iron-laws.md` + `combat-construction.md` + `eight-sentence-masters.md` + `combat-rhythm-and-load-guardrails.md` + `impact-frame-and-banlist.md` + `vfx-rendering-mandate.md`；其余按需查各引擎 SKILL.md | 《角色表演档案》（每主要角色一份 · 五支柱 + Voice 声线锁）+ 逐场节拍表 + 文字平面图与站位声明 + 分镜稿 + 故事板图提示词（CLEAN_GRID）+ 剧情分镜格/豁免理由 + 群像声明；写进 **P3 图形化交付清单**，**禁静默跳过** |
| **P4** 投喂 | 分镜定稿后 | `sd-feed-engine/SKILL.md` + `feed-mode-and-gates.md`（投喂层闸门 · 含与 C 系的分工表）+ `asset-mapping-and-rules.md` + 总控 `model-adapters.md` §5（七段式唯一权威）+ `segment-splicing.md`（D 锁）+ `prompt-feeding-checklist.md`（§〇·补 8 项）+ `blooper-prevention-playbook.md`（投喂镜行穿帮面） | 七段式投喂稿 + 投喂层闸门与 C 系机检**合并报告**（一次 `gate_check.py` 出）+ 台词完整性对照记录 |
| **P5** 质检 | 投喂稿完成后 | `sd-qc-engine/SKILL.md` + `machine-check-manual.md` + `continuity-ledger.md` + 总控 `asset-delivery-modes.md`（按形态改判一致性门）+ 跑 `validate_prompt.py`（**多段稿一律加 `--by-segment`**）+ `check_asset_blocks.py` | 连续性台账（含素材形态字段）+ 机检报告（FAIL 清零）+ 看板；M0/M1 一致性门改判为「与文字档案一致」，**禁称图像级核验** |
| **交付标配**（别名 P4.5 · 默认必出 · CT5-P45 条件门） | 每次 P4 交付后 | `sd-storyboard-engine/references/p45-previs-storyboard.md`（★唯一权威） | `{项目名}-预演故事板.md` 独立文件：一段一节 = 「本段要验什么」+ 故事板提示词 + 「看图先看这三点」；**⛔ 只出提示词、不出图**，不入册、不占槽；交付清单须列「预演故事板：段n~段m ✅ / ⛔未附（理由）」；与 P3 故事板图（生产资料）**禁互相替代** |

**自检动作（AI 助手在每阶段开始时执行 · 含【外挂激活回执头】硬门）**：在内部确认「本阶段必读文件已读」，再开始产出。**上下文不足以全文读取时，必须至少读取该文件的模板/字段结构部分**——模板字段是硬约束，不可用印象替代。

> 🔒 **【外挂激活回执头（Execution Receipt）】（专治 AI 偷懒跳读子技能）**：「内部确认已读」看不见＝可被静默跳过。**凡挂载子技能产出的分镜稿（P3）与投喂稿（P4），文档顶部除声明 `> 素材形态：M0/M1/M2` 外，必须紧随输出三行【外挂激活回执头】**，并从实际读取的子技能文件里摘出本次选用的具体专属条目名（未读文件绝对填不出真条目）：
> ```markdown
> > 素材形态：M1（编号占位）
> > 激活外挂：sd-real-engine（R1 写实档）+ sd-decision-engine
> > 已读子库：kinetic-chain-11.md / defense-evasion-rules.md / impact-physics.md / forbidden-zone-whitelist.md
> > 本段调用外挂指纹：【动力链：蹬地→拧胯→送肩】｜【防守态：格挡卸力+偏头闪避】｜【情绪锚点：E04 压迫对峙】
> ```
> **跨阶段卡片交接铁律**：① P0B《情绪锚点表》锁定的 80% 核心机位组合与雷区白名单必须在 P3/P4 镜行头落地；② P3《角色表演档案》的 **Voice 声线锁**必须貼入 P4【核心人物】行尾（C30c），**Business 身体任务**与「**然而当 X**」破功反应必须落入对应镜行；③ P3《故事板图》七态动作相位必须逐格对应进 P4 投喂镜行。
### ★ 按需规则文件 · 触发条件台账

> **由来**：不在阶段必读清单里的规则文件靠本表挂载：标了 ★ 或进了权威归属表不等于会被读到，触发条件成立才算挂载生效。
>
> **三条铁律**：① 下表所列 = **按需读取**，**「按需」≠「可读可不读」**——**触发条件一旦成立即「必须读」，不读＝该阶段未执行**；② ⛔ **本表之外不得再存在「只标 ★ 而无触发条件」的规则文件**，新增规则文件**必须同步登记本表**（`check_package.py` `[E*30]` 断言强制）；③ **判定权在触发条件，不在「我记得有这条规则」**——凭印象代言＝跳读。**路径一律写全，禁缩写**（缩写会让"挂载"变成"看起来挂载"）。

| 触发类别 | 触发条件（成立即必读） | 必须读取的文件 |
|---|---|---|
| **锁 · B** | B 锁画幅锁定 | `references/aspect-ratio-adaptation.md` |
| **锁 · D** | D 锁 ④ 技巧型转场选用 | `references/creative-transition-library.md` |
| **锁 · I（画风锁）** | 用户启用画风锁 | `references/style-bible/` 8 份全读：`style-lock-protocol.md` → `director-to-prompt-protocol.md` → `director-param-library.md` → `style-prefix-blocks.md` → `director-style-catalog-74.md` → `style-fit-and-combat-matrix.md` → `style-archetype-taxonomy.md` → `style-bible-spec.md` |
| **★ 群像行为层** | 调度环标 `群像：A/B` / 用户反馈「背景人呆滞·不动·没反应·像僵尸」/ 公共空间多人同框（教室·食堂·闹市·朝堂·客栈） | `references/crowd-behavior-direction.md` —— 唯一权威：三层闸门（A/B/C 开关 → R/P/S 三型 → C40 条件动检）+ 停顿-恢复曲线 + 投喂层三槽位。**C 类段（密闭双人/打戏/纯特写）不读**，只写 `除 @XX 外无其他人物` |
| `references/color-card-and-image-models.md` | **仅限**用户选用唯美 2.5D/3D CG 画风时按需读取（与选四格还是八格无关；**真人实拍/写实风严禁读取**） |
| `references/duration-and-pacing-law.md` | P3 分镜拆段裁定三档弹性段长、防止硬凑 30 秒空镜时读取 |
| `references/cross-segment-spatial-handoff.md` | 多段任务编写【站位声明】末行 G8 跨段空间交接卡（C83~C85）时读取 |
| `sd-script-engine/references/shootability-and-pacing-v51.md` | P1 剧本开发/优化时检查视听可拍性 E37~E40、极速进场与路径消歧时读取 |
| **★ 表演层** | P1 写《角色表演档案》/ P3 每场写节拍表 | `references/acting-direction.md` —— 不读＝表演层不启动（人物变成"一副面孔念台词"） |
| **表情层** | 特写 / 微表情 / 情绪关键拍 / 表情易崩镜头 | `references/facs-micro-expression.md`（★权威）+ 按需 `references/facs-au-dictionary.md` / `references/facs-emotion-recipes.md`；文戏情绪递进另加 `references/wenxi-micro-expression.md` |
| **P0A** | 选运行平台（WorkBuddy / 豆包 / OpenClaw / Dify） | `references/agent-platform-adapters.md` |
| **P1** | 走五阶门控剧本路径（与六阶段链并列） | `references/screenplay-gate-engine.md`；要情绪曲线时加 `references/emotion-beat-curve.md` |
| **P2** | 建《剧组产出册》台账 / 做亲缘遗传推导 | `references/production-ledger-handbook.md` / `references/character-lineage-and-sheets.md` |
| **P3** | 段内切接 / 15 秒规格核查 / 顶视图机位图 / 视听文法核查 | `references/camera-transitions-6types.md` / `references/camera-specs-15rules.md` / `references/spatial-topview-camera.md` / `references/cinematic-dramaturgy-rules.md` |
| **P3 / P4** | 有 OS（内心独白）或 VO（旁白） | `references/vo-os-weaving.md` |
| **P4** | 台词字数 / 语速自检 | `references/dialogue-speed-check.md` |
| **P4** | 多段时长预算 / 三层解耦核查 | `references/seedance-render-engine.md` |
| **P4.5 / 交付标配** | **预演故事板（默认必出 · CT5-P45 条件门；豁免须写明理由）**：单镜过场 / 纯空镜 / 纯字幕段 · 用户明确说不用 · 尚未进入 P4 | `sd-storyboard-engine/references/p45-previs-storyboard.md`（只出提示词不出图，独立 md，不入册不占槽） |
| **P5** | P0/P1/P2 三级质检门禁 / 出看板 | `references/quality-gate-review.md` / `references/storyboard-board-lite.md` |
| **P5 / 复盘** | 用户拿成片来拉片复盘（ffmpeg 抽帧逐格对稿）/ 成片穿帮要求归因到稿 | `references/blooper-prevention-playbook.md` §九拉片-改稿闭环六步 + §一~§八归因对照（根因归到「稿子哪句没写死」，不接受「模型问题」；改稿走画面主体→站位声明→禁止项） |
| **P3 / P4 文武逻辑** | 分镜设计 / 投喂封装（全题材通用） | `references/wenxi-wuxi-storyboard-logic.md`（文武三轨时钟、反派禁站桩、破障独立成镜、群像四步调度与动态运镜） |
| **法则全文** | 需要查阅法则 0~28 完整判据或 C 子码身份 | 技能根目录 `handbook-laws-detail.md` |
| **交付 · 打包** | 收尾交付 / 合并文档 / 判断「交几个文件」「哪些能进交付稿」 | `references/delivery-pitfalls.md`（件数上限 3、目标 2 件 · 正文只放资产＋分镜提示词 · 自包含五条 · 角色板格数与九宫格八字段 · 交付前五项验收） |
| **题材 · 玄幻大招** | R3 玄幻大招 / 法术特效 | `references/anime-ultimate-vfx-paradigm.md` |
| **题材 · 美学预设** | 选电影级视听美学预设（诗意/纪实/港派/赛博/水墨/国漫） | `references/audiovisual-aesthetic-presets.md` |
| **场景 · 布光** | 日景实拍 / 需防"棚拍假冷光" | `references/lighting-and-antifake.md` |
| **工具 · 工作流** | 用 ComfyUI / Canvas 工作流对接 | `references/comfyui-canvas-automation.md` |
| **工具 · 方言** | 用户点名方言配音（外挂资料） | `references/dialect-voice-control-dictionary.md` |
| **工具 · 安全合规** | 平台安全合规转译（强动作非血腥等） | `references/platform-safety-compliance-guide.md` |
| **项目打包** | 使用 JSON 事实源校验或同源导出时 | `references/project-bundle-contract.md`（先 `project_bundle.py validate`，再 export 到不存在的新目录） |
| **备查** | 超复杂群像 / 多区调度时取法（默认不用） | `references/spatial-reference-system-V3.md` |
| **子技能 · P1** | 来源登记 / 全剧开发圣经与人物锚卡 / 分集规划与场次过渡 | `sd-script-engine/references/source-registration.md` / `sd-script-engine/references/story-bible-and-ip.md` / `sd-script-engine/references/episode-planning.md` |
| **子技能 · P2** | 三清单提取规程 / 场景跨集连续性与人群调度 | `sd-asset-engine/references/three-list-extraction.md` / `sd-asset-engine/references/continuity-and-crowd.md` |
| **子技能 · P3 R1 按需** | 多人战（1vN·三拍轮转）/ 真实搏击技术 / 组合连招 / 19 门传统武学流派 | `sd-real-engine/references/multi-opponent-rules.md` / `sd-real-engine/references/real-fight-techniques.md` / `sd-real-engine/references/technique-combo-library.md` / `sd-real-engine/references/martial-styles-extended.md` |
| **子技能 · P3 R3 按需** | 神魔近身缠斗 / 史诗战场群战协议 / 法宝招式库 / 法宝双轨物理参数库 / 角色场景预设 | `sd-xuanhuan-engine/references/close-quarters-engine.md` / `sd-xuanhuan-engine/references/epic-battlefield-protocols.md` / `sd-xuanhuan-engine/references/arsenal-moves-library.md` / `sd-xuanhuan-engine/references/arsenal-parameter-library.md` / `sd-xuanhuan-engine/references/character-scene-presets.md` |
| **子技能 · P3 R2 按需** | 具名招式库 / 法术体系 / 终极法阵库 / 角色场景预设 / 27 标杆案例句法语料 / 双引擎适配 / 战场速查卡 | `sd-combat-engine/references/moves-library.md` / `sd-combat-engine/references/spell-system.md` / `sd-combat-engine/references/ultimate-array-library.md` / `sd-combat-engine/references/presets-library.md` / `sd-combat-engine/references/syntax-corpus.md` / `sd-combat-engine/references/seedance-dual-engine.md` / `sd-combat-engine/references/combat-cheatsheet.md` |
| **子技能 · P4 投喂扩展** | 工程语言清洗 / 多段连续性策略 | `sd-feed-engine/references/engineering-language-cleanup.md` / `sd-feed-engine/references/segment-continuity-strategy.md` |
| **子技能 · P5 质检扩展** | 剪辑转场与分段门 / 声音设计模板 / 后期音乐与 BGM Cue Sheet / 规则分类与放行裁决 / 阶段验收总表 | `sd-qc-engine/references/editing-transition-gate.md` / `sd-qc-engine/references/sound-design-template.md` / `sd-qc-engine/references/post-music-sound-design.md` / `sd-qc-engine/references/rule-taxonomy-and-verdict.md` / `sd-qc-engine/references/stage-acceptance-table.md` |
| **子技能 · P3 其余** | R1 其余 / R3 其余 / R2 其余 | `sd-real-engine/references/r1-combat-core.md` / `sd-real-engine/references/kinetic-chain-11.md` / `sd-real-engine/references/defense-evasion-rules.md` / `sd-real-engine/references/impact-physics.md` / `sd-real-engine/references/camera-action-specs.md` / `sd-real-engine/references/render-adapters.md`；`sd-xuanhuan-engine/references/core-combat-laws.md` / `sd-xuanhuan-engine/references/camera-specs-15modes.md` / `sd-xuanhuan-engine/references/xuanhuan-elements-vfx.md` / `sd-xuanhuan-engine/references/grand-scale-domains.md`；`sd-combat-engine/references/combat-iron-laws.md` / `sd-combat-engine/references/combat-construction.md` / `sd-combat-engine/references/eight-sentence-masters.md` / `sd-combat-engine/references/vfx-rendering-mandate.md` / `sd-combat-engine/references/impact-frame-and-banlist.md` / `sd-combat-engine/references/combat-rhythm-and-load-guardrails.md` |
| `spatial-blocking-ironlaws.md` | P2.5/P3 调度与文戏分镜（多区块/多人/轴线/视线） | 动态机位四重推导法、背景斜切墙角透视、镜头×视线二元统一模型（左右脸解剖一致）与三区块背景互斥 |
| `prop-grip-lock.md` | P3/P4 含承重/手持关键道具（手机/酒杯/兵器/眼镜等） | 道具持握五要素、迁移三律与防漂移/双眼镜锁 |

### 子技能路由表

| 场景信号 | 路由到 | 权威边界 |
|---|---|---|
| 情境映射、这场戏用什么机位、情绪锚点、节拍表、构图雷区、正面居中能不能用 | **sd-decision-engine**（L1） | 选型依据权威在子技能；机位规格写法以总控 `camera-specs-15rules.md` 为准 |
| **对标爆款 / 扒一下 / 采风 / 找资料 / 题材调研 / 热点** | **sd-recon-engine** | 素材来源锁权威在总控 §〇·1；本引擎**只交付《对标情报卡》**，不做打分/门槛/聚簇/台账/定时抓取 |
| 小说网文改编、IP 开发、开发圣经、分集规划、剧本圆桌、台词诊断 | **sd-script-engine**（L2） | 总控五阶门控与台词七维继续有效，六阶段链是其上游扩展 |
| **方言配音**：粤语口音、东北味、四川话、上海话 | **总控 `dialect-voice-control-dictionary.md`**（L0 · 外挂参考） | 非规则域——不进权威归属表、不设门禁；只服务「语气位」的音质维 |
| 资产三清单、五宫格场景图、人物立绘、道具图、场景连续性、人群调度 | **sd-asset-engine**（L2） | 「图N」编号与 Asset-First 原则权威在 `asset-first-pipeline.md` |
| **素材形态**：我的图在哪、要不要图号、接线单、没有参考图怎么办 | **总控 `references/asset-delivery-modes.md`** | 本域权威在总控；编号与外观要素归 `asset-spatial-ledger.md`；投喂槽位写法归 sd-feed-engine |
| **场面调度**：人物怎么站怎么走、权力关系、群戏组织、一镜到底还是切镜、**站位老是对不上** | **总控 `references/blocking-direction.md`** | 本域权威在总控；「怎么写进投喂词」仍归 `asset-spatial-ledger.md` §三 + `model-adapters.md` §5.0 |
| 文戏/日常戏文字分镜、机位设计、表演指导、镜头衔接、运镜衔接 | **sd-storyboard-engine**（L2） | 短剧视感机位权威在子技能；投喂封装走 sd-feed-engine |
| **故事板**：故事板图、分镜图、面板链、关键帧计划；**SHOT_TEXT 卡**：线稿卡、预演卡、走位平面图 | **sd-storyboard-engine**（L2 · 产出） | **唯一权威 = `storyboard-sheet-template.md`**；与五宫格场景图（纯场景无人）**不得互替** |
| **预演故事板**（P4.5 · 交付标配 · 默认必出）：附个预演故事板、先看看这段戏长什么样、给甲方看 | **sd-storyboard-engine**（L2 · 交付附件） | **唯一权威 = `p45-previs-storyboard.md`**；⛔ 只出提示词不出图；产物 = 独立 md，不入册不占槽。**它是沟通资料，P3 故事板图是生产资料，禁互相替代** |
| 打戏/武打/战斗场面/大招（通用·武侠物理）、摄影机行为锁、战场群战 | **sd-combat-engine**（L2） | 八类自然句与铁律体系权威在子技能；**R1~R3 定档表与大招终结技体系权威在 `tier-and-finisher-system.md`** |
| 玄幻打斗/仙侠斗法/法术对轰/万剑归宗/剑阵/法相/神魔大战 | **sd-xuanhuan-engine**（L2） | **R3 完整规则库权威在子技能**（总控轻量速查入口已删除） |
| 真人打斗/写实格斗/警匪追逐/悬疑暗杀/喜剧打斗/多人战斗 | **sd-real-engine**（L2） | **R1 完整规则库权威在子技能**（总控 R1 references 已删除） |
| 转 Seedance 提示词、投喂、提示词包、素材映射、多段衔接、字数超限 | **sd-feed-engine**（L3） | 七段式字段写法权威在总控 `model-adapters.md`；子技能只管 A/B/C 模式与投喂层闸门（独有七类） |
| 连续性台账、剪辑转场分段、声音设计、配 BGM、机检执行 | **sd-qc-engine**（L3） | P0~P2 门禁权威在 `quality-gate-review.md`；`validate_prompt.py` 在总控 `scripts/` |
### 套装共享契约（子技能已内置）

> 13 条契约的**权威文件**列在各条内。子技能引用不复述细则——**复述即三套口径**。

1. 锁系统（〇·1/A/B/D/I）**只在总控〇节定义**，子技能引用不重复；
2. 七段式唯一权威 = 总控 `model-adapters.md` §5；子技能禁另立格式；
3. 资产编号「图N」/《资产图册》/《剧组产出册》口径统一走总控；**禁用外部包英文编号前缀（CH/SC/PR/ST/NP）**；
4. 出稿机检 `validate_prompt.py`（C1~C26＋增量主码 C27~C41 / `--plugin` / `--c23` / `--combat`）位于总控 `scripts/`，FAIL 清零才交付；
5. 时间轴整数秒口径；Seedance 2.6 / 2.5 / 2.0 语法彻底分开禁混写；
6. 决策层《情绪锚点表》是分镜层输入依据，其 80% 核心组合为锁死项；
7. **投喂层闸门不是"另一套质检"**（P14 判据级去重）：闸门只管 C 系没有的七类（节奏档位/台词时长/段级字数/交接话术/图号上限/图号越库/素材形态），其余判据一律由 C 系机检唯一实现；出稿**只跑一次** `gate_check.py`（内部自动拉取 C 系结果），不再两套工具各查一遍；
8. **台词承接**：分镜层默认**全量承接**上游台词，需精简必须出清单并经用户确认；投喂层须跑台词完整性对照——**任一层都不得静默删台词**；
9. **素材来源**：〇·1 由用户锁定，采集规程权威在 `sd-recon-engine/`；《对标情报卡》是**来源**不是**设定依据**——进剧本层须保留 T1/T1.5/T2 分级，**禁把 T2 讨论升格为事实**；轻量版边界不得自行扩张（打分/门槛/聚簇/台账/定时抓取均不在本版）;
10. **场面调度与站位分两层**：导演决策层（怎么站、权力怎么用空间说、何时切镜）→ `blocking-direction.md`；投喂执行层（怎么写进提示词）→ `asset-spatial-ledger.md` §三 + `model-adapters.md` §5.0。**图写在导演稿里，字写在投喂词里**——投喂词仍禁任何形式的图（ASCII 草图/坐标表/俯视图/初始图+位移链）。下游只读继承，不得另起一套逻辑；
11. **故事板图 ≠ 五宫格场景图 ≠ HTML 分镜看板 ≠ 15 格动作 PREVIS ≠ SHOT_TEXT 分镜线稿卡**——五者互不替代（对照表见 `storyboard-sheet-template.md` §〇 §11.1）。故事板图**每段一张**，格数由动作复杂度决定（禁机械凑九宫格）；版式默认文戏 2×2 ≥4 格 / 打戏 2×3 ≥6 格；出口帧 = 下段入口帧；必出 `CLEAN_GRID` 无文字版；面板边界 ≠ 剪辑点；**逐格必须落进投喂镜行**。SHOT_TEXT 卡是**给人看的预演件**，不进投喂、不入册、不占素材槽；
12. **素材形态**：**本包不持有图**——图由用户在外部平台生成并持有。三档 **M0 纯提示词 / M1 编号占位（默认）/ M2 已入库**，**每次交付首行必须声明**。**四铁律**：不索要图片 · 不因缺图阻塞任何阶段 · 不写不存在的图号、不声称已核验而实际未核验 · 每次声明形态。门禁 1~5 按形态改判（改判表见 `references/asset-delivery-modes.md` §二）；门禁 6（改动后复验）不受形态影响。**A0~A3（A 轴）与 M 轴正交，按用户实际条件判定，不取最高档**；
13. **外挂参考资料**：`references/dialect-voice-control-dictionary.md`（全国 50 套方言 AI 配音控制词典）**非规则域**——不进权威归属表、不设前置门禁、不参与机检，只在加方言听感时按需查表；方言听感作为**语气四维中「音质」维**叠加，不新增字段/段。
### 极速直出模式的套装编排

> **前置：两档运行模式（先分清，再执行——治"严格锁 vs 极速直出"的口径冲突）**
>
> | 模式 | 触发 | 〇·1 素材来源 | A 模型 | B 画幅 | D 段缝 |
> |---|---|---|---|---|---|
> | **严格模式**（默认） | 普通需求 | **必须用户指定**，未指定 = 停下询问 | **必须用户指定**，未指定 = 停下询问 | **必须用户指定**，未指定 = 停下询问 | 多段任务必问 |
> | **极速模式** | 用户说 `跳过确认，直接出整集` | 允许按需求**软推断**（交付首行写明推断结果） | **仍必须用户指定／确认——不推断、不默认** | **仍必须用户指定／确认——不推断、不默认** | 多段任务必问 |
>
> **为什么只有素材来源可软推断**：它只决定"从哪起手"，推错可回退；而 **A 模型 / B 画幅是决定下游产物格式的技术锁**（提示词语法、参考图能力、API `aspect_ratio` 回填），推错 = 整包产物作废；（ℹ️ 原 C·交付形态前置锁已取消，统一输出 `.md` 主档并在 P4 结尾二选一进迷你工作台或纯 MD）。若需求里确无 A/B 信息，**极速模式仍须停下来问**——"跳过确认"只跳过过程确认，**不跳过锁**。
>
> **口径优先级**：本表是开工锁的明文例外，例外范围仅限〇·1——〇·1 之外的任何"默认"仍然禁止。本地执行仍守确认分关，极速直出不跳过文案/资产/视频各关确认。

`跳过确认，直接出整集` 时按管线顺序执行，**每阶段仍必须按上方【强制读取清单】显式读取对应子技能文件**（"跳过确认"只跳过向用户提问，不跳过读规则、也不跳过 A/B 锁）：**〇·1 定素材来源**（需求里出现"对标 / 参考某部剧 / 最近什么火"→ ③/④ 并加读 `sd-recon-engine`、先出《对标情报卡》；给的是小说/原著 → ②；否则 → ①；**素材来源推断结果须在交付首行说明**）→ **A/B 锁仍须用户指定或确认**（需求未含模型或画幅信息 → 停下询问，**不得推断、不得默认**）→ ⓪ 读 sd-decision-engine → 出情绪锚点表 → ① 读 sd-script-engine 六阶段编剧链（可跳过：已有剧本时）→ **素材形态默认 M1**（用户没提图：出图号 + **《素材接线单》**；说"没有图/不要图号"→ 降 M0 改文字锁；说"图出好了"→ 升 M2；**形态须在交付首行声明**，见 `asset-delivery-modes.md`）→ ② 读 sd-asset-engine → 三清单+**按形态产出**（M0 外观档案复述块 / **M1 出图提示词+编号+接线单** / M2 分批出图；九宫格按模板字段写全；**核心场景另交坐标系与 SET_STATE 状态变体登记**，见 `asset-spatial-ledger.md` §四）→ **②′ 调度环：读总控 `blocking-direction.md` → 建场景坐标系与文字平面图 → 摆人物初始位 → 逐拍走节拍闭环 → 定权力几何 → 记道具账 → 选唯一镜头策略模式**→ ③ 文戏读 sd-storyboard-engine；**同段若含群像（调度环已标 `群像：A/B`）必加读 `short-drama-director/references/crowd-behavior-direction.md`**——画面里每个可见的人必须派到一件自己的事，`（在场）` 一律升级为 `（在场·事务：）`、站位声明四要素升五要素（机检 C40 只查开（A/B）门，C 类段只查一句「无其他人物」声明）；打戏按档分流——通用武侠读 sd-combat-engine / R3 玄幻读 sd-xuanhuan-engine / R1 真人写实读 sd-real-engine → **③′ 图形化环：读 `sd-storyboard-engine/references/storyboard-sheet-template.md` → 每段一张故事板图（动作相位七态拆格；文戏默认 2×2 四宫格 ≥4 格 / 打戏默认 2×3 六宫格 ≥6 格）→ 出 CLEAN_GRID 无文字版**（跨 2 镜以上叙事段/打戏段/重场戏必出）；**另读 `sd-storyboard-engine/references/plot-deduction-grid.md` 按条件必出规则出场次剧情分镜格**；**两件都逐段/逐场写进 P3 图形化交付清单，不出须写「⛔豁免 + 理由」，禁静默跳过** → ④ 读 sd-feed-engine → 过投喂层闸门并封装 → ⑤ 读 sd-qc-engine → 台账+机检 → ⑥ 总控看板输出。

### 打戏三档分流判定（先定档再路由）

| 档位 | 触发信号 | 路由 |
|---|---|---|
| **通用武侠物理** | 古装武侠、刀剑对决、江湖门派、体术肉搏（无超自然特效） | `sd-combat-engine` |
| **R3 玄幻仙侠** | 仙侠修真、法术对轰、剑阵法阵、法相显圣、灵力灵气、法宝飞剑、神魔大战 | `sd-xuanhuan-engine` |
| **R1 真人写实** | 现代格斗、警匪追逐、悬疑暗杀、喜剧打斗、儿童向、群战多人 | `sd-real-engine` |

> 混合题材（都市玄幻爆发）先按 R1 写实出日常段，爆发瞬间切 `sd-xuanhuan-engine` 的修仙版双轨；档位切换写清触发点（灵气收敛/光芒熄灭 → 回落写实）。

> ⚠️ **打戏让行条款（用户裁定 · 优先于 C21/C22）**：**打戏档（R1/R2/R3）的打斗领域规则以打戏引擎本档规则库为准**——`sd-xuanhuan-engine`（R3 完整 9 份库）/ `sd-real-engine`（R1 完整 11 份库）/ `sd-combat-engine`（通用 + 铁律全表）。总控级 **C21/C22 与跨引擎两组护栏为 WARN 参考，不是一票否决**；**R1 枪战/狙击/暗杀/追车/儿童向/多人轮转**、**R3 大场面档（万剑归宗/剑阵/法阵/法相/巨兽/对军清场）与术法对轰·远程档**、**群战乱斗** 按豁免表放行——豁免表唯一权威 = `sd-combat-engine/references/combat-rhythm-and-load-guardrails.md` §七（+ `combat-intensity-guardrails.md` §六）。**保底不放行**：不得整场零位移零接触无收束、相邻区间机位不得连排 ≥3 段相同。⛔ **禁止为消除 C21/C22 告警而把打戏改呆**（拆招式序列 / 近景对招拉远景 / 每镜硬塞慢动作 / 大场面写成一镜一动作）。豁免理由写进《改动复验报告》。**另：几段式分段、段末定格、【接续状态】废止——用户已明示不影响打斗成片效果，不作为打戏改稿依据。**

---

