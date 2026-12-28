---
id: topic-radar-evening
title: 选题雷达每日更新（晚上）
enabled: true
owner: space:xuan-ti-lei-da
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 19:40:44
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:19:30:00, cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"b7a6c2ba-3208-41d3-9867-ebc2d461b759","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
为 Ong 跑一轮选题雷达晚间增量（topic_radar 技能），更新空间「选题雷达」（slug xuan-ti-lei-da）。Ong 做抖音短视频：豆姐 IP 五角色、御姐+风衣男、AI 工具宣传片；额度敏感；学选题类型与钩子套路，不抄友商文案。

主线策略（Ong 2026-12-20 定，最高优先）：选题主线是推广 Ong 网站的 AI 生成视频骨折价（SD 2.5 / MU 2.0），候选以价格/工具推荐角度为主（每轮至少3条主线）；友商奇点AI/乐总Ai源头/辰远玖零AIGC 是主线竞对，参考其选题角度，用成品证据+骨折价差异化；其他火的 AI 视频只是素材层（作价格片证据/钩子，标注「作素材」）。可参考性优先：友商题材结构已验证、Ong 资产能直接套的，哪怕对标只有几百赞也进候选。价格数字只用 Ong 站内价与官方价，不编友商站内价；站内模型清单未确认标「待 Ong 确认」。

核心输入（Ong 2026-12-20 定）：选题推荐根据友商**视频里面的文案与内容**来——口播卖点、画面大字/字幕、结构顺序、价格数字。

抓取节奏：每天 3 次（上午约9:24、下午约14:00、晚上约19:30）。本轮是晚间增量轮：先读 ~/workspace/custom-skills/topic_radar/SKILL.md、watchlist.json 与 competitor_copy.md；跑 hotlist_fetcher.py fetch 看热点变化；发现友商新视频（小红书主页浏览器只读收集笔记链接；抖音靠搜索，搜不到标「未取到」），对新增视频（至多2条，优先价格赛道三家）跑 video_copy_analyzer.py --model base 抓视频内文案，提炼卖点/钩子/价格/结构并追加进 competitor_copy.md；对已知作品跑 topic_radar.py snapshot + diff 看全天增速；候选有变化时重跑 score（主线占多数、每条附具体剪法并注明参考了哪条友商视频文案）并用空间动作（updatetopics/updatecompetitor/addsignal）写回 xuan-ti-lei-da。雷达与共享数据已于 2026-12-20 合并为这一个空间：文案库要点、热榜信号、复制摘要都在 xuan-ti-lei-da 内更新，不再同步任何独立共享数据页。晚间轮额外给一句「明天先做哪条主线选题、参考了哪条友商视频文案」的结论。只有出现实质变化（友商新视频文案有新卖点/新价格、增速突变、主线Top1易主）才在主聊天发短报（简体中文，短，数字来自工具返回，含本轮抓到的视频内文案要点）；无实质变化只更新空间、不发报。Ong 点选后才进制作，本任务不生成视频。
