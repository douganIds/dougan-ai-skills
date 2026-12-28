# 版本历史全文存档（CHANGELOG Full History）

> 本文件是 v7.40–v7.52 每版完整四段式条目的逐字存档。条目为当时的原文，其中已被后续版本取代的说法以 CHANGELOG.md 的「现行治理规则」为准。
> 日常查版本先读同目录 CHANGELOG.md（现行状态 + 版本索引）；需要某版的完整四段式原文、逐条 bug 清单或验证数字时再打开本文件。v7.39 及以前的条目在 CHANGELOG-archive-early.md。
> 新增版本的完整四段式条目追加到本文件对应版本位置（新版在最前）。

---

# 版本历史（CHANGELOG）

> **v7.40 起版本历史唯一真源**（SKILL.md 不再内嵌版本历史，主文件只留一行指针）。
> 版本日志四段式约定：每版分「更新 / 修复 / 降级删除 / 验证证据」四段（2026-09-30 用户裁定）。

## v7.52（2026-10-26）：场景连续性与章节任务卡升级版

### 更新

- 新增 `tools/chapter_brief.py`：依据已落盘正文、上一章回顾、章纲、卷纲、场景纲和 mind 档案生成带来源哈希的章节任务卡；缺字段时标记 `needs_input`，不替模型臆造事实。
- 新增 `tools/scene_continuity.py`：检查场景锚点字段、连续场景的地点/时间/视角切换、在场人物、死亡角色和同一时间的跨地点出场。
- 初始化模板补充场景进入原因、承接事件、在场人物和下一场过渡字段；上下文包和章节交付 Gate 接入任务卡与场景连续性结果。
- 新增全面审查报告、升级架构、完整章节写作提示词和 15 项验证矩阵，明确脚本能力与 AI/人工语义判断的边界。

### 修复

- 修复写前流程只有散落手册约束、没有可追溯章节任务卡的问题。
- 修复场景纲无法表达“为什么进入、承接什么、谁在场、如何转场”的结构缺口。
- 修复章节交付 Gate 只检查章节后状态、未检查写前场景锚点的问题。

### 降级删除

- 不新增第 31 项章节质量硬卡；场景工具只对缺失锚点和明确机械矛盾给出失败，人物动机、幽默自然度和因果解释继续交 AI/人工语义审校。

### 验证证据

- 新增 15 项场景/记忆连续性回归，连同既有测试共 315 项通过。
- `lint_skill.py`、`check_refs.py`、`doctor.py --runtime-smoke --package-smoke` 和 `eval_skill.py --json` 通过；完整结果以本轮交付报告为准。
- 未执行 SkillHub 上传或外部 AI 检测；发布 tag 与同号 dist 包仍按正式发布流程单独确认。

---

## v7.51（2026-10-25）：分卷结构与番茄长篇流程版

### 更新

- 初始化项目新增 `volume_required` 元数据、卷纲字段和章节目录卷号列；`tools/gen_index.py` 按卷纲起止章范围推断卷号，并保留旧表兼容。
- 长篇写作手册新增番茄分卷硬线：写章前定位当前卷，卷界完成回顾与下一卷钩子后再切换。

### 修复

- 修复长篇章节目录无法稳定记录卷归属的结构缺口；旧项目仍可读旧表，新增卷号字段不覆盖已有值。

### 降级删除

- 无。

### 验证证据

- 分卷回归 2 项通过；既有目录合并回归通过；`lint_skill.py`、`check_refs.py`、`doctor.py --runtime-smoke` 通过。

---

## v7.50（2026-10-25）：同类小说研究与原创性护栏版

### 更新

- **同类小说研究（新增）**：加入 `tools/similar_novels.py`，按题材从 TTNovels 选最多 3 本不同作者的公开作品，读取分类、详情元数据、简介短摘和章节标题，生成 `研究/同类小说研究.md/json` 结构卡；24 小时缓存，写章上下文包可按项目配置自动刷新。
- **原创性护栏（新增）**：研究报告固定“只提炼结构功能”的约束，可用 `--check-draft` 检测连续 12 字原句和高重合片段风险，并给出替换人物目标、场景机制、代价与转折顺序的改写提示。
- **项目接入**：`init_project.py` 生成 `研究/同类小说配置.json`（默认关闭联网）；`context_pack.py` 在 `enabled=true` 且 `allow_network=true` 时自动刷新研究缓存并以低权重纳入上下文。
- **视角约束**：写作默认第三人称、单主角限知；用户明确需要时才在场景边界少量切换角色视角，研究卡不会把参考作品的多视角写法自动带入新书。

### 修复

- 修复研究报告对站点 SEO 元描述的重复：优先使用结构化数据简介并去除书名/作者前缀；章节目录过滤“查看全部章节”导航项。
- 无外部缺陷上报；本版为功能与治理维护轮。

### 降级删除

- **明确不接正文抓取**：不下载、不保存、不输出同类作品章节正文；只保留公开元数据、简介短摘和章节标题，避免把研究功能变成原文复刻通路。

### 验证证据

- 新增 4 项离线回归：HTML 解析、三本选择与缓存、结构卡、原创性重合提示；相关回归与既有项目初始化/上下文/规模测试全绿。
- 真机实测 TTNovels：悬疑题材成功选出 3 本不同作者作品，生成结构卡和来源链接；`doctor --runtime-smoke` 41/41、`lint_skill.py`、`check_refs.py`、`release_check.py` 通过（版本 tag 仍由发布流程单独处理）。

---

## v7.49（2026-10-21）：三项目对标集成版

### 更新

