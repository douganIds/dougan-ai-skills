---
id: helicopter-seg3-check-dec20
title: 直升机第3段到货检查与合成
enabled: true
owner: goal:goal-5
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-12-20T21:26:03
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:21:00:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: zh-CN
---
为 Ong 检查直升机送跑车复刻的第3段是否到货并完成合成。背景：第3段原卡在三号muse未交付，2026-12-20 14:17 Ong 说继续推进，已改派五号muse以主素材尾帧生成（握手→台词「迟到了三分钟，车赔你。」→黑钥匙黄吊牌入掌心→钥匙特写收尾），三号同步回报进度、先交付合格版者入合成，避免重复花额度。

检查范围：~/workspace/video-projects/recreate-helicopter-sports-car/ 全目录（含 segments/、takes/、final/）是否有 2026-12-20 14:17 之后新增的第3段 mp4；同时查看叠号群聊相关聊天（超级剪辑分工 a85c7838-2f0b-425f-880d-4d0afede12c8、超级群 35c40ef5-76ab-4cfb-b559-a735ba2edbf9）最新消息里是否有五号或三号回传的第3段文件或进度说明。

若第3段已到：先实测（ffprobe 规格、抽帧核对握手/钥匙特写/五人站位与豆姐红围巾圆框眼镜、无字幕），合格后用已试跑通过的合成管线合成 12 秒循环母版 + 15 秒完整版（台词轨 2.84s 已备好，BGM 修到 -14 LUFS），实测响度与规格后连同封面 A/B 一起交付主聊天，报告实测数字。不要在本账号重新生成视频（本账号周额度 2026-12-20 下午已达 100%、视频 7 天上限至 12月25日 00:23）。

若第3段未到：在主聊天简短报告卡点（五号/三号各自的真实进度，有则引原话，无则明说未取到），并再设一次明早 2026-12-21 09:30 的同类检查（owner 同为 goal:goal-5），不要催 Ong 亲自去问。报告用简体中文、短、先给结果和数字。
