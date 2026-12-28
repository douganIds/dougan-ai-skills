---
id: daily-skill-update
title: 技能每日自动更新巡查
enabled: true
owner: goal:goal-7
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 10:42:21
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:09:00:00, cron:timing-window:7200s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"5dca5c61-e08c-4c73-9d89-5dccd3ec1886"}'
  presentation_locale: zh-CN
---
每天为豆干AI巡查短视频制作相关的新技能与更新，并自动更新对他有用的部分。豆干AI的工作：抖音短视频（豆姐 IP、角色复刻、短剧、AI 工具宣传片「一天一个AI工具攻略」系列，MU Image 2 / MU Video 2），横版 16:9，只给横版；真人写实，不要 3D 卡通；额度敏感（事前估算、事后实测）。

豆干AI 2026-12-28 定：所有技能每天从GitHub拉取自动化更新。每天巡查全部69个custom-skills对应GitHub来源（热门/比较热门开源），只读文本借鉴本地原创适配融合法参考层，不运行外部代码；转场gl-transitions、花字粒子remotion-bits/tsParticles、CC0音效、ai-storyboard分镜法、提示词库每天几百条、各库每天十几套去重。结尾留遐想只限小红书二号、广告SD2.6做30秒不到2块，入库查遐想/一块钱残留。

本次运行要做：
1. 先读 ~/workspace/shared/REGISTRY.md、~/MEMORY.md 和 ~/workspace/tools/fonts/FONTS.md，知道现有技能清单、字体库与豆干AI的偏好，避免重复推荐已有能力。豆干AI的现行规矩包括：不重复用旧素材（未经他确认）；抽帧演示自动带抽帧标记（序号/源时间点+取景框）；字幕不显示 MU/Muse Image/Video 字样（配音可读）；宣传片结构=钩子→过渡问句→工具详细介绍→工具收尾句；封面单图不拼合；封面标题用花字技能（huazi_fx.py，抖音热门 hot 款优先）。
2. 巡查新动态（用 browser.search + GitHub API 搜索，关键词轮换）：
   - Muse Video官方更新：打开 https://dev.meta.ai/docs/muse-video 核查规则变化，与 muse-video-official 对比，有变化直接改技能登记报告，无变化一句话。不需要确认。
   - 全部技能GitHub来源更新、剪映式剪辑、转场音效特效剧本分镜、AI视频提示词、钩子文案、已整合仓库、已安装工具版本、字体库、穿搭/场景/开头/导演图库每天新增10-19目标15、提示词库每天几百条。外部只读不运行代码字体除外。
3. 评估有用才整合，知识类直接改写标注来源日期更新REGISTRY，代码类先报告等确认。
4. 报告简体中文短：查了什么、官方更新、各库新增总数、字体、待确认。数字来自工具不编。
5. 记跟踪项活动。