- **事实台账（新增，RB-032/033/034）**：新增档案 `mind/事实台账.md` 与工具 `tools/fact_ledger.py`。对标 chinese-novelist-skill「设定与事实词典」与 AI_NovelGenerator `entity_state_history`，落地三条纪律——**先登记后写**（位置化事实：book_start / volume_start / chapter_before:N / chapter_after:N / unknown）、**到期必兑**（`FACT_DUE_UNPAID`）、**数字事实优先登记**（`FACT_DIGIT_UNREGISTERED`）。台账自动生成骨架（`init_project.py`）、自动进入上下文包（`context_pack.py`）、并入项目健康汇总（`project_health.py`）；核验工具**只读**，不替作者决定剧情。同步新增手册 `references/事实台账.md`。
- **证据引文不可篡改校验（RB-035）**：对标 AI_NovelGenerator `CHAPTER_CHECK_QUOTE_MISMATCH`。语义审校的 `evidence` 由纯字符串升级为 `{text, quote, offset}` 对象形态，`chapter_readiness.py` 服务端按字符偏移逐字比对正文（`正文[offset:offset+len(quote)] == quote`），引文对不上即判 Gate 失败——**AI 编造的"原文摘录"不再能糊过交付门**。新增 `review_skeleton.py --find-quote` 反查引文偏移，避免手工数位置。schema 同步扩展（`schemas/chapter_semantic_review.schema.json`），旧字符串形态向后兼容。
- **伏笔到期三层提醒（RB-036）**：对标 MuMuAINovel 三层提醒。`continuity_check.py` 新增**必须回收**（`FORESHADOW_DUE`）、**已超期**（`FORESHADOW_OVERDUE`，high 级）、**近期待回收**（`FORESHADOW_DUE_SOON`）三级判定，已回收/已废弃伏笔不参与提醒（避免对已兑现的伏笔催债）；伏笔状态白名单扩展「部分回收」。
- **量化 AI 味指标（RB-037）**：对标 chinese-novelist-skill 量化硬指标，接入**单章可机械判定**的两项——「不是A是B」≤2 处/章、单一意象 ≤1 次/千字。意象识别覆盖"比喻词领起"与"意象词直接作主语"两类写法。
- **常量与治理同步**：`tools/config.py` 新增 12 个常量（事实台账/伏笔提醒/量化 AI 味/期待线阈值），全部纳入 `lint_skill.py` 漂移守护；`references/常量表.md` 新增「十四、事实台账与量化 AI 味指标」章节；`references/规则台账.md` 新增 RB-032~RB-038 七条；`references/开源融合.md` 新增「七、三项目对标与差距分析」章节；`references/事实台账.md` 新建手册；`references/目录结构.md` 与 `references/版本台账.md` 同步登记。
- **分发封装同步**：MCP Server 与 Dify 插件的只读白名单（双侧共享集合）新增 `fact_ledger.py`。

### 修复

- **期待线悬空检查现网崩溃（P0）**：`continuity_check.py` 引用了 `EXPECTATION_STALE_CHAPTERS`，但该常量自 v7.40 引入期待线台账起**只写了引用点、从未在 `config.py` 定义**——项目 `mind/期待线.md` 一旦含「活跃」状态条目，即抛 `NameError` 崩溃，整条连续性检查链（含 `chapter_readiness.py` 工程 Gate 与 `project_health.py` 汇总）全部中断。本地已复现确认，v7.49 将常量提到 `config.py` 作为真源，纳入 lint 漂移守护，并补 `RB-038` 登记。
- **事实台账位置参数解析**：`chapter_before:12` 这类带章号的位置写法首版被误判为非法位置，已改为「位置基名 + 可选参数」解析，并区分「`unknown` 的参数即未知原因」与「`chapter_before/after` 缺章号参数」两种不同告警。
- **数字事实阈值口径**：`FACT_LEDGER_MAX_PER_CHAPTER` 首版按全书累计次数统计，长篇跨章重复会被误报；现按章节隔离计数，并在报告统计单章峰值。
- **发布元数据漂移**：MCP Registry `server.json`、英文 README、PyPI 构建示例与更新器独立回退版本曾停留在 v7.46；现统一纳入改版点位与 lint/回归守护。
- **分发构建编码**：PyPI wheel 与 Dify 打包器在中文 Windows 的 cp936 终端打印 ✓/✅ 会抛 `UnicodeEncodeError`；现统一重配置 UTF-8 输出。

### 降级删除

- **无能力移除**。30 项校验的分级（脚本硬卡 13 + AI 语义 17）保持不变——本轮新增能力全部是既有校验项的取证与定位补充，**不新增第 31 项校验**，也**不新增任何硬卡**。
- **明确不接**：「标志小动作 ≤8 次/全书」「格言式收尾 ≤3 次/全书」两项 chinese-novelist-skill 全书级口径，本轮不落地——与本技能既有「四、伏笔与回收」「三A、剧情推进力」口径重叠面大，且跨章统计无既有载体。理由记入《常量表·十四》与《开源融合·七》。
- **明确不接**：MuMuAINovel 的向量检索（RAG）——与本技能「纯标准库零第三方依赖」硬约束冲突，`memory_search.py` 保持关键词检索。
- **降级为不落地**：提示注入防护、13 式钩子分类、Agent 并行写作模式——原因与判定条件记入《开源融合·七·7.2》。

### 验证证据

- **回归 292 项全绿**（v7.48 的 251 项 + 本轮新增事实台账与治理回归）。
- 治理三门全绿：`lint_skill.py` 通过、`check_refs.py` 无悬空引用（411 处）、`doctor.py` 通过——目录树登记 **93/93 全部一致**，冒烟清单 `RUNTIME_TOOLS` **40 项与 `tools/*.py` 全量对齐**（豁免 1 个纯模块 `config.py`）。
- 真机实测：`fact_ledger.py` 对「到期第3章、当前第5章仍待回收」正确报 `FACT_DUE_UNPAID`；位置参数校验与 `unknown` 原因枚举逐项正确；台账只读性有专项断言（跑完检查后文件字节不变）。
- **核心安全断言实测**：向语义审校记录注入正文中不存在的引文「林舟掏出了三两黄金」→ `chapter_readiness.py` 判定 `REVISE` 并报「引文与正文不符」；同一记录换成正文逐字一致的引文 → `PASS`。
- 伏笔三层提醒实测：超期条目报 `FORESHADOW_OVERDUE`（high），已回收条目不误报。
- 兼容性：两处既有测试随 API 演进同步更新（`test_v744_slim` 的 evidence 对象形态、`test_v732_open_source_gap` 的 `file_count` 20→21）。

---

## v7.48（2026-10-21）：可视化面板升级版

### 更新

- `tools/visualize.py` 由「九分区看板」升级为「十分区驾驶舱」，新增**写作分析**分区：写作热力日历（27 周 × 7 天，按日聚合章数与字数）、月度产出柱图、质量矩阵散点（字数 × 朱雀分，标注 2000 字下限与 80/90 分线）、节奏结构占比、主要人物出场频次（含「缺 N 章」缺席提示）、AI 味指数走势（0-10，4/6 双警戒线）
- 总览重做为 6 张 KPI 卡（章节 / 总字数 / 朱雀均分与覆盖率 / 伏笔三态 / 距上次更新 / 低于 80 分章）+ 统一「待处理」预警箱：节奏预警、沉睡伏笔（埋设 ≥30 章未回收）、不足 2000 字、断更 ≥7 天、检测缺口、日期缺失一次列全，超 7 条折叠为「见对应分区」
- 伏笔页新增健康环（已回收 / 推进中 / 未埋 + 回收率）与**埋设跨度条**（左圆点埋设章、右圆点预计或实际回收章，超出当前进度用虚线），沉睡伏笔单独预警
- 检测页新增覆盖 / 危险 / 均分 KPI 与逐章检测明细表（章号 / 字数 / 朱雀分 / AI% / 墨尺 / 结论），默认展示最近 150 章
- 交互升级：**Ctrl/⌘+K 命令面板**（章号、章节名、分区名模糊跳转，↑↓ 选择 + 回车）、深浅主题切换（localStorage 记忆，`?theme=dark` 可固定观感，与阅读器纸张 / 夜间主题相互独立）、顶栏面包屑与全书字数进度
- 数据层新增只读派生统计 `derive()` 与容错解析 `_as_date` / `_first_int`：日期认 `2026-09-22`、`2026/9/22`、`2026年9月22日`；伏笔埋设章认 `第12章` / `12` / `12-15`。全部图表为手写 SVG，零外部依赖、单文件离线可用

