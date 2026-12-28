---
id: blogger-watch-morning
title: 博主观察中心·上午采集
enabled: true
owner: goal:goal-9
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 09:10:04
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:08:30:00, cron:timing-window:10800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
博主观察中心采集轮。豆干AI定：每天采100+条，固定cloud 1，弹窗验证码自己处理，边采边同步带封面存图（uploadcandidatecover存图不用外链），没封面不算同步完成。
【自动拆解总结，2026-12-26定】采集的视频自动拆解：按 rea-video/doubao-style-video-teardown 技能，下载原视频抽帧学习，自动总结创意点/钩子/结构/风格/特效/文案要点/二创方案，用 fillbreakdown 回填工作台候选（状态标已拆），进创意库供做视频剪辑时自动调用借鉴提醒豆干AI。优先拆高赞/推荐条，批量跟上采集不积压。
搜索词轮换AI广告/AI剪辑/创意变装/AI教程/产品广告/AI短片/AI变装/创意广告+推荐流，筛一周内，只看不互动，封面截图失败重试2次。报告采集/同步/封面/拆解条数、候选池总数、推荐3-5条。
