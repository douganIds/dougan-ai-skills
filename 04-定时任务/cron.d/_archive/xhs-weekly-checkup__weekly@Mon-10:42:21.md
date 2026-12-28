---
id: xhs-weekly-checkup
enabled: true
owner: space:xiao-hong-shu-yun-ying-fen-xi
execution:
  kind: space_action
  slug: xiao-hong-shu-yun-ying-fen-xi
  action: refreshWeekly
  args: {}
mode: task
schedule:
  kind: weekly
  timezone: Asia/Shanghai
  time: 10:42:21
  dow: [Mon]
metadata:
  tags: [cron:timing-window-start:10:00:00, cron:timing-window:7200s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
Invoke the web artifact's published scheduled action and retain its run history.