### 修复

- 断更天数在章节日期为未来（预排期或手误）时算出**负数**：现钳到 0，当天显示「今天」
- 字数分布柱图固定上限 3200，全书写短章时整图只剩底部一条：改为按数据自适应（下限 2200），2000 / 3600 参考线随之上移
- 朱雀走势纵轴固定 0-100，分数常年 85+ 的书被压成一条直线：改为按数据自适应（最低分 -10 起），参考线超范围自动不画；超 160 个数据点按桶取均值，千章不再糊成实心带
- 月度柱图仅两三个月数据时柱子撑到 250px：加 110px 上限
- 命令面板原先把「字数 / 类型」也纳入匹配（搜「9」命中 1092 字的任意章）：收窄为章号 + 章节名 + 分区名

### 降级删除

- 总览移除旧 `.stat` 统计块与单卡「节奏预警」，统一并入 KPI + 预警箱（同一信息不再两处重复）

### 验证证据

- 回归：`tools/run_tests.py` 251 测试全绿（既有 visualize 契约 `scan_decisions` / `rhythm_warnings` / `apply_template` / `scan_scores` / `skill_version` / 阅读进度键 均未改动）
- 边界实跑：空项目（0 章 0 档案）、仅档案无书稿、单章、300 章（收集 + 生成 1.84s / 0.6MB）四种画像均正常生成，无裸崩、空态齐全
- 渲染验证：Edge headless 实截总览 / 写作分析 / 章节快照 / 伏笔 / 检测报告 / 阅读页 / 深色总览 / 命令面板 / 空项目共 9 张，`node --check` 通过生成脚本语法
- 自检：doctor（目录树 91/91、版本真源 v7.48）+ lint_skill + check_refs（398 处引用零悬空）全绿

---

## v7.47（2026-10-18）：代码审查修复与封装加固版

### 更新

- MCP/Dify 只读通道新增**参数黑名单**（`--out`/`--force`/`--encoding`/`--package-smoke` 一律拒绝）：白名单脚本经 `run_skill_tool` 透传即可任意路径写盘的漏洞收口；`export_assistant_txt`（默认即写盘）移出只读白名单
- MCP Server 未知工具名/缺必填参数按 MCP 规范返回 JSON-RPC `-32602`（此前返回 `isError`）；`full` 参数改 `is True` 严格判断；stdout 超 200KB 截断保护
- 修复编排器 `cycle` 子命令新增 `registered_auto_fixed` 登记：机械修复成果以 `auto_fixed` 状态写入审稿队列，二审对比与回归记忆自此覆盖机械修复
- `bump_version` 新增 `packaging/mcp/server.py` 的 `SERVER_VERSION` 登记点位，消除与 `config.SKILL_VERSION` 的手工漂移

### 修复

**P1（8 项，全部经实跑复现验证后修复）：**
- `packaging/mcp/server.py:309`：非对象 JSON 行（batch 数组/字符串/数字/null）`req.get` 抛 AttributeError 穿透主循环——**一行坏消息杀死整个 MCP Server**；现类型检查后安全跳过
- `packaging/mcp/server.py:299`：stdio 未 UTF-8 重配置——中文 Windows（cp936）下输出 `✓/✗`（GBK 码表外）即 `UnicodeEncodeError` 杀死 Server、中文路径输入变乱码；现入口统一 reconfigure
- `check_chapter.py:355`：回忆标记 `sum(count(w))` 子串双计数（`回忆`⊂`回忆起`）——单个回忆短语凑够 2 个标记触发禁开头⑤硬伤，误杀正常开篇；改 `RECALL_RE` 非重叠匹配
- `check_chapter.py:188/625`：标题识别三重失效（不认全角章号/「两」/「第 3 章」空格/markdown `#` 前缀）——第 13 项章节名校验与前 3 章开篇闸门对一整类文件静默跳过；统一 `CHAPTER_TITLE_RE` 口径（对齐 retention_check）
- `grep_consistency.py:77`：快照文件带头标题（`# 角色状态快照`）+字段行即 `KeyError` 裸崩——违背"退出码恒 0"文档语义且吞掉已算完的 D 类结果；改 `setdefault` 兜底
- `repair_orchestrator.py:83-84`：机械候选与审稿队列按裸 loc 混同去重——有问题的章几乎总在队列里（命中率近 100%），`apply-mechanical` 几乎永远空转，机械修复管线事实死亡；改机械候选独立去重，并显式实现 wont_fix 章跳过（原保护靠去重副作用）
- `repair_orchestrator.py:160`：`verify` 未传 `--no-write`——名为验证实则静默重写队列+round+1+全部 issue_id 换新，与 `chapter_readiness.py:113` 策略矛盾；用户标记中途跑一次 verify 即令全部标记对不上号
- `retention_check.py:32`：拟声词正则手写 `\uXXXX` 转义 8/10 写错（砰→砲、嗒→哔、喇→啦、呱→咔、嗤→嗡、唰→咚、咕嘟→咖嚓、轰隆→轰隅）——拟声词开场检测基本失效反误匹配；改汉字字面量

