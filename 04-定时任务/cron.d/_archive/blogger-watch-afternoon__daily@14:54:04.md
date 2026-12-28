---
id: blogger-watch-afternoon
title: 博主观察中心·下午采集
enabled: true
owner: goal:goal-9
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 14:54:04
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:14:30:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
博主观察中心采集轮（下午）。先读 ~/workspace/custom-skills/blogger_watch/SKILL.md 和 ~/workspace/blogger-watch/README.md、博主名单.md、创意库.md。

任务：
1. 用已扫码登录的抖音号（浏览器默认profile的登录态），按 human_browse 拟人节奏浏览：搜索「AI广告」「AI剪辑」「创意变装」「AI教程」等词（每轮轮换2-3个词，与上午轮错开）+ 推荐流，找近期（7天内优先）创意广告/创意AI剪辑作品，不用爆火，中腰部可复刻优先（赞数千到数万级）。
2. 只看不互动：不点赞、不关注、不评论、不私信。不批量刷，单轮浏览不超过约20分钟；遇验证码/登录失效就停，报告需要豆干AI重新扫码。
3. 新候选登记到 ~/workspace/blogger-watch/inbox/候选-YYYY-MM-DD.md：博主/标题/链接/赞藏评转（取不到标未取到）/一句话创意点/为什么适合二创。已登记或已拆过的跳过（查创意库和inbox去重）。
4. 博主名单里已有博主的新作，优先登记。
5. 报告到主聊天：本轮新增候选编号清单（标题+数据+创意点），推荐最值得拆的1-2条及理由，等豆干AI挑。没有新候选就简短说一句。不要自行深拆未挑中的候选。
