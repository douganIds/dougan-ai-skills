# 动效原则速查：迪士尼 12 原则的剪辑化条文

> 提炼来源：`LottieFiles/motion-design-skill`（2026-12-20 取阅）。原仓是面向 UI 动效的「导演思维」技能包，本表把它的原则与数值翻译成短视频剪辑可直接执行的条文，并对应到本技能现有脚本。剪辑时先过这张表，再定参数；Ong 对具体片子的规矩（无字幕、横版、文案对齐）永远优先于本表。

## 总纲：先定情绪，再定参数

- **三支柱**：每个动效先回答三问——观众要感受到什么（情绪）→ 这一小段讲什么（铺垫→动作→收尾）→ 怎么动才可信（物理感、次级动作、路径）。答不上来就别加动效。（源：`director/core-philosophy.md`）
- **三层动作**：主动作（观众跟的）+ 次级动作（幅度约主动作 30–50%、晚 50–100ms）+ 环境层（幅度 10–20%、持续慢动）。只有主动作 = 画面发平。对应：zoom 推近是主动作，高亮框呼吸是次级，背景微动/辉光是环境。（源：`core-philosophy.md`）
- **注意力预算**：同一时刻只许一个主角动效；3 个以上元素同场时，同时在动的不得超过 1/3，其余排队错峰。（源：`core-philosophy.md`、`director/choreography.md`）
- **一段三幕**：铺垫约 20–30% → 动作 30–40% → 收尾 30–40%，收尾后留 100–200ms 静止再进下一拍；3 秒的标题卡、5 秒的钩子段都按这个比例切。（源：`choreography.md`）
- **性格定一套**：全片只选一种动效性格并贯穿——活泼（150–300ms、过冲 10–20%）、高级（350–600ms、零过冲）、稳重（200–400ms、过冲 0–3%）、燃（100–250ms、过冲 15–30%）。Ong 的工具宣传片默认「稳重偏燃」：价格/功能强调可用燃的过冲，界面演示用稳重。（源：`SKILL.md` 动效性格表；本地适配）

## 方向与时长速查（剪辑最常用）

| 场景 | 缓动方向 | 参考时长 | 本地对应 |
|---|---|---|---|
| 入场（标题/卡片/高亮出现） | ease-out 快出慢停 | 200–400ms；戏剧性亮相 600–1200ms | text_fx `pop`（220ms 冲到 112% 再 120ms 回 100%）、`slideup`（320ms）；zoom_fx 推近 |
| 退场（元素消失/切走） | ease-in 慢起快走 | 入场的 65–75%，约 150–250ms | text_fx 各样式 `\fad` 退场段；transitions 的 xfade |
| 画面内移动（镜头平移/推拉） | ease-in-out 两头慢 | 300–600ms，距离越远越久 | zoom_fx `smoothstep`（u²(3−2u)）本就是 ease-in-out |
| 循环环境动效（呼吸/脉动） | 正弦 ease-in-out | 2s 以上一个周期 | zoom_fx 高亮框 `sin` 脉动；BGM 氛围层 |
| 转场（场景切换） | 出 ease-in + 入 ease-out 衔接 | 总 400–600ms；旧画面退 300ms、新画面入 400ms、错开约 100ms | transitions.py `tdur` 建议 0.4–0.6s；快切卡点可用 0.25–0.35s |
| 强调反馈（价格跳出/成功提示） | ease-out-back 带过冲 | 300–400ms，过冲 5–10%（庆祝型 15–25%） | text_fx `pop`/`banner` + sfx_fx `pop`/`ding` 同点落位 |
| 错误/警告抖动 | ease-in-out 锐停、零过冲 | 300–400ms，2–3 次摆动 | 谨慎使用；工具片一般不用抖动表意 |

- **距离缩放时长**：位移约 100px 为基准，200px 约 1.3 倍、400px 约 1.6 倍、全屏约 1.8–2 倍。zoom 推近距离大时把 keyframe 间隔拉长，别用同一时长推所有镜头。（源：`reference/timing-easing-tables.md`）
- **常用曲线备忘**（需要写贝塞尔时查）：稳重默认 (0.2, 0, 0, 1)；入场强调 (0.05, 0.7, 0.1, 1)；退场加速 (0.3, 0, 1, 1)；高级感 (0.4, 0, 0.2, 1)；弹跳落定 (0.175, 0.885, 0.32, 1.275)。Remotion 侧用 `Easing.bezier(...)` 同值。（源：`timing-easing-tables.md`）
- **弹簧参数备忘**：标准 刚度 250–350/阻尼 18–24；弹跳 150–250/10–15；很弹 100–200/5–10；柔和 100–150/20–25。Remotion `spring()` 与 ffmpeg 侧手写包络都按此调手感。（源：`timing-easing-tables.md`）

