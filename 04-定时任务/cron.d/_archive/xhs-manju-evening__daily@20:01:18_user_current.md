---
id: xhs-manju-evening
title: 小红书双号漫剧选题·晚间增量
enabled: true
owner: goal:goal-6
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 20:01:18
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:19:40:00, cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
按 xiaohongshu_ops 技能「每日漫剧选题流程」做晚间增量（先读 ~/workspace/custom-skills/xiaohongshu_ops/SKILL.md 该节与台账）：

1. 查小说榜单晚间变化；汇总今天候选的点选状态（已选/未选）。
2. 交付晚间简报：榜单新信号（如有）、今天候选状态、明日预告赛道（1–2 个方向）。有新爆款赛道可补 1 个候选并用 muse.create_options 给点选按钮；没有新信号时简报一句带过，不催点选。
3. 豆干AI 点选之前不生成任何图片、不花额度。红线同技能。
