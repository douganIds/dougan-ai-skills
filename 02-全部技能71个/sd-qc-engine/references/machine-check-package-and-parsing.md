# 包自检、生产包、解析口径与 P4.5 机检明细

> 主手册 `machine-check-manual.md` 的明细册：`check_package.py` 各组互锁、生产包结构校验 11 项、时间轴解析口径、P4.5 故事板机检。打包分发、核生产包、排查解析误报/漏报、验 P4.5 附件时打开。

## 一、check_package.py 包自检

位于总控 `scripts/check_package.py`，是**技能包级**自检（区别于稿件级 validate_prompt.py），检查：SKILL frontmatter、references 规则库完整性、模型支持口径、七段式唯一命名、机检脚本挂线、版本一致性等静态结构。增补 ⑲ 组套装完整性检查（5 子技能存在性 + frontmatter 规范）；㉗~㉘ 组（㉗ 方言外挂 / ㉘ 打斗规程吸收）；㉚ / ㉛ 组（**㉚ 三份出图模板完整性**——九宫格 / 立绘 / 道具，**㉛ 机检 C 码一致性**——`validate_prompt.py` 实现的 C 系码 ⊆ 主手册登记的 C 系码）；**㉜ 组**（**打戏护栏域**：两份打戏新库存在性 + 关键条款 + **C21 三处互锁**——引擎声明 ↔ `validate_prompt.py` 实现 ↔ 主手册登记）；**㊵ 组**（新增能力「规则化」四互锁：SHOT_TEXT / 剧情分镜格 / M1 出图三件套）；**㊶ 组**（**角色资产板图面纪律四互锁**——立绘模板 §七 ↔ `sd-asset-engine/SKILL.md` ↔ 总控 4View 块 ↔ `asset-delivery-modes.md` §4.4；含四条防回归断言：「旧 65%-75% 中景口径须清零」「旧『无头』口径须清零」「旧『Voice 入图三件套』须清零」「旧『膝盖以下至鞋』图格口径须清零」；另含**音色口径互锁三条**（2026-10-10 第四轮修正 / **2026-10-12 第五轮口径同步**）：① 模板音色为「**必须入图 · 渲染于图底部**」（图底文字 = **≤8 词音色速览标签**），旧「禁止入图」写法须清零；② 模板 §七 明确「**图底音色速览标签 = 唯一入图文字**」且 §7.10 保留该指令句；③ 总控 §二 ★条含「**图底音色速览标签必须入图**」+「第四轮修正」；**另含声纹锚互锁四条**（**2026-10-12 第五轮 · B 方案**）：① 立绘模板底部细节条 = **声纹波形（非文字图形 · 不占入图文字名额）＋ ≤8 词英文速览标签**，完整版 Voice Description 转纯文本**不进图**；② 子技能 `sd-asset-engine/SKILL.md` 形态自检⑥ 含 **(h) 声纹锚条** + **术语正名**（音色交接文本 timbre ≠ 声纹 voiceprint）；③ 总控 §二 图面纪律条含「**声纹波形**」+「**不占入图文字名额**」；④ `asset-delivery-modes.md` §4.4 人物行含「**声纹波形锚**」且完整版标「**不进图**」；以及**两条防过度外推断言**：① 立绘模板 §7.11 边界表须登记「道具设定图」行 + 显式免责段（`只适用于角色四格纯图板`）；② `prop-template.md` 仍须保留「左上角标注」「关键细节特写」法定写法——即**「除图底音色外零文字 + 只出四格」只约束角色资产板，不得蔓延到道具图 / 场景九宫格**）。**另含道具四格互锁五条**（**2026-10-12 第七轮 · 与角色板「主图 + 四格板」同源病灶一并收口**）：① `prop-template.md` 含「全图共 4 格」总数声明 +「不设独立大主图」+「不得出现第 5 格」+ 防重复负向词（`duplicate view angle panel`）；② 子技能 `sd-asset-engine/SKILL.md` 道具行含「全图共 4 格」+ 新增「**形态自检⑦ 道具图版式**」；③ 总控 `asset-spatial-ledger.md` §五 道具执行规范给出「单图四格：正面 / 45°侧视 / 顶部俯视 / 关键细节特写」骨架，且旧「抓握方式 / 与手部相对大小」行清零、改「尺寸基准」；④ 立绘模板 §7.11 边界表登记「**道具图同为 4 格**」区分句——**道具图允许格内标注、含细节特写格，与角色板「零文字 + 不出特写格」不是同一套纪律，只是格数碰巧相同**；⑤ 交付配套纪律 `asset-delivery-modes.md` §4.4 道具行含「**全图共 4 格**」四格枚举 + 「不出第 5 格」（旧「三视角 + 关键细节特写」歧义表述已清）。