## 迪士尼 12 原则 → 剪辑条文

### 1. 挤压与拉伸（Squash & Stretch）
- 怎么用：落地/撞击瞬间先压扁（宽约 +20%、高约 −20%）再回弹，冲击 30–65ms、恢复 65–130ms，体积守恒（变宽必变矮）。
- 本地对应：text_fx `pop` 已有过冲回弹，可再叠一帧压扁做「砸下来」的价格字；speed_fx 卡点时在落点前 1–2 帧微压。高级感/稳重片慎用，活泼/燃的片子才上。（源：`director/disney-principles.md`）

### 2. 预备动作（Anticipation）
- 怎么用：主动作前先反方向小动一下——放大前先缩 3%、滑入前先退 5–10px、镜头大推前先微拉；预备约 100–200ms、幅度为主动作的 10–20%。观众靠预备预判，动作才不突兀。
- 本地对应：zoom_fx 大推近前加一个反向小 keyframe（1.00→0.97→目标倍率）；transitions `zoomin` 前一镜尾部可微拉。小于 150ms 的微反馈免预备。（源：`disney-principles.md`）

### 3. 舞台调度（Staging）
- 怎么用：一拍只给一个主角：非主角压到 40–60% 不透明度或轻微虚化，主角晚 100–200ms 压轴入场。
- 本地对应：录屏讲解时 zoom 只锁当前讲的 UI 区、其余画面自然退后；highlight 只框正在讲的那一个元素，一次只亮一个框。（源：`disney-principles.md`）

### 4. 直前法与姿态法（Straight Ahead / Pose to Pose）
- 怎么用：先摆关键姿态再补中间（姿态法）适合可控的模板动效；一路画下去（直前法）适合粒子/环境氛围。
- 本地对应：模板批量片（Remotion、zoom_fx plan JSON）一律姿态法——先定 keyframe 姿态再插值；背景辉光、粒子氛围才用连续生成。（源：`disney-principles.md`）

### 5. 跟随与重叠（Follow Through & Overlapping）
- 怎么用：主体停下后，附属物晚 50–150ms 才停，尾随元素错开 100–200ms 依次落定；用弹簧缓动、低刚度 = 拖尾更长。
- 本地对应：标题落定后高亮框晚一拍亮起、字幕行晚一拍淡入；多行文案逐行错峰而非齐刷刷出现。（源：`disney-principles.md`）

### 6. 慢入慢出（Slow In & Slow Out）★ 本表核心
- 怎么用：入场 ease-out、退场 ease-in、画面内移动 ease-in-out、循环用正弦；**空间移动禁用线性**（线性只许进度条/旋转/计时）。
- 本地对应：zoom_fx 的 smoothstep 即 ease-in-out，镜头移动合格；但入场型推近（从无到有亮相）应改快出慢停的手感——缩短前半程、拉长落定段；transitions 的 xfade 本身是线性混合，靠时长与前后镜头运动补缓动感。（源：`disney-principles.md`）

### 7. 弧线运动（Arcs）
- 怎么用：位移路径中点加 5–20px 垂直偏移走弧线（稳重取小、活泼取大）；直线只留给机械感表达。
- 本地对应：zoom_fx 镜头在两 keyframe 间直行插值，长距离平移时在 plan 里加中间 keyframe 垫出弧线，避免「滑轨感」；text_fx `slideup` 可微调横向落点走斜弧。（源：`disney-principles.md`）

### 8. 次级动作（Secondary Action）
- 怎么用：主动作之外加一个幅度 30–50%、晚 50–100ms、换一种缓动的陪衬：卡片落下时影子长大、按钮按下时涟漪扩散。
- 本地对应：zoom 到位后 highlight 框呼吸脉动、价格字 pop 时 sfx `ding` 同步、镜头推近时背景轻微反向漂移（反向运动幅度约主动作 20–30%）。（源：`disney-principles.md`、`choreography.md`）

### 9. 时机（Timing）
- 怎么用：重量决定时长——重（全屏切换/大标题）400–800ms，轻（小图标/提示）100–250ms；情绪决定快慢——紧急 100–200ms、愉快 200–400ms、严肃 600ms 以上。入场比退场长 30–50%。
- 本地对应：转场时长按「切的是什么」选（小元素 0.25s、整场换景 0.5s 起）；卡点剪辑里动作峰值（落点/放大顶点）必须落在 `beat_detect.py` 输出的节拍点上，入场提前量 = 峰值帧 − 入场时长。（源：`disney-principles.md`；节拍对齐为本地适配）

### 10. 夸张（Exaggeration）
- 怎么用：过冲幅度按性格给：活泼 15–25%、燃 20–30%、稳重 0–5%、高级 0%；缩放过冲 10–30%、旋转 ±5–15° 是常用上限。
- 本地对应：价格「不到 3 块」这类钩子字可用 112% 过冲（text_fx `pop` 现值）；功能演示段保持 0–5% 微过冲。错误/警告类零夸张、零过冲。（源：`disney-principles.md`、`timing-easing-tables.md`）

