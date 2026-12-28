---
id: xhs-manju-midday
title: 小红书双号漫剧选题·午间增量
enabled: true
owner: goal:goal-6
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 14:56:44
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:14:30:00, cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
按 xiaohongshu_ops 技能「每日漫剧选题流程」做午间增量（先读 ~/workspace/custom-skills/xiaohongshu_ops/SKILL.md 该节与台账）：

1. 查番茄女频等小说榜单自今早以来的变化（新上榜/在读大涨的赛道或作品）。
2. 有实质新信号才交付：补 1 个新候选（改编来源+剧情+角色卡设定+二号文案方向+一号联动角度），用 muse.create_options 给点选按钮（选这个/换一批/等今晚）。没有新信号就不打扰豆干AI，只在台账记一行午间无变化。
3. 豆干AI 点选之前不生成任何图片、不花额度。红线同技能（不写价格/免费无限/引流）。
