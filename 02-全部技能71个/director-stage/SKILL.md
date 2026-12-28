---
name: director-stage
description: 导演台调度预演（director-stage）。镜头调度不合理或要精确机位走位时，用开源白模导演台 Whitebox Stage（Lniosy/whitebox-stage，MIT，已装 ~/workspace/tools/whitebox-stage 并构建验证）在3D里摆人物道具机位、打关键帧、导出白模参考视频/帧喂AI视频模型。豆干AI 2026-12-24 问导演台功能后装。
---
# 导演台
- 工具：~/workspace/tools/whitebox-stage，npm run build 已验证，dist 静态站；在线版 whitebox-stage.vercel.app。
- 用法：摆白模人物/道具/场景，导演机位打关键帧，预设运镜推拉环绕横移升降，导出白模参考视频/参考帧/深度法线。
- 流程：文案确认→导演台排机位走位→导出参考→资产图+参考视频一起喂生视频，锁镜头调度。
- 备选：wuchendi/3d-characters 浏览器3D导演台（角色摆姿机位截图分镜）；ganbo-gab/open-storyboard-canvas 桌面版导演台+节点画布。
- 配套：director-previs 导演图技能（2026-12-27 装，开源 DirectorSKILL/ai-film-director/StoryMind 只读借鉴）定画什么导演图怎么锁（站位/机位俯视/轴线/分镜表/首尾帧），本技能出白模参考帧/视频；融合法生图生视频自动调用导演图逐镜作参考传入。