### 11. 扎实造型（Solid Drawing）
- 怎么用：关键帧之间比例一致，缩放与旋转配合出纵深，影子方向与假定光源一致，别让元素「飘」。
- 本地对应：zoom 倍率保持 1.3–1.7x 可读区（本技能既有规矩），同构图前后对比两段 zoom 参数必须完全一致；高亮框描边宽度随 zoom 等比，别忽粗忽细。（源：`disney-principles.md`；本地适配）

### 12. 吸引力（Appeal）
- 怎么用：曲线顺滑、时机讨喜、全片性格一致；杀手是抖动、时机忽快忽慢、急停、所有元素一个样。
- 本地对应：交付前按下方自检表过一遍；同一类元素（所有价格字、所有转场）全片用同一套参数，不要每处另起炉灶。（源：`disney-principles.md`）

## 多元素编排条文

- **主角领队**：主角位移最大、缓动最抓眼；配角各维度都收一档。（源：`choreography.md`）
- **同源入场**：所有元素从同一方向/同一原点进场，方向混杂 = 画面乱。（源：`choreography.md`）
- **错峰预算**：相邻元素间隔 20–100ms（列表 40–60ms、卡片 50–80ms、大场面 100–200ms），**整组错峰总时长 <500ms**；同组同缓动家族，只改开始时间，最后一个可带小过冲收尾。（源：`timing-easing-tables.md`、`patterns/multi-element.md`）
- **退场反序**：入场按阅读序，退场可逆序撤；新旧衔接重叠 100–150ms，眼睛自然跟过去。（源：`patterns/entrance-exit.md`）
- **纵深分速**：前景位移 1.0x 最快、中景 0.5x、背景 0.2x 最慢，视差即纵深。（源：`choreography.md`）
- **情绪选速**：喜悦走弧线+弹跳（200–400ms）、紧迫走直线路+快出（100–200ms）、惊讶径向爆开（150–300ms）、优雅长弧慢行（400–700ms）。钩子段按「惊讶/紧迫」选，功能段按「自信直达」选（200–400ms 直线）。（源：`director/emotion-mapping.md`）

## 剪辑自检表（交付前过一遍）

1. 有没有空间移动用了线性？（zoompan 类匀速推拉即违规；zoom_fx smoothstep 合格）
2. 入场是否 ease-out、退场是否 ease-in、退场是否比入场短？
3. 重要状态变化是不是只有透明度？（必须叠位移或缩放，纯淡入淡出撑不起重点信息）
4. 强调动作有没有预备与跟随？落点是否压在节拍点上？
5. 同一时刻在动的元素是否超过 1/3？错峰总时长是否 <500ms？
6. 主/次/环境三层是否齐全？次级动作是否晚 50–100ms 且换了缓动？
7. 单次移动是否超过画面 1/3 还没有中间关键帧？
8. 全片性格是否一致（同一类元素同一套参数）？第 100 遍看还顺不顺？

## 常见病速诊

| 症状 | 病因 | 修法 |
|---|---|---|
| 像机器人 | 线性缓动、直线路、全员同步 | 换 ease-out、加弧线、错峰 50–100ms |
| 拖沓 | 时长超预算、入场用了 ease-in-out | 按速查表缩时长，入场改 ease-out，错峰压到 500ms 内 |
| 突兀/廉价 | 没预备、没收尾、纯透明度 | 加 100–200ms 预备、50–100ms 落定、叠缩放/位移 |
| 发平 | 只有主动作 | 补次级（影子/高亮/音效）+ 环境层（背景微动） |
| 眼花 | 全员在动、幅度过大 | 1/3 规则、压幅度、非主角压暗、拍间留 100–200ms 呼吸 |
| 没性格 | 全片一个默认缓动 | 定性格（见总纲）并贯穿 80% 动效 |

（源：`reference/troubleshooting.md`、`reference/quality-checklist.md`）

## 取阅文件清单（2026-12-20）

`README.md`；`skills/motion-design/SKILL.md`；`director/` 下 `disney-principles.md`、`core-philosophy.md`、`choreography.md`、`emotion-mapping.md`；`patterns/` 下 `entrance-exit.md`、`multi-element.md`；`reference/` 下 `timing-easing-tables.md`、`quality-checklist.md`、`troubleshooting.md`。未展开：`director/decision-framework.md`、`motion-personality.md`、`narrative-structure.md`、`context-adaptation.md`、`patterns/state-feedback.md`、`patterns/ambient-continuous.md`、`reference/property-selection.md`、`reference/export-and-render.md`（与短视频剪辑相关性弱或已被上表覆盖）。