**P2（26 项精选）：**
- `bump_version.py:189-190`：verify 子进程缺 `encoding`——中文 Windows 普通 cmd 下 cp936 解码炸线程，真实校验信息全丢、成功路径假绿（已实测复现）；补 `encoding="utf-8", errors="replace"`
- `bump_version.py:216-217`：`--from` 无格式校验——`--from 7.4` 笔误使版本台账规则变裸子串替换，把 `v7.46` 静默改成 `v7.56` 落盘损坏；补 VERSION_RE 校验 + 台账规则改边界正则；`--to` 同版本直接拒绝
- `bump_version.py` 落盘改两阶段原子写（先算完零错误才写盘；单文件 tmp+`os.replace`+`.bak`）——消除混合版本状态与半截文件；读写均 `newline=""` 保留原行尾；SKIP_DIRS 补 packaging/assets/tests 对齐 doctor 豁免；difflib 头部判定修 markdown 水平线误排
- `full_review.py:73`：索引模式字典推导按章号去重——重复章号（复制章节忘改号）使"章节号重复"P0 检测静默失效且被覆盖文件整体漏审；改保留全部文件；索引/回退两模式口径统一（.md+.txt 合并、unrecognized 两路上报、同用 CHAPTER_FILE_RE）
- `full_review.py:300-301`：`issue_key` 含实时测量值——正文微小改动即改变 key，fixed 状态继承与回归检测静默失效；msg 数字归一化
- `full_review.py:389`：队列直写非原子无 .bak——写一半崩溃/并发致 round 重置、全态静默丢失；改原子写+.bak 并透传 repair_runner 的 meta 审计字段
- `full_review.py:366-372`：畸形队列（`"round": null`/issues 含非 dict）TypeError 裸崩；补结构校验与宽异常捕获
- `full_review.py` REPAIR_MAP 重复键（`("跨章","P2")` 后者静默覆盖前者）——ngram 换皮重复问题拿到伏笔沉睡的修复建议；加 tag 维度消除键冲突；ngram 相邻章定位改用真实上一章章号；resolved_log 总量封顶 500；删 scan_rhythm 死参数
- `update_skill.py`：`input()` EOFError、下载中断 `IncompleteRead` 均未捕获裸崩；补捕获与非交互环境提示；`replace_skill` 改同分区 rename 近原子交换（消除清空-复制间的进程死亡窗口）；`_safe_relative` 反斜杠规范化；备份目录秒级碰撞加后缀；UA 改从 config 读版本
- `check_chapter.py:195`：`SKIP_LINE_RE` 只剔单 `#`——`## 小节标题` 泄漏进正文参与字数/词频统计（可能把 1998 字顶过 2000 下限虚假通过）；改 `#{1,6}\s`
- `check_chapter.py:222`：`WAKE_OPEN_RE` 含「睡意」——"他压下心中的睡意"被判"睁开眼式开场"假阳性；删除该分支
- `check_chapter.py` P3 清理：COUNTABLE 排除 U+3000（首行缩进不再注水）、`re.split` maxsplit 关键字化（DeprecationWarning）、`most_common` 先过滤再取 Top8（白名单霸榜漏报）、白名单错字 `話说`→`话说`、chal 口径英文撇号不再判半角引号、短章句长方差实算
- `script_check.py`：裸「旁白：」死代码——落入 DIALOG 按对白计，旁白上限检查失效（实测占比虚高至 81.6%）；NARR 分支前置。场景头不重置 `tail_is_action` 致尾行告警误报；补重置。另修 HANZI 补 Ext A、场景头中文数字、空台词行 `(.*)`、空文件 exit 2、utf-8-sig、删死代码
- `fix_said_tags.py`：`--walls` 只切一刀不复测（396 字段落切成 198+198 仍超硬卡线）——改循环拆分；段长改 COUNTABLE 口径（与文字墙硬卡一致）；BOM 往返保持（修复后 `ef bb bf` 不再静默消失）；glob.escape 转义目录名（`书稿[旧]` 不再静默 0 章）
- `doctor.py`：目录树真源外置后 fallback 退化——SKILL.md 只剩指针行，真源缺失时报"未登记 91 个文件"误报风暴；REQUIRED_FILES 补 `references/目录结构.md`+解析判空；fallback 读取补 errors；package_smoke excluded 对齐 TREE_EXCLUDED_PARTS；--runtime-smoke JSON 保留明细；版本真源改边界正则；parse_skill_tree 标题行约束；import check_refs 失败降级不裸崩
- `retention_check.py`：读取补 utf-8-sig（BOM 不再泄漏进正文）；目录输入 isfile 防护；COUNTABLE 排除 U+3000；SCENE_WORDS 错码（浞→江）
- `review_skeleton.py`：`--out` 越界且已存在时 `relative_to` ValueError 裸崩（同函数另一处反而有防护）；补安全 rel；`$schema` 按 out 深度计算；read_bytes 竞态捕获
- `grep_consistency.py` P3：CHAP_RE 补中文/空格章号口径对齐；D 类「未标注」不再当同一节奏类型；ITEM_SPLIT_RE 去「与/和」误伤物品名
- Dify 封装：`check_chapter.yaml` 删除非法 `zhihu` 选项（上线即坏）并补齐 6 平台预设；`int(idx)` 未捕获致非数字章号炸 500 改友好错误+≥1 校验；platform/quote 前置白名单；`skill_root` 死键凭据移除（填了不生效比没有更糟）；helper 临时目录改 rmtree 整树清理；路径解析优先级与 MCP 对齐（环境变量优先）；list_validators 验证磁盘存在性
- MCP/Dify 白名单双侧同步：19 项一致、无死键；`run_skill_tool` args 校验完备；参数注入面（list argv 无 shell）确认安全

### 降级删除

- MCP/Dify 只读白名单移除 `export_assistant_txt.py`（导出工具默认即写盘，与只读契约根本冲突；导出请走本地 CLI）
- Dify Provider 移除 `skill_root` 凭据项（死键：校验通过但完全不生效；自定义目录请用环境变量 NOVEL_SKILL_ROOT/NOVEL_SKILL_SCRIPTS）
- `check_chapter.py` COUNTABLE 不再计入 U+3000 全角空格（首行缩进注水），字数口径改为汉字+中文标点（不含全角空格）；SKILL.md「净字数」表述同步澄清
- chal 引号口径不再把 ASCII 撇号 `'` 判为半角直引号（中英混排 don't/it's 合法存在）

### 验证证据

- 回归：`tools/run_tests.py` 251 测试全绿（修复引发的 3 处签名/语义变化已同步适配测试：scan_rhythm 死参数、build_skeleton out 参数、wont_fix 显式保护）
- 实跑复现：回忆短语单标记不再触发禁开头⑤（`[✓] 禁开头8条 0 命中`）；快照带头标题不再 KeyError；MCP Server 承受 5 种畸形 JSON 行（batch 数组/字符串/数字/null/非 JSON）全部存活且未知工具规范返回 -32602
- 自检三件套：doctor（目录树登记 91/91、版本真源、冒烟清单）+ lint_skill + check_refs（398 处引用零悬空）全绿
- bump_version dry-run→apply：23 点位全命中零错误，自校验门禁如实拦下未填款的版本段落后放行

---

## v7.46（2026-10-16）：发布链打包契约对齐版

### 更新

- **发布包直接可被 SkillHub CLI 发布**：`build_market_zip.py` 在包内 `SKILL.md` 的 frontmatter 补出 SkillHub CLI 必需的驼峰字段 `slug` / `displayName`，并补 `summary` / `license`；此前包内只有下划线的 `name` / `display_name`，CLI 校验 `缺少 slug / displayName` 会直接拒绝。改后 `dist/*_skillhub.zip` 无需任何人工改动即可 `skillhub publish <zip>` 一条命令发布。
- **`verify_pack.py` 升级为可发布性门禁**：新增「无扩展名条目即拦截」与 `slug` / `displayName` / `license` 必需字段校验。