```bash
python scripts/check_package.py
```

- 在总控技能根目录运行；全量 PASS 才可打包分发。
- 套装发布前按序跑：各子技能包自检（本引擎文件齐全性）→ 总控 `check_package.py` 全量（含 ⑲ 组）→ 打包。

## 二、生产包结构校验（原 V3.9 validate_production_pack 能力 · 清单承接）

> 原 V3.9 生产包结构校验脚本未随包迁移，其校验项以清单形式在此承接，出稿时逐项对账：

1. **根字段**：`schema_version="3.0"`、`artifact_type="VIDEO_PROMPT_PACK"`、`stage_id="18"`、`artifact_version ≥ 1`、`status` 非空。
2. **目标档**：`target_profile.max_segment_seconds ≤ 15`；`name=="SEEDANCE_2"` 时 `reference_mode=="OMNI_REFERENCE"`（违者拦截）；SEEDANCE 段 `duration > 15` 拦截（不做 15.01s／四舍五入／"生成后再裁掉"规避）。
3. **全局视觉 DNA 锁** `global_locks.cinematic_visual_dna_lock` 11 项齐全非空：style_id / style_version / capture_render_baseline / color_thesis / material_response / atmosphere_policy / optical_policy / scale_grammar / physical_vfx_policy / effect_budget / reference_translation_policy。
4. **效果预算**：`effect_budget` 各计数为 ≥0 整数、`stack_requires_reason` 为布尔；实际使用效果家族数超 `max_families` 时必须给出 `stack_reason`（对应 P2「特效超预算叠加须有上游理由」）。
5. **导演策略锁** `director_shot_strategy_locks`：`directive_version` 为 ≥1 整数、`mode` ∈ {TRUE_ONE_TAKE, SIMULATED_ONE_TAKE, CUT_COVERAGE, HYBRID}；TRUE_ONE_TAKE → `no_cut_zones` 非空、不得含切镜指令、必须关闭剪辑切点与隐藏缝；SIMULATED_ONE_TAKE → 禁用可见剪辑切点、必须允许已批准隐藏缝且 `seam_conditions` 非空；CUT_COVERAGE / HYBRID → 必须各含至少一个已批准切点；HYBRID 另需 `no_cut_zones` 非空。
6. **每段导演引用** `director_strategy_ref`：`directive_version` 与 `mode` 必须与所引策略锁一致；所引 cut/movement 指令 ID 必须在策略锁 `cut_directive_ids`/`movement_directive_ids` 内（禁止未经授权的切镜）；TRUE_ONE_TAKE 段必须恰好含 1 个 `shot_id` 且必填 `continuous_take_unit_id`。
7. **每镜因果七项**：`story_intent / camera_position / angle_reason / subject_environment_relation / motivated_light / atmosphere / visible_result` 七项齐全；`camera_position` 含 spatial_anchor/height/distance/side/orientation；`motivated_light` 含 source/source_position/direction/existence_reason/visible_effect；`atmosphere` 含 medium/contents/density/motion/light_interaction/visibility_effect。
8. **视线流量** `visual_traffic` 四项齐全：entry / slow_block_or_accelerate / decisive_landing / exit_and_aftertaste。
9. **效果账本** `visual_effect_ledger` 每项六字段：family / source_or_condition / frame_region / visible_function / intensity / continuity_scope。
10. **段间闭合**：末段必须 `SCENE_END`；`entry_transition` 与前段出口类型一致（首段必须 `SCENE_ENTRY`）。
11. **并发证据**：`pipeline_version=="3.9.0"` 时 `orchestration.active_batch_id` 必须为空、`requires_sync == false`、批次索引无未终态批次、每 `COMPLETED` 批次任务全集 `ACCEPTED`、`AGGREGATION_REPORT` 为 PASS 且 canonical 输出哈希未变；`STALE/CANCELLED/REWORK/BLOCKED` worker 结果未进入 canonical 产物。

**结构通过 ≠ 语义通过**：以上 11 项全过后仍须逐项审读体积光、雾、尘、色温、炫光、暗角、色散、焦散、流体、电弧、特殊焦段、尺度和身份层是否真的来自上游。

## 三、解析口径备忘：时间轴格式（C 系 / 闸门 / 看板全链路统一）

| 格式 | 样例 | `TIME_RE`（`validate_prompt.py` 全门禁用） | `COMBAT_RANGE_RE`（C21/C22 用） | `gate_check.py` / `build_board_lite.py` |
|---|---|---|---|---|
| 冒号时码 | `00:00-00:04` | ✅ 识别 | ✅ 识别 | ✅ 识别 |
| 英文字母秒 | `0s-3s` | ✅ 识别 | ✅ 识别 | ✅ 识别 |
| **中文整数秒** | `0-3秒` / `[镜头1] 0-3秒` | ✅ **识别（守卫+紧写判别）** | ✅ 识别 | ✅ **识别（2026-10-14 全链路打通）** |

