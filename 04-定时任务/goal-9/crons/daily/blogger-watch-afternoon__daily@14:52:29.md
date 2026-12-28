---
id: blogger-watch-afternoon
title: 博主观察中心·下午采集
enabled: false
owner: goal:goal-9
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 14:52:29
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:13:30:00, cron:timing-window:10800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
博主观察中心采集轮（下午）。豆干AI要求：采集时间每天不固定（开工前随机等待0-90分钟，sleep实现，等待期间不访问抖音）；每轮采几十条候选（目标30-50条）；模拟真人使用、不要太频繁——每条视频停留看完或看大半再滑，搜索词之间休息刷推荐流或停顿，单轮45-75分钟低密度，采不够宁可少采不加速赶量。若今天 inbox 已有30条以上候选（比如刚手动大采过），本轮降为轻量轮：只刷推荐流+1-2个词，补几条新的即可，不硬凑数。先读 ~/workspace/custom-skills/blogger_watch/SKILL.md 和 ~/workspace/blogger-watch/README.md（含拟人节奏细则）、博主名单.md、创意库.md。

任务：
1. 用已扫码登录的抖音号（浏览器默认profile登录态），human_browse拟人节奏。搜索词池轮换：「AI广告」「AI剪辑」「创意变装」「AI教程」「产品广告」「AI短片」「AI变装」「创意广告」，每轮跑4-5个词（与当天其他轮错开）+ 推荐流。每词筛一周内、慢慢翻，找近期创意广告/创意AI剪辑，中腰部可复刻优先（赞数千到数万，爆火也可收），不要纯卖课/纯搬运。
2. 只看不互动：不点赞、不关注、不评论、不私信。遇验证码/登录失效就停，报告需要豆干AI重新扫码。
3. 候选登记到 ~/workspace/blogger-watch/inbox/候选-YYYY-MM-DD.md（追加不覆盖）：博主/标题/链接/赞藏评转（取不到标未取到）/一句话创意点/为什么适合二创。查创意库和inbox去重。博主名单已有博主新作优先。
4. 报告到主聊天：本轮新增条数+分组编号清单，推荐最值得拆的3-5条及理由，等豆干AI挑。不自行深拆未挑中的。
