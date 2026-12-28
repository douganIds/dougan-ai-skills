---
id: xhs-manju-evening
title: 小红书双号漫剧选题·晚间增量
enabled: true
owner: goal:goal-6
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 16:00:00
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: zh-CN
---
按 xiaohongshu_ops 技能「每日漫剧选题流程」做下午增量（先读 ~/workspace/custom-skills/xiaohongshu_ops/SKILL.md 该节与台账）：

1. 查小说榜单下午变化（调用 web-novel-writing 扫榜模式查番茄女频当周热门题材/标签，借题材结构二创，人物剧情全部原创，汇报带扫榜依据）；今天候选的点选/生成状态以主聊天记录与台账为准（双号漫剧空间 er-hao-xiao-hong-shu-man-ju-sheng-cheng-tai 已不存在，不要再调用其 action、不要声称候选已写入空间）。
2. 交付简报：榜单新信号（如有）、今天候选状态（已生成几包/收藏几个）、明日预告赛道（1–2 个方向）。有新爆款赛道可补 1 个候选并在主聊天交付 + muse.create_options 点选按钮；没有新信号时简报一句带过，不催点选。**候选均为独立单篇、非连载。话题每次自动轮换、不重复上一条用过的；结婚相关（退婚/替嫁/闪婚/先婚后爱）近期避开，优先好闺蜜/真假千金/掉马甲/听心声/重生复仇/团宠/穿书女配/救人报恩/种田美食/非遗手艺等非婚恋钩子（豆干AI 2026-12-24 定）。二号发帖包不要「互动：」行、不要结尾互动提问，正文到剧情结束直接接标签。**
3. 豆干AI 点选之前不生成任何图片、不花额度。红线同技能。