- 打戏三引擎（`sd-combat-engine` / `sd-xuanhuan-engine` / `sd-real-engine`）的分镜稿惯用 `0-3秒` 或 `[镜头1] 0-3秒` 整数秒；**自 2026-10-14（`◑15` + 全链路统一）起，`TIME_RE`、`parse_time_ranges`、`_c27_shot_span`、`_shot_head`、`C19c`、`C23_SHOT_LINE`、`gate_check.py`、`build_board_lite.py` 全部原生支持该格式**，不再出现「打戏稿跳过时间轴检查直接假 PASS」的盲区。
- **散文防误判守卫**：`TIME_RE` 第三形态要求行首或紧跟空白/括号（`[\s\[【\]】]`）且 `秒` 字紧贴数字（不接受 `1~2 秒` 带空格的散文写法），单段秒数上限 59s。
- **C21 不受影响**：它自带解析器（`COMBAT_RANGE_RE`），三种格式全认——这正是 C21 能对打戏分镜稿**直接生效**的前提。
- **C23 亦不受影响**：画风锁镜块解析器（`C23_SHOT_LINE`）三种格式全认（`0s-3s` / `0-3秒` / `00:00-00:04`），且**兼容小数秒**（`0s-2.5s`）——小数秒漏判曾导致 C23b/c/f 全线静默失效（自检第 1 轮抓到后修复）。
- 另：C21 的区间解析会**自动排除说明文字行**（如「三轮攻守：0-6 秒…」）并对**重复时间轴去重**（分镜稿 + 投喂稿同稿时），防止片长被算成 2~3 倍。
- **逐段解析（2026-10-10 六维审计并入 · 修「单段假设」）**：脚本以 `【画幅风格】` 行为界把稿件切成 N 段；**C1（段时长）/ C2（镜数上限）/ C3（时间轴连续性）/ C4（字符预算）/ C17（摆位必入画）/ C24（禁项单点）按段独立判定**。切口成因：真实交付稿是「提示词组 × N 组」（3 分钟剧 ≈14 段），而旧实现把整份文件当**一段**读——后果是① 合规多段稿被误报（C1 段时长按全篇累加、C2 镜头数按全篇比、C4 字符按全篇算、C24 看到 N 处禁项即判重复）；② **第 2 段起的人物遗漏、站位漂移全部漏检**（正是用户反复反馈的"B 在下一镜不见了"）。单段稿行为不变；`tr` 的行号仍为**全篇全局行号**，故 C15 的镜行回溯不受影响。
- **投喂正文口径（`_feed_body`）**：稿件含 ```` ``` ```` 围栏时，**C11（接续状态残留）/ C12（规则词混入）/ C12b（跨项目污染）只扫围栏内的投喂正文**，不扫围栏外自带的说明散文/自检表（否则文档里"无 palette 默认化""强制换机位"这类**自我描述**会被当成稿件污染误报）。无围栏稿按整篇为正文（旧行为）。

---

## 四、P4.5 预演故事板机检（`check_p45.py`）

> P1 只把 P4.5 接进契约层（CT5-P45），结构机检靠本脚本：**附件写完必须跑，FAIL 清零才交付**。

```bash
python sd-storyboard-engine/scripts/check_p45.py <项目名>-预演故事板.md --segments <段数>
```

| 规则 | 判据 | 级别 |
|---|---|---|
| P450 | 文件名以 `-预演故事板.md` 结尾 | WARN |
| P451 | 每段含「本段要验什么 / 风险提示 / 故事板提示词 / 看图先看这三点」 | ERROR |
| P452 | 声明「（N 格）」与实际格数、格号连续一致 | ERROR |
| P453 | 每格六问（谁在哪 / 朝哪 / 看哪 / 做什么 / 镜头在哪 / 光从哪来） | ERROR(缺≥2) / WARN(缺1) |
| P454 | 故事板提示词内无本包术语（九宫格 / CLEAN_GRID / SHOT_TEXT / D锁 / R1~R3 / 图STB / 七段式） | ERROR |
| P455 | 无「同上 / 见上 / 略 / TBD / 待补」 | ERROR |
| P456 | M0/M1 不得写「已核验 / 已看图 / 图面一致」 | ERROR |
| P457 | `--segments N` 时缺段且无 ⛔ 豁免说明 | ERROR |
| P458 | 交付清单行「预演故事板：段n~段m ✅ / ⛔未附（理由）」 | WARN |

`--m2` 才允许「已核验 / 看图」类表述。本检查只管 P4.5 附件，**不替代**主手册 §二 的 `validate_prompt.py`（投喂稿文字层）。
