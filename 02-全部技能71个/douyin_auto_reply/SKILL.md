# 抖音自动回复（douyin_auto_reply）

豆干AI 抖音账号（豆干ai，ID 27866189813）的评论自动回复技能：盯新评论、分类计票、出回复草稿、按批准发送、台账防重复。2026-12-21 豆干AI 定：「准备帮我自动回复抖音，技能封装到豆干ai工作台」。

## 链路（实测结论，先读这段）

- **官方 CLI**：`douyin-open-cli` **1.0.12**（2026-12-21 按抖音官方安装指南装好，SHA-256 校验通过）。命令树实测：`auth`（登录/状态/退出）、`video list/parse/text`（作品列表与文案）、`user favorites`、`self update`。**没有查评论、回评论的命令**，授权范围只有 user_info、user.video.list.info、user.video.engagement.records。所以 CLI 只负责登录态、作品盯守和互动数据，评论发送不走它。
- **评论读取与发送**：走抖音创作者中心浏览器路线（2026-12-19 已实测：读到真实评论、发出批准回复并刷新确认可见）。Muse 读评论导出文件 → 本技能脚本分类出草稿 → 豆干AI 批准 → Muse 在创作者中心逐条发送 → 回填台账。
- **官方开放平台 API**（item.comment）是远期路线：需豆干AI 注册开发者应用并申请权限，客户端已备在 `~/workspace/tools/douyin_official_api/`，未接真实凭证。

## 登录（CLI）

- 二进制：`~/.local/bin/douyin-open-cli`；配套 Skill 在 `~/workspace/custom-skills/douyin-open-cli/`（安装器管理，勿手改）。
- 授权目录按账号分开：`~/.config/douyin-open-cli-auth/<账号键>/`（700 权限），config.json 的 accounts 里登记，脚本按 active_account 自动选目录（`switch-account <键>` 切换）。2026-12-21 首装时默认目录设备注册失败（AUTH_DEVICE_UNAVAILABLE），换固定目录后发码成功；begin/complete/业务命令必须用同一账号的目录。目录含未加密 token 与私钥，不进仓库、不进共享、不外发。
- 账号绑定（2026-12-21 豆干AI 定）：自动回复改绑另一个抖音号（配置键 account-2），2026-12-21 11:17 创作者中心确认：昵称「豆干聊ai工具领取」，抖音号 38816009994，已写入 config.json。主号豆干ai（27866189813）的 CLI 登录单独保留在 dou-gan-ai 目录，已验证切换结构后登录仍有效。换号需新号扫两个码：CLI 登录码 + 创作者中心网页码。创作者中心站内点击可能不响应，评论页用直达地址 `https://creator.douyin.com/creator-micro/interactive/comment?item_id=<作品编号>`。
- 扫码流程：`auth login --begin` → 把返回的 `qr_image_path` PNG 展示给豆干AI（附官方 CLI 使用说明链接）→ 等他回复「已确认」→ 按 `retry_after_seconds` 串行 `auth login --complete`，不并发轮询、不重复请码。pending 不算登录成功；`auth status` 确认 `logged_in: true` 才算通。
- 更新：`douyin-open-cli self update --check` / `self update`（macOS/Linux）；普通命令每 24 小时自动查新版。

## 回复流程（每轮）

1. **取评论**：创作者中心打开目标作品评论区，导出/整理为 CSV 或 JSON（字段 comment_id、user、text、video_title，可选 has_reply）。CLI 登录后先 `python3 scripts/auto_reply.py videos` 看新作品与互动，确定本轮处理哪几条。
2. **出草稿**：`python3 scripts/auto_reply.py draft <comments.csv>` → `state/draft-<时间>/drafts.csv` + `tally.json`（分类计票）。脚本自动跳过：自己账号的评论、已回复的、台账里回过的（comment_id 与「评论者+原文+作品」指纹双重去重，创作者中心拿不到真实 comment_id 时靠指纹防重复）。
3. **批准**：全自动模式下白名单类别自动批准（负面/广告标人工）；半自动模式下把草稿清单发豆干AI，他批准的条目把 `approved` 改 yes。两种模式发送后都逐条汇报原文。
4. **生成队列**：`python3 scripts/auto_reply.py queue <drafts.csv>` → `state/send_queue.json`。限速：每小时 ≤600 条、条间隔 ≥6 秒、每日 ≤4000 条（2026-12-21 豆干AI 定版）（config.json 可调）。
5. **发送**：Muse 用浏览器在创作者中心逐条发送队列里的回复，发送后刷新确认可见，逐条 `python3 scripts/auto_reply.py mark-sent <comment_id> --reply "<原文>" --user "<评论者>" --text "<评论原文>" --video "<作品名>"` 记台账（同时登记指纹并把已发条目从 send_queue.json 摘除）。任何一条发送结果不确定，先查实际状态再决定，不盲目重发。
6. **汇报**：本轮发了几条、计票变化（Pick/100/A-B-C）、转人工几条及原因。用实测数字，不估算。

