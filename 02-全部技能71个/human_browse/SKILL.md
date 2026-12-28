# 拟人浏览（human_browse）

访问小红书/抖音/视频号主页、笔记、视频时，模拟真人浏览节奏：滑动、停留、回看、冷却，避免机械式高频访问触发平台风控，也让采集行为更接近正常使用。
**触发条件：任何需要打开平台主页/作品页/视频页的任务（小红书运营分析、选题雷达友商核查、竞品文案分析），开始前自动启用本技能**（豆干AI 2026-12-20 定）。

## 开源调研结论（2026-12-20，GitHub API 实测）

- 成熟的「拟人技能」成品很少，多为小项目：cloakbrowser-skill（★14，MIT，Claude 技能封装 CloakBrowser 隐身 Chromium）、talaria（★1，Playwright 隐身技能）、hyper-cloaking（★1，真人节奏隐身技能）、Paldom/playwright-stealth（★0，Agent Skills 隐身包）。可参考，不直接主力。
- 成熟库：Xetera/ghost-cursor（★1649，MIT，拟人鼠标轨迹）、ghost-cursor-playwright（★101，MIT，贝塞尔轨迹+过冲+随机点击点）、humanpace（Python，贝塞尔+打字节奏）。Muse 的浏览器任务不走自有 Playwright，故吸收其节奏原则自建本技能 + `scripts/humanize.py`。
- CloakBrowser（C++ 改版 Chromium）是隐身浏览器路线；Muse 自带浏览器已处理常规检测，不另装。

## 拟人浏览规范（每次访问执行）

### 滑动
- 不整页跳滚：分多段小步下滑，速度先快后慢（手指惯性），段间停 0.4–1.5 秒；用 `humanize.scroll_steps()` 生成步进。
- 列表页滑 2–4 屏就停下「看」一会儿；偶尔回滑半屏再继续（真人会回看）。
- 到底判断：连续两屏无新内容才算到底，不反复快速滚到底。

### 停留与阅读
- 点开笔记/视频后先停留：图文按字数估阅读时长（每秒 6–10 字，`humanize.dwell_seconds`）；视频至少看 4–12 秒再离开，不秒开秒关。
- 封面/标题扫读节奏：每条停 0.8–2 秒，不瞬间扫完一整页。

### 访问节奏
- 等待时间随机化（对数正态，`humanize.human_wait`），禁止固定间隔连点。
- 连续访问多个主页/作品时，目标之间冷却 6–15 秒起、越往后越久，偶尔长歇 30–90 秒（`humanize.session_cooldown`）。
- 单次会话上限：同一平台连续核查 ≤10 个主页或 ≤30 条作品，超了就停，下轮再续。
- 顺序随机化：不要按固定顺序逐个点同一账号的作品，穿插间隔。

### 账号安全（硬规则）
- 只读公开数据；不点赞、不评论、不关注、不私信（除非豆干AI 明确要求且内容经他核准）。
- 豆干AI 的小红书主号限流恢复期：不用登录态做采集，游客视角或小号只读；抖音同理低频。
- 出现登录墙/验证码/访问频繁提示：立即停，不硬闯，记录后换路线（等豆干AI 发链接或扫码）。

## 与其他技能的接线

- xiaohongshu_ops：周复盘与主页核查前启用本技能。
- topic_radar：友商主页核查、竞品视频打开前启用本技能。
- 浏览器任务（browser.browse）：在任务说明中写明「拟人节奏：分段慢滑、停留阅读、随机间隔」，由浏览器执行。
- 脚本采集：`from humanize import human_wait, scroll_steps, dwell_seconds, session_cooldown`（路径 ~/workspace/custom-skills/human_browse/scripts/）。
