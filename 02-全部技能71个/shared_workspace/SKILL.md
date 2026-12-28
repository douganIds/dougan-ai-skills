# Shared Workspace

Ong's scripts and skills are shared across every chat in this account through
one workspace at `~/workspace/shared/`. Use it before building anything new.

## Before starting work

- Read `~/workspace/shared/REGISTRY.md` first. If a script or skill for the
  task already exists there, use it instead of rebuilding it in this chat.
- Video link downloads: `~/workspace/tools/video_link_fetch/fetch_video.py`
  (run with its `.venv/bin/python`). Douyin uses the share-page route;
  Xiaohongshu discovery links are rewritten to /explore/ keeping only
  xsec_token/xsec_source, with --no-check-certificates in this environment;
  WeChat Channels falls back to the browser route.
- Generation prompts follow Ong's format template at
  `~/workspace/shared/prompts/生成提示词格式模板.md` (生成参数 / images
  顺序 / Prompt / 场景 / 主角 / 动作分秒 / 镜头 / 声音 / 验收要点）.

## When you create something reusable

1. Put scripts under `~/workspace/tools/<name>/` and skills under
   `~/workspace/custom-skills/<name>/` — one source of truth, never a
   per-chat copy.
2. Add a symlink in `~/workspace/shared/scripts/` or
   `~/workspace/shared/skills/` pointing at the source.
3. Add a row to `~/workspace/shared/REGISTRY.md`: name, purpose, source
   path, how to run it, and tested status with measured numbers.
4. Mark untested work as 未实测； update the row after a real test.

## Boundaries

- Cookies, credentials and real comment data never go into the registry or
  handoff packages; register the script, not its secrets.
- Handoff packages for other accounts live in `~/workspace/your_files/`
  and get a secret scan before delivery.
