---
id: er-hao-man-ju-daily-refresh
enabled: true
owner: space:er-hao-xiao-hong-shu-man-ju-kong-jian
execution:
  kind: space_action
  slug: er-hao-xiao-hong-shu-man-ju-kong-jian
  action: refreshDaily
  args: {}
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 09:24:04
metadata:
  tags: [cron:timing-window-start:09:00:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"d2817cdf-c1a5-43df-97c5-5125d37b7eef","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
Invoke the web artifact's published scheduled action and retain its run history.