### 修复

- **发布包被 SkillHub 服务端拒收**：包内 `LICENSE` / `NOTICE` 是无扩展名文件，服务端以 `400 不允许的文件类型` 直接拒绝。`build_market_zip.py` 复制阶段改为跳过无扩展名文件，并打印跳过清单；许可证改由 frontmatter `license: Apache-2.0` 声明。
- **包内 `doctor.py` 自检误报**：`REQUIRED_FILES` 仍硬要求 `LICENSE` / `NOTICE`，与上一条冲突，导致 SkillHub 发布包解压后自检报「缺少：LICENSE, NOTICE / 需要修复」。已把二者移出必需清单（`TREE_EXCLUDED_FILES` 早已将其排除在目录树登记外，两者口径现已一致）。
- **`verify_pack.py` 与 SkillHub 契约冲突**：原 `required` 硬要求 `LICENSE` / `NOTICE`，与「服务端拒绝无扩展名文件」正面矛盾；已移除，并以新增的字段校验补回同等强度的门禁。

### 降级删除

- 发布包不再内嵌 `LICENSE` / `NOTICE` 两个无扩展名文件（许可证改由 frontmatter 声明）。仓库根目录仍保留二者，供源码分发与 GitHub 展示。

### 验证证据

- 构建：`build_market_zip.py` 全绿——97 文件（跳过无扩展名 `LICENSE` / `NOTICE`）、包内 `doctor/lint/check_refs/eval` 四脚本全部 `exit=0`、最终 ZIP 校验通过（0.43MB / 上限 3MB）。
- 全量回归：`tools/run_tests.py` **251 项 OK**（改动 `doctor.py` 必需文件清单后无回归）。
- 发布链实证：`skills_store_cli.py publish dist/网络小说创作技能_v7.46.0_skillhub.zip --dry-run` → `✓ Dry-run passed: web-novel-writing@7.46.0`。

---

## v7.45（2026-10-12）：超长篇规模化版

### 更新

- **章节索引与增量扫描 `tools/chapter_index.py`**（超长篇地基）：元数据（章号 / 标题 / 字数 / sha256）落盘到 `mind/.index/chapters.json`，以 `(mtime_ns, size)` 为失效判据——未变更的章节复用缓存，只有改过的才重新读盘。三条纪律：索引是缓存不是事实（删掉自动重建、结果一致）；不缓存正文（避免与 `书稿/` 双写）；变更判据用 mtime+size 而非每次重算 sha256（否则等于重新读盘，失去增量意义）。CLI 支持 `--rebuild` / `--json` / `--stats`。
- `context_pack.py` 的章号定位改为**先查索引（O(1)）再回退全目录匹配**。原实现每找一章就 glob 一次 `书稿/`，取最近 N 章就是 N 次全目录扫描，千章规模下是 stat 风暴。
- `full_review.py` 的章节清单改为走索引增量；索引不可用时自动回退原全量扫描路径。
- **上下文预算控制器**：新增总预算闸门 `DEFAULT_CONTEXT_MAX_TOTAL=24000`，按角色权重（`current-chapter` 3.0 > canonical/current-review/recent-chapter 1.0 > recent-review 0.5）把总量切成各角色单文件上限，再受 `--max-chars` 硬顶约束；当前章有 25% 保底（`DEFAULT_CONTEXT_CURRENT_FLOOR_RATIO`），预算再紧也不会把正在写的这一章挤没。报告新增 `budget` 块（used / raw_chars / per_role_chars / limits / truncated_files / within_budget），`--max-total 0` 可关闭总量闸门。`used` 按**实际注入字符数**计，不是文件原始大小。
- **测试分片 `tools/run_tests.py`**：`--shard i/n`，以测试文件体积为耗时代理贪心装箱（比哈希取模均衡，实测 5/8/7 而非 5/10/5），分配稳定、不重不漏；`--list-shards n` 打印方案。CI 矩阵加 `shard: [1/3, 2/3, 3/3]`，墙钟时间约降为 1/3。
- **冒烟清单登记闸门**：`doctor.py` 的 `RUNTIME_TOOLS` 是手工清单，已连续三版漏登记新工具（v7.43 bump_version、v7.44 review_skeleton、v7.45 chapter_index/run_tests 均未进清单），冒烟数停在 33 造成「全过」假象。本期补齐 6 个 CLI 工具（39/39 通过），并新增 `smoke_registry_report()` 完整性检查：`tools/*.py` 与 `RUNTIME_TOOLS` 必须全量对齐（纯模块登记进 `NON_CLI_TOOLS` 豁免），未登记即失败——普通 `doctor` 运行就会报警，不必等 `--runtime-smoke`。

### 修复

- 上下文包此前的隐性规模缺陷：只有单文件上限、没有总量闸门，`--recent` 调大或单章变长时上下文会线性膨胀，长篇后期直接挤爆窗口。
- `context_pack` 章号定位的 O(N×M) stat 风暴（见上）。
- Windows GBK 控制台安全加固：所有 CLI 入口同时把 `sys.stdout` 和 `sys.stderr` 切到 UTF-8；此前只切 stdout，更新回滚、错误提示等中文经 stderr 按 GBK 写字节，父进程以 UTF-8 消费时会在后台 reader 线程抛 `UnicodeDecodeError`。
- README「本轮升级重点」段错位：`bump_version.py` 的规则只把该段标题版本号 +1、内容原地不动，改版后忘了重写就会把上一版内容挂到新版本名下（v7.44 段在 v7.45 名下挂了整整一轮）。改为与 CHANGELOG 同构的 insert_before——新段插在旧段之前，旧段标题永远归属正确版本；lint 增设「当前版本段不得留占位符」闸门。
- `release_check --strict` 下 tag 检查失败项缺 `ok` 键导致 KeyError（v7.44 遗留）。
- 冒烟清单手工漂移：6 个 CLI 工具从未登记进 `RUNTIME_TOOLS`，冒烟数虚高为「全过」（详见「更新」末条的登记闸门）。

### 降级删除

- 不再允许「为拿元数据而全量重读正文」：`full_review` / `context_pack` 的元数据一律优先走索引。索引文件本身不进发布包契约，删掉只影响速度不影响正确性。

### 验证证据

