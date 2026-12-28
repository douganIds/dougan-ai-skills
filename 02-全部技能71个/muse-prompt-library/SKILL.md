---
name: muse-prompt-library
description: Muse 提示词库（awesome-muse-prompts，132条）。写生图/生视频提示词、找真人感镜头结构、自拍Vlog、时尚特写、转场换装、复古、舞蹈、东方美学案例时自动检索相近提示词，套结构改写，不照抄。
---

# Muse 提示词库

来源：`museaigen/awesome-muse-prompts`（MIT，commit cbd4c448，2026-12-22 同步版），132 条：Muse Video 120 条、Muse Image 12 条；画幅 9:16 共75条、16:9 共41条。数据在 `references/prompts.json`，许可证在 `references/LICENSE-awesome-muse-prompts`。只用提示词数据，不碰仓库页面里的赞助、买账号和一键生成链接。

## 主题分布
- selfie-vlog-video 自拍Vlog 44
- boyfriend-pov-video 男友POV 18
- fashion-closeup-video 时尚特写 14
- 80s-90s-retro-video 复古 14
- cinematic-story-drama 电影剧情 8
- transitions-outfit-change 转场换装 5
- documentary-landscapes 纪录风景 5
- dance-choreography 舞蹈 3
- ancient-chinese-aesthetics 东方美学 2
- standalone 独立条目 19

## 用法（每次写生成提示词自动过一遍）
1. 先检索相近案例：
   `python3 ~/workspace/custom-skills/muse-prompt-library/scripts/search_prompts.py 关键词 --kind video --ratio 16:9 --limit 5`
   加 `--full` 看完整中文提示词，加 `--topic selfie-vlog-video` 按主题筛。
2. 只借结构：人物锁定写法、镜头运动、表情微动作、光影词、负面词。不照抄原人物、原台词、原场景；换成豆干AI的角色卡与身份锁。
3. 豆干AI默认横版16:9：检索优先 `--ratio 16:9`；9:16 案例只借镜头结构，改写时换横版构图。
4. 输出仍按豆包详细版：风格锚定段+核心连戏锁+逐镜图片提示词+逐镜视频提示词+整片复制版+参数建议。
5. 与现有技能配合：真人感表演配 cinematic_realism，镜头调度配 seedance-camera/motion，资产法与文案确认关不变。

## 注意
- 条目多为真人女性向案例，借结构不借人设；未成年相关表述一律不用。
- 提示词里的品牌、账号、水印相关词不带入成片。
