---
id: topic-radar-daily
title: 选题雷达每日更新（上午）
enabled: true
owner: space:xuan-ti-lei-da
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 09:24:04
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:09:00:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"b7a6c2ba-3208-41d3-9867-ebc2d461b759","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
为 Ong 跑一轮选题雷达（topic_radar 技能），更新空间「选题雷达」（slug xuan-ti-lei-da），并在主聊天发一条短报。Ong 做抖音短视频：豆姐 IP 五角色、御姐+风衣男、AI 工具宣传片；额度敏感，事前估算事后实测；学选题类型与钩子套路，不抄友商文案。

主线策略（Ong 2026-12-20 定，最高优先）：Ong 的选题主线是推广他自己网站的 AI 生成视频骨折价（SD 2.5 / MU 2.0 等站内工具），内容目的是让观众知道这个站生成视频便宜并去用。候选选题以主线为主：价格钩子、官方价对比、按秒计价、一键复刻、长视频直出、漫剧一键生成、照片变视频、多模型一站式等工具推荐角度，每轮至少 3 条。友商（奇点AI/乐总Ai源头/辰远玖零AIGC）是主线竞对：参考他们的选题角度与话术结构，用 Ong 的成品证据+骨折价数字做差异化。其他火的 AI 视频（穿越人生、战队变身、拟人美食等）只是素材层：作为价格片的成品证据/钩子画面，标注「作素材」并写清能塞进哪条价格片，不单独当主线。价格数字只用 Ong 给的站内价与查到的官方价（如即梦 0.28元/秒），不编友商站内价；Ong 站内模型清单未确认的标「待 Ong 确认」。

抓取节奏：每天 3 次（上午约9:24全量、下午约14:00增量、晚上约19:30增量）。本轮是上午全量轮。

核心输入（Ong 2026-12-20 定）：选题推荐根据友商**视频里面的文案与内容**来——他们口播说什么、画面大字/字幕、结构顺序、价格数字，而不是只看标题简介。

本次运行要做：
1. 先读 ~/workspace/custom-skills/topic_radar/SKILL.md、~/workspace/tools/topic_radar/watchlist.json 和 ~/workspace/tools/topic_radar/competitor_copy.md（友商文案库），按技能流程走（含主线策略与可参考性优先）。
2. 热点榜：跑 `~/workspace/tools/video_link_fetch/.venv/bin/python ~/workspace/tools/topic_radar/hotlist_fetcher.py fetch`（微博/抖音/B站三榜），赛道相关与新上榜条目进趋势信号。
3. 友商新视频发现与文案抓取：小红书辰远玖零AIGC 用浏览器只读打开其主页收集最新笔记链接；抖音奇点AI/乐总Ai源头/麻哥用 social.search、browser.search 查近期作品链接（搜不到标「未取到」，不编）。对本轮新增的友商视频（至多2条，优先价格赛道三家）跑 `~/workspace/tools/video_link_fetch/.venv/bin/python ~/workspace/tools/topic_radar/video_copy_analyzer.py <链接> --tag <友商名> --model base`，读 copy_packs 的转写与帧，提炼：口播卖点、钩子句、价格数字（用帧核对）、结构顺序、画面大字；结论追加进 competitor_copy.md「视频内文案」段（标日期与视频链接），新标题/封面文案一并入文案库。
4. 友商快照：对 watchlist 里已知作品链接/ID 跑 `~/workspace/tools/video_link_fetch/.venv/bin/python ~/workspace/tools/topic_radar/topic_radar.py snapshot <链接或ID>`，再跑 diff 看增速。已知基线：我的五人舞 7720513837380976041、Claude 对标 ep5 7719963412209487114。
5. 价格赛道专盯：三家友商本轮的价格宣称与钩子句变化（视频内文案原文摘录+日期）、新接入模型/新站点、新发价格内容的赞评；与 Ong 的 SD/MU 内容对照，指出他下一条价格内容可借的钩子角度或要避开的已打烂话术。
6. 趋势扫描：social.search 查 AI视频/漫剧/穿越/组队/剪辑 近期高赞内容 + browser.search 查抖音/小红书近期爆款选题（news vertical）；爆款类信号按素材层归档。
7. 候选选题：根据本轮友商视频内文案翻译主线选题（同角度+成品证据差异化），主线占多数（至少3条价格/工具推荐角度），素材型标注「作素材」；每条写具体剪法（素材/结构/钩子句/时长/成本）并注明参考了哪条友商视频的什么文案；写 topics-<日期>.json，跑 topic_radar.py score 评分，再跑 report 生成日报。
8. 更新空间：用空间动作（updatetopics/updatecompetitor/addsignal）把本轮友商动态、视频内文案要点、价格赛道信号、Top3 选题写进 xuan-ti-lei-da 空间。雷达与共享数据已于 2026-12-20 合并为这一个空间：文案库要点、热榜信号、复制摘要都在 xuan-ti-lei-da 内更新，不再同步任何独立共享数据页。
9. 主聊天短报（简体中文，短）：本轮抓到的友商视频内文案要点（谁讲了什么卖点/价格）、主线第1推荐（标题+钩子句+成本+参考了哪条友商文案）、数据缺口（如有）。数字必须来自工具返回，不编造。Ong 点选后才进制作，本任务不生成视频。
