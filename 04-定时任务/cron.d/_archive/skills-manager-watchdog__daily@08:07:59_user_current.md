---
id: skills-manager-watchdog
title: 技能管理器面板保活
enabled: true
owner: goal:goal-4
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 08:07:59
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:08:00:00, cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
检查开源技能管理器面板（gjh66699/skills-manager）是否在运行：curl http://127.0.0.1:8899/api/health。若无响应：在 ~/workspace/tools/skills-manager 用 `HOME=/tmp/sm-home python3 hub.py --port 8899 --central ~/workspace/custom-skills` 后台重启（先确保 /tmp/sm-home/.claude/skills 软链指向 ~/workspace/custom-skills），重启后复查 health 并确认技能数。正常运行则不打扰豆干AI；重启失败才在主聊天报告。