## 分类与模板

分类（scripts/auto_reply.py）：`tool_price`（问价格/免费）、`tool_where`（问入口/链接）、`tool_how`（问工具/教程）、`pick_vote`（Pick 五人角色）、`sequel_100`（扣100/催更）、`new_pair_vote`（A/B/C 投票）、`transform_pace`（变身节奏反馈）、`praise`、`question`、`request`（「来一个/蹲一下」类催更请求）、`emoji`（纯表情评论，如 [看][看][看]）、`other`、`negative`（转人工）、`spam`（转人工，可删评）。模板每类 2–3 条轮换，避免同文案连发。

## 模式与红线

- **全自动（full，2026-12-21 豆干AI 定：「这个自动帮我回复」）**：白名单类别自动批准发送（praise/pick_vote/sequel_100/new_pair_vote/tool_price/tool_where/tool_how/transform_pace/question/request/emoji/other），负面/广告永远转人工。发送后逐条向豆干AI 汇报原文并记台账；他随时可喊停或切回半自动（semi，只发批准原文）。
- 只回复**自己账号作品下**的评论；不去别人视频下刷评论，不群发广告，不自动点赞/关注/私信。
- 回复文案红线（2026-12-21 豆干AI 定：「不要有链接等等」）：**不放任何链接/网址、不写域名、不引导私信/加微信等站外联系**，问入口只介绍工具本身；脚本在入队时硬拦截含链接/引流词的草稿转人工。不说完全免费、不编价格数字（config `confirmed_prices` 为空时只说「比官方价低很多/一杯奶茶钱上下」类已定口径）。价格实锤数字等豆干AI 确认站内实价后再写入模板。
- 不绕验证码、不破解登录；创作者中心登录失效时停下来请豆干AI 扫码，不硬闯。
- 频率宁慢勿快：新账号互动量小（2026-12-19 全部作品仅 3 条评论），量小的时候半自动逐条过目最稳；评论量涨起来再谈放宽限速。

## 文件

- `scripts/auto_reply.py`：分类/草稿/队列/台账/CLI 盯守（draft、queue、mark-sent、videos、status）。
- `config.json`：模式、白名单、限速、入口话术、已确认价格表（空=不报数字）。
- `state/`：台账 ledger.json、草稿与发送队列（运行时生成，不共享）。
- 旧工具 `~/workspace/tools/video_link_fetch/comment_assistant.py` 保留作离线分类备用，本技能脚本为其升级版（新增工具类问题分类与发送队列）。

## 实测记录

- 2026-12-21：CLI 1.0.12 安装与命令树核查完成；首装设备注册失败、换授权目录后发码成功。脚本离线实测：15 条样本（自己的评论自动跳过）→ 14 条草稿，工具三类、投票、负面、广告分类全对；批准 2 条入队、台账标记与状态统计正常。
- 2026-12-21 11:02：扫码登录成功（complete 返回 success，auth status 有效、无缺失 scope，access token 到当日 17:02 自动续期）。`video list` 实测拉通：最近作品《送你的圣诞礼物》7 赞 3 藏 0 评论；有评论的只有《抱抱我舞蹈》2 条、《猜猜最后一位是谁》2 条（与 12-19 记录一致，疑似均已回复）。创作者中心逐条核对回复状态进行中；有未回复评论时走草稿→批准→发送→刷新确认全链路。
- 2026-12-21 11:19 首条真实试发成功：账号「豆干聊ai工具领取」（38816009994）《image2.6生图御姐限时返场》下乐·鱼「这什么软件」→ 回复「就是用AI工具生成的，生图生视频都能做。下一条我把过程拆开讲，蹲一下。」发送后刷新确认可见，台账已记（c_trial_1）。限速定版：600条/小时、间隔6秒、4000条/天（豆干AI 当日多次调整后定）。CLI 评论数含回复（公开页评论数=主评论+回复），核对未回复以创作者中心为准。开放平台接口申请已启动（材料包在目标 goal-3/files），审核期间网页路线继续。
- 2026-12-21 11:28 剩余评论核查与队列备好：《黛玉也有发愁的时候，猴哥来解决》公开页实测 1 条主评论（豆喵「[看][看][看]」，未回复）；连同《image2.6生图御姐限时返场》km李景天「来一个噢[比心]」共 2 条待发，回复已生成入队（state/send_queue.json，request/emoji 分类，无链接检查通过）。同轮修复：mark-sent 同步摘除已发队列条目、新增评论指纹去重（乐·鱼试发条目已补登记，复测草稿正确跳过）、新增 request/emoji 分类与模板。开放平台 11:18 的登录二维码已过期，继续申请前需刷新新码。