- 回归：`tools/run_tests.py`（等价 `python -W error -m unittest discover -s tests -p "test_*.py"`）**251 项全过**（v7.44 基线 232 + 新增 19，含千章索引压测、预算闸门、冒烟清单反例与 Windows GBK 子进程编码回归）。
- 四件套：lint 通过（含本版新增的版本段占位闸门）；`check_refs.py` 392 处零悬空；`eval_skill.py` 16 场景全过；`doctor.py` 目录树登记 90/90、冒烟清单登记 39/39 对齐、入口冒烟 39/39、ZIP 解压自检通过。
- 真机实测：千章临时工程（1000 章）首次建索引 3.00s；无变更复跑 `scanned=0`；改动 1 章 `scanned=1 / from_index=999`（0.06s，未动的 999 章全部复用缓存）；新增 1 章 `total=1001`；删除 1 章记 `removed_entries=1` 且不触发重扫；`lookup` 按章号 O(1) 取路径。`context_pack --max-total 4000` 下预算按角色权重切分，当前章保底 25% 不被挤没；`run_tests.py --list-shards 3` 输出 5/8/7 均衡方案，逐片执行与全量结果一致。
- 过程中修复并回归：README 亮点段 bump 错位改为 insert_before 保留历史段（lint 占位闸门同步落地）；`release_check --strict` 的 tag KeyError；冒烟清单补齐并新增登记闸门（含反例测试：多一个未登记工具、少一个已登记工具均判失败）。

---

## v7.44（2026-10-12）：主文件瘦身与语义兜底版

### 更新

- **主文件瘦身（核心）**：`SKILL.md` 从 **89,429 字节 / 868 行降到 35KB / 277 行（-61%）**。写作规则早在 v7.40 就外置到 `references/写作铁律.md`，但主文件仍保留整份副本，本次清掉重复。主文件回归「路由中枢」定位，只留：frontmatter 与版本指针、全局配置、模式路由表、主流程判定协议、快速开始、失败码与交付闸门、写章节执行流程、一键生成与断点恢复、版本历史指针，其余全部按需路由。
- 新增三本外置手册：`references/目录结构.md`（doctor 目录树登记真源）、`references/指令速查.md`、`references/30项校验明细.md`（通过标准 + 脚本命令 + 检测通路）。`doctor.py` 新增 `load_tree_doc()`：优先读 `目录结构.md`，缺失时回退 `SKILL.md`，兼容旧安装与已发布包。
- 主文件保留「四条不可让渡红线」（前3章生死线 / 剧情推进力 / Show don't tell / 对话铁律）作为最低限度兜底，其余一律指向手册。
- **审校骨架生成器 `tools/review_skeleton.py`**：按 `schemas/chapter_semantic_review.schema.json` 一次生成第14-30项骨架；项名直接解析 `references/核心校验映射.md`（不另备清单）；自动算当前正文 `chapter_sha256`；已存在记录拒绝覆盖（`--force` 才覆盖）；默认 `--status revise`，**骨架绝不会误通过 Gate**；`--status weak` 直接出弱证据档。退出码 0/1/2。
- **语义弱证据档 `weak`**：schema status 枚举新增 `weak`。AI 语义复核不可用时可用机械证据兜底——`chapter_readiness.py` 的 `semantic_gate` 对 weak 项判 ok（不卡死），但报告新增 `semantic_strength=weak` 与 `weak_checks` 列表，`delivery_ready=false`，渲染结论明确写「不可作为正式交付结论」。纪律：weak 是先放行后补票，连续 3 章以上 weak 应停下安排语义审校。
- **规则观察期到期机制**：`lint_skill.py` 对「状态=候选/实验 且距上次裁定 ≥3 个版本」的规则自动点名，观察起点只取「最近」列（「来源」列是首次发现版本，取它会误报）。延长方式 = 把「最近」列更新为当前版本号。台账第二节补「观察期纪律」、第三节登记本期裁定。

### 修复

- 旧的「写作规则写两份」问题：主文件与《写作铁律》内容重复，改一处漏一处。本次确立单一正文。
- 语义 Gate 此前的隐性故障模式：AI 不可用时只能 `--skip-semantic`（完全跳过，无痕迹）或直接卡死。现在有 weak 中间档，可继续写且留下可追溯标记。

### 降级删除

- 删除主文件中的写作规则副本、30项通过标准表、常用指令速查表、目录树（均外置）。`SKILL.md` 定位明确为路由中枢，**不再承载规则正文**。
- 规则 RB-027（章内 5-gram 自重复率≥2%）**废弃**：登记 11 个版本仍为 D 级证据 / D 级验证广度，始终未拿到热榜对照校准数据，且从未作为独立硬卡生效（只在 ai-lite 百分制里充当参考维）。按纪律保留在台账内不删除，ai-lite 仍输出该维参考值。
- RB-031（对话三症状）维持候选并延长观察期（「最近」列更新为 v7.44）：机械检测与 test_v741 已落地，但跨题材误报率尚无统计，**v7.45 前必须给出升稳定/废弃的终局结论**。

### 验证证据（2026-10-12 实测）

- 新增 `tests/test_v744_slim.py` **15 项**：SKILL.md ≤50KB 预算、路由中枢四段必需锚点（路由表/失败码/执行流程/版本历史）、写作规则不再重复（黄金开篇/三种章末断点/番茄爆款铁律不得整段留在主文件）、三本外置手册存在、`doctor.load_tree_doc` 读到目录结构且登记 ≥80 项、骨架覆盖14-30且默认 revise、CLI 生成/拒绝覆盖/weak 档、weak 不卡死但不出交付结论、revise 仍失败、status 词表含 weak、lint 无观察期到期报警、废弃条目仍留在台账。
- 回归受影响断言随真源迁移：`test_v733_upgrade.RuleDocs` 增 `self.rules`（写作铁律），`test_v734_governance` 的 30 项行扫描与反优化措辞改读 `30项校验明细.md`（顺带订正一处措辞漂移：手册写「强塞」，测试此前断言「硬塞」）。
- 全量回归：`python -W error -m unittest discover -s tests -p "test_*.py"` → **232 项全过**（v7.43 基线 217 + 新增 15）。
- 四件套：`lint_skill.py`（v7.44，观察期机制无报警）、`check_refs.py`（相对引用零悬空）、`eval_skill.py --json`（16 场景）、`doctor.py --runtime-smoke --package-smoke`（目录树登记 **88/88**，新增 3 手册 + review_skeleton；工具入口冒烟 33/33；包解压自检通过）。
- 瘦身量化：SKILL.md 89,429 B / 868 行 → **约 35KB / 277 行**；外置 目录结构 9.7KB、指令速查 6.6KB、30项校验明细 10.3KB。

---

## v7.43（2026-10-12）：发布链工程化版

### 更新

