---
id: skill-hub-link-renewal
title: 技能安装包链接自动续期
enabled: true
owner: goal:goal-4
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-12-21T07:53:37
  every: 36h
delivery:
  - chat_id: 4df0f2d2-ab40-49db-9667-463c4534a8bd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"4df0f2d2-ab40-49db-9667-463c4534a8bd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
自动续期豆干AI技能安装包的下载链接（豆干AI 2026-12-19 要求链接自动延长；2026-12-24 定：原「技能与脚本中心」空间已不存在，下载入口已在豆干AI工作台重建）。存储链接最长 48 小时，本任务每 36 小时跑一次，保证下载链接不断档。

每次运行做四件事：
1. 重新打包安装包（让新技能/脚本更新自动进包）：运行已备好的打包脚本 ~/workspace/proactivity/2026-12-20-skill-hub-sync/build_pack.py（它从真源复制全部技能/脚本/工具骨架、做密钥与手机号扫描、zip 并打印字节数/文件数/md5），运行前先核对脚本清单与 ~/workspace/shared/REGISTRY.md 是否一致，REGISTRY 新增条目时先把对应文件加进脚本再打包。排除 .write-lock、__pycache__、models/、voices/、模型权重、媒体、字体文件、cookie 与真实状态数据；真实密钥值不许进包，环境变量名可以。产物 zip 为 ~/workspace/your_files/豆干AI技能脚本中心-安装包.zip。
2. 上传续期：运行 /opt/hatch/bin/remote-storage upload-file --path ~/workspace/your_files/豆干AI技能脚本中心-安装包.zip，拿到新 url 和 expires_at。
3. 同步更新：把新链接和到期时间（换算成 Asia/Shanghai）写进 ~/workspace/shared/安装包链接.md；再用工作台（slug dou-gan-ai-gong-zuo-tai）的 upsertspaces 动作更新空间入口卡「技能安装包下载」（slug ji-neng-an-zhuang-bao-xia-zai）和「技能与脚本中心（已并入工作台）」（slug ji-neng-yu-jiao-ben-zhong-xin）的 url 与 statusText（到期时间+自动续期说明），并用 updatestatus 动作更新总览状态卡 key=skill-pack-backup-link（标题「技能安装包下载入口」，value 含到期时间与技能/文件数，detail 含新链接）；更新后用 getdashboard 回读核验两张入口卡和状态卡都是新链接。不要再尝试更新已不存在的 ji-neng-yu-jiao-ben-zhong-xin 独立空间，也不要做 base64 内嵌主下载。
4. 汇报：在本聊天告诉豆干AI新下载链接和到期时间、打包的技能数/文件数/字节数，并说明工作台「技能安装包下载」入口已同步更新（回读核验结果）。

如果上传失败，汇报失败原因和上次链接的到期时间，不要编造链接。不要删除旧链接文件以外的任何东西。
