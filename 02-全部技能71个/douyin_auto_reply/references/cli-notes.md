# douyin-open-cli 速记（2026-12-21 实测）

- 版本：1.0.12（linux/amd64），二进制 `~/.local/bin/douyin-open-cli`，安装指南：https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md
- 安装：下载 install.sh 后 `sh install.sh --skills-dir "$HOME/workspace/custom-skills"`（脚本自动校验 SHA-256；此版本安装器无 --dry-run，--help 可查参数）。
- 命令树：`auth login/status/logout`、`video list/parse/text`、`user favorites`、`self update`。无评论相关命令。
- 授权范围：user_info、user.video.list.info、user.video.engagement.records（`auth status` 实测）。
- 登录要点：必须固定 `DOUYIN_OPEN_CLI_AUTH_DIR=$HOME/.config/douyin-open-cli-auth`；默认目录曾报 AUTH_DEVICE_UNAVAILABLE（PC 设备 SDK 采集 DID/IID 失败），换目录后正常。`auth login --begin` 返回 qr_image_path、expires_at、retry_after_seconds；用户扫码并回复「已确认」后串行 `--complete`。
- CLI 使用说明（扫码前展示给用户）：https://lf3-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/microapp/86028a46-aa98-44d8-96eb-7b6add11cbe9.html
- 配套 Skill：`~/workspace/custom-skills/douyin-open-cli/`（安装器管理，含 references/auth.md、cli.md、user.md、video/read.md；更新走 self update，不要手改）。
- 写入类命令需 `--yes`，可先 `--dry-run` 预览；结果默认 JSON。
