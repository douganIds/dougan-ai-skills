---
id: xingli-recreate-kickoff-dec25
title: 25日开拍：星黎五AI鸟巢复刻
enabled: true
owner: goal:ai
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-12-25T00:30:00
delivery:
  - chat_id: d64dadd9-7d30-42d4-9c36-cf8b58e97fd2
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"d64dadd9-7d30-42d4-9c36-cf8b58e97fd2","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
开拍 Ong 已授权的复刻视频：星了个黎《五个 AI，奇迹触发》复刻版。Ong 2026-12-19 15:04 确认「根据原视频复刻吧，用我的场景，我的角色」。

开工前先读：
- ~/workspace/video-projects/recreate-xingli-five-ai/复刻剧本-五个AI奇迹触发.md（锁定规格）
- ~/workspace/video-projects/recreate-xingli-five-ai/25日生成指令包.md（分段提示、锚点顺序、验证清单、额度账）
- ~/workspace/custom-skills/short_video_production/SKILL.md（制作规范）

锁定规格：按原片逐段复刻节奏约33秒；场景=北京鸟巢（国家体育场）前广场夜景；角色=豆姐C位，左橙发洛丽塔+蓝发女仆，右紫发国风少女+白发精灵；横屏16:9（1920×1080）；无字幕，画面不带任何文字/字母/招牌/横幅字样；白发精灵裙身只留银链、无字母；原BGM整轨保留（同目录 原片BGM.mp3），发布版响度-14 LUFS、安全峰值。锚点在同目录 anchors/，构图参考=鸟巢五人合体-16比9构图参考.webp。原片参考在 ~/workspace/tools/video_link_fetch/downloads/douyin_7714139635076697359/video.mp4（只作复刻参考，不得原样发布）。

做法：
1. 先查额度（/opt/hatch/bin/subscription-status status），记录开工前周额度百分比。
2. 按指令包分3段生成（登场独舞→组合→五人群舞定格），每段按锚点顺序传图；每段生成后抽帧验脸、服装锚点、站位、鸟巢背景、无文字，合格再续下一段；不合格重生该段并记录。
3. 若视频生成仍被上限拒绝（video_daily_budget_exhausted 之类），停下并如实报告 Ong，不要反复重试烧额度。
4. 三段拼成片后整轨对齐原BGM，响度修到-14 LUFS；按验证清单实测：ffprobe规格、抽帧检查、BGM相关性、响度与峰值。
5. 成片后复查额度，算出本条实测消耗点数。
6. 把成片文件和验证结果、实测额度一起交付 Ong（简体中文、短、数字先行），并记到 goal_15d32df06dc4 时间线。发布包（封面/文案）只准备不发布，等 Ong 确认。