- 一键改版工具 `tools/bump_version.py`：点位清单配置化（22 条 / 17 个文件），每条声明「文件 + 原串 + 新串 + 期望命中次数」。命中 0 次=漏改、次数不符=误改风险，均报错退出。默认 `--dry-run` 只打印，`--apply` 落盘后自动串跑 `lint_skill.py` → `check_refs.py` → `doctor.py`（`--no-verify` 可跳过）。覆盖 `版本台账.md` 的 38 行投影、`SKILL.md` frontmatter 与版本行、`README.md` 四处、10 个工具 docstring，并按四段式在 CHANGELOG 插入新版本骨架。退出码 0/1/2。
- 残留扫描：规则应用后仍出现旧版本号的文件会被点名交人工确认——版本标签型（如「v7.42：章节语义证据 Gate」）不该被批量改写，这是有意保留的。
- `lint_skill.py` 新增日期真源一致性闸门：`config.py` 是唯一真源，`SKILL.md` / `README.md` / `CHANGELOG.md` 必须与之逐字一致。
- `tests/release_meta.py`：`assert_release_consistent()` 把「断言日期等于某个值」换成「格式 + 四真源互相印证」，`test_v733_upgrade` 与 `test_v735_governance` 改用它。
- `release_check.py` 新增两道发布链门禁：版本 tag（HEAD 是否落在 v* tag 上；默认警告，`--strict` 判失败）、发布包同号（`dist/` 是否存在当前版本 zip；判失败）。报告新增 `warnings` 字段与严格模式。
- `.github/workflows/verify.yml` 增加 `tags: ["v*"]` 触发。
- 路由表新增「改版 / 升版本 / 发布新版 / bump」触发行，SKILL.md 目录树登记 `bump_version.py`。

### 修复

- **v7.42 发布后实测缺陷**：两处测试复制的 `RELEASE_DATE` 仍为 2026-10-07，`config.py` 已是 2026-10-09，CI 三门矩阵（3.10/3.12/3.13）必红。根因是「日期有真源却被复制到测试里」，改为四真源一致性断言后，改版只改真源、测试永不失联。
- **版本历史断裂**：HEAD 停在 v7.40、工作树已到 v7.42、仓库从未打 tag，导致 dist 包无法从源码重建。本轮补交 v7.41 / v7.42 并打 `v7.42.0` tag。

### 降级删除

- 删除「测试可复制发布日期作为断言」的做法——副本必然漂移，任何新测试不得再硬编码 `RELEASE_DATE` 字面量。
- 改版不再允许单点手改：跨文件同步一律走 `bump_version.py`，手改会被残留扫描与 lint 日期闸门点名。

### 验证证据（2026-10-12 实测）

- 新增 `tests/test_v743_release_chain.py` **17 项**：日期真源正反例（陈旧日期 `2020-01-01`、未知版本 `9.99`、格式错误 `2026/10/12` 三反例）、「测试不得再硬编码发布日期」全目录扫描、bump 点位覆盖四真源、expect 缺失白名单、replace/regex/insert_before 三类命中与报错语义（漏改 / 次数不符 / 锚点缺失）、tag 与同号包两道门禁正反例、`audit()` warnings 字段。
- 全量回归：`python -W error -m unittest discover -s tests -p "test_*.py"` → **217 项全过**（73.0s；v7.42 基线 200 + 新增 17）。
- 四件套：`lint_skill.py`（v7.43 / 运行时台账 39 行统一 v7.43 / 日期真源一致）、`check_refs.py`（354 处相对引用零悬空，较上版 +4）、`eval_skill.py --json`（16 场景）、`doctor.py --runtime-smoke --package-smoke`（目录树登记 **84/84**，新增 bump_version 登记；工具入口冒烟 33/33；ZIP 解压副本自检通过）。
- **真机端到端**：`bump_version.py --dry-run` 打印 22 点位 / 17 文件与残留确认清单 → `--apply` 一次成功 → 自校验 lint/refs/doctor 全绿。残留清单准确点出 5 个版本标签型点位（工具选择 `## v7.42：章节语义证据 Gate`、SKILL 目录树 mochi_setup 标记等），确认无需改写。
- 发布包：`dist/网络小说创作技能_v7.43.0_skillhub.zip`（0.42 MB / 93 文件），包内 doctor/lint/refs/eval 全绿，无个人路径与旧平台名残留。
- `release_check.py` 两道门实测生效：发布包同号命中 v7.43.0 zip；版本 tag 正确报出「HEAD 位于 v7.42.0，但当前版本是 v7.43」。

---

## v7.42（2026-10-09）：交付 Gate 与发布链修复版

### 更新

- 章节交付默认强制第14-30项语义证据；增加草稿参数 `--skip-semantic` 与独立 `delivery_ready` 字段。
- 全文审稿增加 `--no-write`，章节 Gate 的 `--full` 调用不落盘诊断。
- 发布构建与包检查从配置读取版本；校验实际 ZIP 的版本、结构与解压后的 doctor/lint/引用/评测矩阵。

### 修复

- 墨尺首次 clone 到自定义目录后补存路径；无效显式目录不再触发其他安装，非法 URL/端口与启动失败改为可读错误。
- 语义回执拒绝非对象、非法 status、非字符串或空 evidence，避免崩溃和错误通过。
- 同步补齐 schemas 与 LICENSE/NOTICE/CONTRIBUTING/SECURITY，并拒绝同步进源目录。
- 发布包补齐许可证，修复 tools 转 scripts 的程序路径及 frontmatter 重复 version；包校验失败不替换已有发布包。
- doctor 补齐语义 schema 必需项，运行时版本台账统一升至 v7.42。
- 修复 Windows 默认 GBK 下部分 CLI 输出失败；doctor 忽略宿主安装元数据 `_meta.json`，必需文件检查覆盖许可证和治理文档。
- 源码更新器兼容实际发布包的 scripts 布局；默认定位已有安装目录，避免在技能更新时创建重复副本。

### 降级删除

- 删除跳过语义检查时的正式交付 PASS 结论，以及“全文审稿完全只读”“--no-verify 支持离线安装”的不准确说明。
- 发布检查退出码不再以输出包含 usage 作为成功依据。

### 验证证据（2026-10-12 补跑；发布当时未跑）

- **发布时缺口**：本版发布时未运行单元测试，导致两处测试里复制的 `RELEASE_DATE` 仍停留在 2026-10-07，而 `config.py` 已改为 2026-10-09——CI 三门矩阵必红。该漂移在 v7.43 修掉（改为四真源一致性断言 + lint 日期闸），教训写入《升级方案》。
- 回归测试：`python -W error -m unittest discover -s tests -p "test_*.py"` → **200 项全过**（68.6s）。
- 四件套：`lint_skill.py`（版本真源 7.42 / 运行时台账 38 行统一 v7.42 / 默认值一致）、`check_refs.py`（350 处相对引用零悬空）、`eval_skill.py --json`（16 场景）、`doctor.py --runtime-smoke --package-smoke`（目录树登记 83/83、工具入口冒烟 33/33、ZIP 解压副本自检通过）。
- 发布包：`dist/网络小说创作技能_v7.42.0_skillhub.zip`（434,680 B）构建并通过包冒烟。

