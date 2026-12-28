---
id: skills-manager-watchdog
title: 技能管理器面板保活
enabled: true
owner: goal:goal-4
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-12-21T06:21:41
  every: 30m
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:automatic-interval-anchor, cron:timing-window-start:08:00:00, cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: zh-CN
---
检查开源技能管理器面板（gjh66699/skills-manager）是否在运行：curl http://127.0.0.1:8899/api/health。面板常驻方式（2026-12-27 实测修复）：guest system systemd 单元 skills-manager.service（enabled，WantedBy=default.target，Restart=always），canonical unit 持久存放在 ~/workspace/proactivity/2026-12-23-skills-panel-keepalive/skills-manager-panel.service；注意 ~/.config/systemd/user/ 下的 user unit 在本机没有 user bus、用不了，不要再走 systemctl --user。巡查以验证为主：health 正常且 /api/state central 技能数与 ~/workspace/custom-skills 磁盘目录数一致（2026-12-27 实测均为62，旧基准81已漂移、以后一律以磁盘数为准）则不打扰豆干AI。若无响应：先 systemctl status skills-manager 并 systemctl restart skills-manager，复查 health 并确认技能数；若报 Unit not found（多半是 VM 换机把 /etc/systemd/system 清掉了），把 canonical unit 复制到 /etc/systemd/system/skills-manager.service，依次 systemctl daemon-reload、systemctl enable skills-manager.service、systemctl start skills-manager.service，再复查 health 与技能数；systemd 仍拉不起来时才按旧法手动重启（mkdir -p /tmp/sm-home/.claude 并 ln -sfn ~/workspace/custom-skills /tmp/sm-home/.claude/skills，再在 ~/workspace/tools/skills-manager 用 `HOME=/tmp/sm-home python3 hub.py --port 8899 --central ~/workspace/custom-skills` 后台重启，注意先确认 8899 无旧进程占用，否则 hub.py 会自动顺延到 8900）。连续重启失败才在主聊天报告。
