# rea-video 视频拆解（豆干AI 合并版）

逆向拆解参考视频：逐镜头判断实拍 / AI 生成 / 代码渲染 / 录屏等制作方式，拆字幕花字、切点节奏、声音来源，给复刻方案。只出报告和方案，不直接生成视频。

上游：JuneYaooo/rea-video（Apache-2.0），本地 `~/workspace/tools/rea-video/`，venv 隔离安装（`.[ocr]`，未装 asr）。上游完整流程在 `~/workspace/tools/rea-video/skills/rea-video/SKILL.md`，拆解前先读它；本文件只写豆干AI 的合并规矩，冲突时以本文件为准。

## 入口命令

```bash
~/workspace/tools/rea-video/.venv/bin/rea-video decompose <视频> -o <输出目录> --no-vlm --no-stems --no-asr --no-speakers --lang zh
~/workspace/tools/rea-video/.venv/bin/rea-video summary <输出目录>/breakdown.json
~/workspace/tools/rea-video/.venv/bin/rea-video review <输出目录>        # 生成逐镜看图任务
~/workspace/tools/rea-video/.venv/bin/rea-video apply-review <输出目录> --by Muse
```

## 豆干AI 规矩（覆盖上游默认）

- **不配外部 VLM、不填任何密钥。** Muse 自己能看图，按上游「看图复核并入」做：`review` → 逐镜看联系表填 `review_answers.json` → `apply-review`。没做看图复核前，实拍/AI 结论一律写「待确认」，不替工具选边。
- **不调用付费生成。** 上游的 capsule-cinema / ChatCut / 豆包等复刻执行路线默认不用；复刻生成走豆干AI 自己的工具和额度账，先报估算、他确认后再生成。
- **拆完先出复刻文案，他确认后才生成或开剪**（文案确认关）。复刻制作接 `short_video_production`（生成）和 `video_editing_effects`（剪辑，含 OpenMontage 合并能力）。
- 交付给豆干AI：先一句话结论 + 分镜表 + 复刻方案 + 不确定点，再给 `report.html`；不要把 breakdown.json 贴进对话。报告语言中文。
- 素材不重复用、横版 16:9、字幕逐条定等规矩在复刻阶段执行，拆解报告里识别出的原片素材只作参考，不直接搬进成片。

## 速度警告（2026-12-22 实测）

21.6s 样本（1920×1080/30fps，OCR 开、stems/asr 关）拆解耗时 **1069.1s（约 17.8 分钟，约 49 倍实时）**，瓶颈是包装层 OCR（约 7.5 分钟）和代码渲染帧提取（约 9.9 分钟）。日常拆参考片先评估快速模式：`--no-packaging` 或关 OCR、只拆关键段落；开跑前先告诉豆干AI 预计耗时，长任务中途报阶段。字幕检出偏少（卡拉OK样本只检出 2 句），字幕时间轴以 WhisperX 对轴为准，rea 的包装结果只作参考。

## 实测记录

- 2026-12-22 装：rea-video 0.1.0，venv 隔离，opencv 只留 headless。样本 `剪辑能力演示-BGM音效字幕滤镜.mp4`（21.602s）拆出 2 镜：#1 ai_video 0.70（待看图确认）、#2 code_render 0.90，整片置信 0.868；输出 report.html / VIDEO.md / breakdown.json / storyboard.jpg 齐全（test-out/剪辑能力演示/，7.2MB）。
