---
id: xhs-manju-midday
title: 小红书双号漫剧选题·午间增量
enabled: true
owner: goal:goal-6
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 12:00:00
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: zh-CN
---
按 xiaohongshu_ops 技能「每日漫剧选题流程」做中午增量（先读 ~/workspace/custom-skills/xiaohongshu_ops/SKILL.md 该节与台账）：

1. 自动扫榜查番茄女频等小说榜单自今早以来的变化（调用 web-novel-writing 扫榜模式，新上榜/在读大涨的赛道或作品，汇报带扫榜依据）。
2. 有实质新信号才交付：补 1 个新候选（独立单篇、非连载；话题自动轮换不重复上一条，结婚相关近期避开，优先非婚恋钩子），直接在主聊天简报一句+ muse.create_options 点选按钮（选这个/等下午）。双号漫剧空间已不存在，不要调用其 action。没有新信号就不打扰豆干AI，只在台账记一行中午无变化。
3. 豆干AI 点选之前不生成任何图片、不花额度。红线同技能（不写价格/免费无限/引流；二号发帖包不要「互动：」行、不要结尾互动提问，正文到剧情结束直接接标签）。