---

## v7.41（2026-10-07）：墨尺一键安装向导版

### 更新
- 墨尺一键安装向导 `tools/mochi_setup.py`：定位（`--dir` > 环境变量 > 持久化文件 > 默认目录）→ 缺则 `git clone --depth 1`（默认 `~/.mochi-ruler`，`--repo` 支持镜像/内网地址）→ 路径持久化 `~/.mochi_ruler_path.json` → 起服送样章自检（POST /api/analyze 验 `chapters[0].score.total`，与 mochi_check 回包契约一致）。退出码 0=就绪 / 1=安装或自检失败 / 2=参数路径错误；`--no-verify` 支持离线安装。打通 v7.7 墨尺兜底通路的「默认可用」。
- `mochi_check.py` 服务自动拉起接入持久化路径兜底：读取顺序=环境变量 `MOCHI_RULER_DIR` > 持久化文件 > 默认目录（`resolve_ruler_dir` 由 mochi_setup 提供，单向依赖）；未安装时的报错指引改为首选 `python tools/mochi_setup.py`。
- 路由表新增「墨尺安装 / 配置墨尺 / 墨尺向导 / 墨尺没装」触发行；SKILL.md 目录树、`去AI味.md`（准备段改为向导首选+查找顺序说明）、`工具选择.md`、`常量表.md`（服务地址/本地兜底注）、`快速开始.md`、`README.md`、doctor.py 运行时工具表同步接入。
- 规则台账登记 RB-031：对话三症状=警告级机械线索（候选/观察态，本期维持警告级不升硬卡，继续观察误报率），补机械线索回归测试。

### 修复
- 无外部缺陷上报；本版为功能与治理维护轮。体检遗留的「dist 缺 v7.35-38 包」裁定见降级删除。

### 降级删除
- **dist 维护裁定**：缺的 v7.35-38 市场包无 git tag 可重建（仓库未打 tag），裁定 dist 只从 v7.40 起维护；现存旧 zip 留作存档不再补齐，SkillHub 侧以在线版本为准，不受影响。

### 验证证据（2026-10-07 实测）

- 新增 `tests/test_v741_mochi_setup.py` 22 项：路径有效性、持久化往返与坏文件容错、resolve 四级优先级（含坏环境变量警告不中断）、ensure_server 未安装指引/持久化拉起（launch_server 打桩）/服务在时不重复拉起（本机 8765 常驻服务已打桩隔离）、verify_install 回包契约（valid/缺 score.total/缺 chapters 三分支）、三症状机械线索正反例（RB-031 钉住）。
- **真机端到端实测**：`python tools/mochi_setup.py` → 定位本机已有墨尺仓库（环境变量命中 `C:\Users\lenmo\tools\mochi-ruler`）→ 持久化 `~/.mochi_ruler_path.json` → 探测到服务常驻 → 送样章自检通过，退出码 0；幂等重跑「持久化路径已是当前目录」。首轮实测即抓出并修复自检回包解析错误（真实回包以 `chapters[0].score.total` 为准，非顶层 total）。
- 全量回归：`python -W error -m unittest discover -s tests` → **200 项全过**（v7.40 基线 178 项 + 新增 22 项）。
- 四件套自检：`lint_skill.py`（版本真源 7.41 / 运行时台账 38 行统一 v7.41 / 默认值一致）、`check_refs.py`（相对引用零悬空）、`eval_skill.py --json`、`doctor.py --runtime-smoke --package-smoke` 全绿（目录树登记 83/83、工具入口冒烟 33/33）；`compileall` 通过。

---

## v7.40（2026-10-04）：执行闸门与主文件瘦身版

### 更新
- 前3章开篇闸门：`check_chapter.py --chapter-index N`（未传参自动从标题行推断），N≤3 硬卡黄金开篇铁律——禁开头8条、前300字人物+异常、前3段钩子信号。
- ai-lite 百分制：人类分粗测（对齐朱雀/墨尺 ≥90/80-89/<80 档位）+ 句法/节奏/人味三维短板与 Gate B/D/E/H 定向建议。
- 对话三症状（第20项）警告级机械线索：问答长度对称/科普嘴/玩梗密度。
- SKILL.md 瘦身：写作规则外置 `references/写作铁律.md`，朱雀/墨尺用法收敛为通路摘要。
- doctor.py 新增目录树登记完整性检查；目录树补齐 35 个未登记文件。
- 新增 `references/平台参数表.md` + `check_chapter.py --platform` 预设。
- 期待线台账 `mind/期待线.md` + `continuity_check.py` 悬空期待线告警。
- 群像/多线合法剧本（书格声明制）。
- 新增 `tools/export_assistant_txt.py`：合并 书稿/ 为作家助手「本地导入」单文件 txt（章节标题独占一行按章拆分、章号排序、`--range` 选章、`--encoding` 默认 utf-8-sig 防 Windows 乱码、`--dry-run` 预览；只读书稿，唯一写入是导出 txt）。路由表/指令速查/工具选择接入「导出txt/作家助手导入」触发词。

### 修复
- 体检（2026-09-30）查实的「声明规则无执行闸门」执行衰减：前三章生死线、对话三症状此前零机械检测，本次全部接上闸门或台账核验。

### 降级删除
- SKILL.md 内嵌版本历史（97 行）与 v7.39 工程收敛段移入本文件；朱雀/墨尺详细用法收敛至《去AI味》手册。

### 验证证据（2026-10-04 收尾实测）

- 回归测试：`python -m unittest discover -s tests` → **178 项全过**（约 8s；v7.39 基线 166 项 + 新增 12 项，含 `test_v740_export_assistant.py`）。
- 四件套自检全绿：`lint_skill.py`（版本真源 7.40 / 运行时台账 38 行 / 默认值一致）、`doctor.py`（v7.40 / 2026-10-04，目录树登记 82/82）、`check_refs.py`（344 处相对引用零悬空）、`release_check.py`（预检通过，未上传）。
- 功能冒烟实测：①第1章「睁眼开场+无冲突」测试稿 `--chapter-index 1` → 退出码 1，前3章闸门命中 3 条（禁开头③/前300字无异常/前3段无钩子）；②`--platform` 预设入口就位；③`export_assistant_txt.py` 双章临时项目导出 → 退出码 0，两章标题各 1 次、utf-8-sig 落盘。
- 主文件瘦身：SKILL.md 963 行/114KB（v7.39 体检口径）→ **862 行/88KB**（版本历史 97 行与 v7.39 工程收敛段外置至本文件，写作铁律外置《写作铁律》）。
- 打包脚本修正：`build_market_zip.py`/`verify_pack.py` 的 ROOT 从桌面旧副本硬编码改为脚本所在仓库根，保证包内容与当前源码一致。

---

