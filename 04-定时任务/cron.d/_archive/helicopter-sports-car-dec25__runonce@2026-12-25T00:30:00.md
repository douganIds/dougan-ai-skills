---
id: helicopter-sports-car-dec25
title: 25日续拍直升机送跑车
enabled: true
owner: goal:goal-5
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-12-25T00:30:00
delivery:
  - chat_id: a85c7838-2f0b-425f-880d-4d0afede12c8
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"a85c7838-2f0b-425f-880d-4d0afede12c8","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"4d7c9f45-c40e-4d3a-8db0-b034aea9b1b9"}'
  presentation_locale: en-US
---
续拍 Ong 已批准生成的《直升机送跑车》复刻视频（A版：豆姐C位递钥匙）。背景：2026-12-19晚第1段提交被7天视频上限拒绝（video_daily_budget_exhausted），未重试；上限与周额度在2026-12-25 00:23重置。

执行前先核查现状，避免重复生成：
1. 读项目文件 workspace/video-projects/recreate-helicopter-sports-car/生成状态-2026-12-19晚.md、复刻剧本-直升机送跑车.md、prompts/生成提示词包-3段.md、PRODUCTION-NOTE-segment1.md，并检查 takes/ 下是否已有其他账号交付的视频段或成片；若成片已存在，只做验收和发布包，不重复生成。
2. 用 subscription-status 记录生成前周额度百分比（重置后应回到低位）。

生成顺序（逐段验收，合格才接下一段，不合格只重生该段）：
- 第1段5秒：以 takes/segment1-first-frame.png 为首帧，五位锚点用 refs/anchors/ 下文件，银发精灵必须用 E_silver_elf_clean.png（无GPT字母版）；动作：跑车下降、五人挥手、豆姐3.5-5秒只回头浅笑，跑车不落地。验收：首帧直升机+悬吊熔岩红跑车+五人同框、站位橙→蓝→豆姐→紫→银、豆姐3秒内露脸、无文字无水印。
- 第2段5秒：以第1段真实尾帧接续，跑车落地压雪、剪刀门升起、豆姐转身推一次眼镜、走向镜头伸右手，本段不露钥匙不说话。
- 第3段5秒：握手后豆姐只说一句“迟到了三分钟，车赔你。”（微笑挑眉），把黑色钥匙+黄色小吊牌放进POV掌心，钥匙特写落在成片最后2秒；其余四位闭嘴无口型。
规格锁定：9:16写实真人、不要3D卡通、默认无字幕无文字、熔岩红跑车无车标、豆姐红围巾+圆框眼镜。

成片：三段剪成12秒循环母版1080x1920（另备15秒完整版），BGM电影感圣诞Trap或平台曲库授权版，音效点0.15s旋翼whoosh、3.1s落地boom+白闪、6.8s牵手pop、8.3s钥匙ding、9.8s引擎启动，混音-14 LUFS、峰值≤-1.0 dBTP并实测；配音用Muse默认中文音色分段对齐。抽帧验首帧、落地、钥匙、结尾四帧，ffprobe报实测时长/分辨率/帧率，生成后复查额度并报实测消耗。

交付：把成片、封面（3:4，封面字“直升机送跑车？！”）、发布文案和质检结果发回本对话；发布前等Ong确认原文，不自行发布。若再次被视频上限拒绝，停手不重试，报告拒绝原因和已完成部分。
