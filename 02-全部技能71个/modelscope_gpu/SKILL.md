---
name: modelscope_gpu
description: 魔搭免费 GPU 机器（豆干AI 的 Notebook 实例）：账号与额度台账、开机/关机、MiniMax-H3 开源视频生成部署。用 GPU、跑模型、抠像、超分时调用。
---

# 魔搭免费 GPU（modelscope_gpu）

豆干AI 2026-12-22 定：魔搭机器写入技能，以后要用 GPU 就用这个。

## 账号与额度（2026-12-22 实测）

- 主账号 **dougan687**（手机 18260147316 短信登录；阿里云 18514472276 已绑定实名）。登录走浏览器短信验证码，码由豆干AI 提供，不存码。
- 副账号 dougan666（18514472276）未绑阿里云——阿里云只能绑一个魔搭账号，已绑 dougan687，不要再试绑 dougan666。
- 三个免费实例（「我的 Notebook」https://modelscope.cn/my/mynotebook ）：
  - **AMD GPU**：23核 200GB 内存、192G 显存，**100 小时**（AMD×魔搭联合激励计划 2.0，活动至 2027-01-02；2026-12-22 领取到账）
  - **GPU**：8核 32GB、24G 显存，剩 **35 小时 42 分钟**（2026-12-22 时点）
  - **CPU**：8核 32GB，**长期有效**
- 额度按开机时长扣，关机不扣。**用完立刻关机**，开机前报预计消耗，关机后报实测剩余。

## 使用规矩

1. 优先顺序：能 CPU 跑的用 CPU（长期免费）；24G GPU 跑抠像/超分/小模型；AMD 192G 只留给大模型（如 MiniMax-H3 BF16）。
2. 开机前确认任务、预计时长；长下载/长推理分段报进度。
3. 实例磁盘是否持久未实测——重要文件生成后立刻下载回本地，不要只存实例里。
4. 不装自动审批/绕验证码工具；登录验证码找豆干AI 要。
5. 访问令牌已生成（2026-12-22，名 `muse`、只读、长期有效），由豆干AI 复制填入安全入口；只用于下载模型/API，原文不进聊天/脚本/技能。令牌不是远程桌面。
6. 免费 Notebook 页面明示共享资源、请勿远程调用、违规可能封号——不走 SSH/远程直连，操作在网页 JupyterLab / Terminal 里做。
7. AMD 实例高峰期会报「当前 AMD 资源使用人数较多，请稍后重试」（2026-12-22 11:28–11:36 多次实测，额度未扣）；开机失败先等资源释放再重试，不要连点耗验证码。

## MiniMax-H3 开源视频生成（部署中）

- 模型：MiniMax-H3（2026-08-03 开源权重，33B 全模态，4–15 秒、768p/24fps、带 32kHz 立体声）。两个 checkpoint：FL2VA（文生/首尾帧）、Ref2VA（多参考图/视频/音频）。单任务族 BF16 约 144GB（含 Qwen3-VL-32B 文本编码器 66.7GB），AMD 192G 显存单卡可装。
- 权重在魔搭有镜像（内网下载快），HF 为 MiniMaxAI/MiniMax-H3。
- 注意：开源只有生成器 H3-Base；输入理解层 Context-IR 和 2K 重生成在 MiniMax API 里，本地出 768p，提示词质量直接决定效果。许可为社区协议（地域/商用条件），商用前核对 LICENSE。
- 部署路线：AMD 实例开机 → 查 ROCm/PyTorch 环境与磁盘 → 魔搭下载 FL2VA 权重 → ComfyUI（≥0.30 原生支持 H3）或 diffusers 管线 → 生成测试片验证 → 关机报额度。
- 只下 FL2VA 一套（约 134 GiB：DiT 66.3GB + 编码器 51.5GB + 视频 VAE 约 10GB + 音频 VAE 0.6GB）；两套约 270 GiB，不要整仓下载：`ms download MiniMax/MiniMax-H3 --include "FL2VA/*" --local-dir ./MiniMax-H3`。开机先 `df -h`，可用 <160GB 就停，不要硬下。
- 单卡首选 ComfyUI；vLLM-Omni 的 ROCm 验证配置是 4× MI300X，单卡未验证，真用必须带 `--task-type fl2va` 只载一个 DiT。镜像 `ubuntu22.04-rocm7.2.3-py312-torch2.12.0-1.40.1` 跑 BF16 原版，不依赖 int8convrot（社区反馈其在 ROCm 7.2 部分卡跑不起来）。
- 开机一键清单：`~/workspace/proactivity/2026-12-22-minimax-h3-amd-prep/MiniMax-H3-AMD开机一键清单.md`。
- 状态：2026-12-22 开始部署，AMD 资源繁忙未开机，实测结果回填本节。
