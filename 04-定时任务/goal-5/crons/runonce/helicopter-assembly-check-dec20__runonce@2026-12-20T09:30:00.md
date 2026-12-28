---
id: helicopter-assembly-check-dec20
title: 直升机送跑车：查三段文件并合成
enabled: true
owner: goal:goal-5
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-12-20T09:30:00
delivery:
  - chat_id: a85c7838-2f0b-425f-880d-4d0afede12c8
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"a85c7838-2f0b-425f-880d-4d0afede12c8","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: zh-CN
---
检查《直升机送跑车》第3段文件是否已到，并完成最终合成交付。背景：Ong 在 2026-12-19 23:12 说「合成好给我」。2026-12-19 23:25 Ong 上传了两段素材到本工作区：`~/workspace/video-projects/recreate-helicopter-sports-car/segments/seg1.mp4`（主素材：下降→落地→剪刀门→豆姐2.8秒露脸→推一次眼镜→伸手特写，五人站位正确，精灵裙GPT字母已用delogo去除并抽帧验过）和 seg2.mp4（下降转身备选），尾帧在 segments/seg1_tail.png、seg2_tail.png。5秒前段合成预览已交付（final/前段合成预览-5秒.mp4，1080×1920、30fps、-14.03 LUFS）。只剩第3段（握手+台词「迟到了三分钟，车赔你。」+黑钥匙黄吊牌）等三号muse以主素材尾帧生成。

执行：
1. 先查 segments/ 是否新增 seg3 文件，并读「叠号群聊 · 超级剪辑分工」对话最新消息确认三号第3段进度与验收结论。若 12秒母版与15秒完整版已在对话里交付 Ong，不要重复合成，只简短确认已交付。
2. 第3段到齐：用已备管线合成——cd ~/workspace/video-projects/recreate-helicopter-sports-car/edit && python3 compose.py ../segments/seg1.mp4 ../segments/seg2.mp4 <seg3文件> --voice voice-doujie-line.wav（台词轨已生成：Muse默认中文音色，2.84秒）。注意 compose.py 按三段各取4秒拼12秒母版；若第3段实际内容与主素材尾帧衔接方式不同（例如第3段自带握手全程），按实际素材调整切点，保证钥匙特写落在母版10–12秒。合成后实测：两版时长/分辨率/帧率、响度（-14 LUFS、峰值≤-1.0 dBTP），抽帧亲眼验首帧三要素、豆姐露脸≤3秒、推眼镜只一次、台词口型、黑钥匙黄吊牌无文字、无字幕、红围巾与车身分离。把两版成片、实测数字和封面（~/workspace/proactivity/2026-12-19-helicopter-assembly-ready/封面A-直升机送跑车-1080x1440.jpg、封面B）一起交付 Ong，提醒发布前需他确认原文、勾选AI生成声明；未经确认不要发布。
3. 第3段未到：只简短报告卡在三号第3段（等它以 seg1_tail.png 为首帧生成后发文件进对话），前段预览已交付、合成管线与台词轨封面已就绪。不要用参考视频或试跑产物冒充成片，不要编造验收结论。
4. 额度：合成与检查均为本地零额度操作，不要生成任何新视频或图片。报告用简体中文、短、带实测数字。
