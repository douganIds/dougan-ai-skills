#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
抖音自动回复编排（douyin_auto_reply 技能核心脚本）

链路（2026-12-21 定版）：
  1. douyin-open-cli（官方 CLI 1.0.12）负责：登录态、作品列表、互动数据盯守。
     注意：该 CLI 没有查评论/回评论命令（实测 -h 全树确认），评论发送不走它。
  2. 评论来源：创作者中心浏览器读取导出 CSV/JSON，或人工粘贴；本脚本吃文件。
  3. 本脚本负责：分类、计票、回复草稿（模板轮换不重样）、去重台账、限速队列。
  4. 发送：Muse 用浏览器在创作者中心逐条发送「已批准」队列（2026-12-19 实测跑通）。

模式：
  - semi（默认）：只出草稿，豆干AI 批准（drafts.csv 里 approved=yes）才进发送队列。
  - full：白名单类别自动批准，其余仍转人工；负面/广告/敏感一律人工。
两种模式都受限速与台账约束：限速以 config.json 为准（2026-12-21 定版
600 条/小时、间隔 ≥6 秒、4000 条/天）、同一评论只回一次（comment_id 与
「评论者+原文+作品」指纹双重去重）、不回自己账号、不回已回复过的评论。

用法：
  python3 auto_reply.py draft comments.csv            # 出草稿+计票
  python3 auto_reply.py queue drafts.csv              # 按批准/模式生成发送队列
  python3 auto_reply.py mark-sent <comment_id>        # 发送成功后记台账
  python3 auto_reply.py videos                        # CLI 拉最近作品（需已登录）
  python3 auto_reply.py status                        # 台账与今日已发统计
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_DIR = HERE.parent
STATE_DIR = Path(os.environ.get("DOUYIN_AUTO_REPLY_STATE", SKILL_DIR / "state"))
CONFIG_PATH = SKILL_DIR / "config.json"
LEDGER_PATH = STATE_DIR / "ledger.json"
CLI_BIN = os.environ.get("DOUYIN_OPEN_CLI_BIN", str(Path.home() / ".local/bin/douyin-open-cli"))

DEFAULT_CONFIG = {
    "mode": "semi",
    "active_account": "dou-gan-ai",
    "accounts": {
        "dou-gan-ai": {
            "name": "豆干ai",
            "douyin_id": "27866189813",
            "auth_dir": "~/.config/douyin-open-cli-auth/dou-gan-ai",
            "own_account_names": ["豆干ai", "豆干AI"],
        }
    },
    "own_account_names": ["豆干ai", "豆干AI"],
    "full_auto_whitelist": ["praise", "pick_vote", "sequel_100", "new_pair_vote", "tool_price", "tool_where", "tool_how", "transform_pace", "question", "request", "emoji", "other"],
    "rate_limit": {"max_per_hour": 600, "min_interval_seconds": 6, "max_per_day": 4000},
    "confirmed_prices": {},
    "entry_hint": "",
}

CHARACTERS = {
    "豆姐": ("豆姐", "红围巾"),
    "蓝发女仆": ("蓝发女仆", "女仆", "蓝发"),
    "橙发洛丽塔": ("橙发洛丽塔", "洛丽塔", "橙发"),
    "紫发国风少女": ("紫发国风", "紫发", "国风"),
    "白发精灵": ("白发精灵", "精灵", "白发"),
}

NEGATIVE_WORDS = ("难看", "不像", "举报", "投诉", "抄袭", "恶心", "垃圾", "骗子", "退钱", "维权")
SPAM_WORDS = ("加微信", "私聊我", "代理", "兼职", "刷单", "日入", "http", "www.", ".com")
PRICE_WORDS = ("多少钱", "价格", "收费", "贵不贵", "免费吗", "免费的吗", "要钱吗", "点数", "额度")
WHERE_WORDS = ("在哪", "哪里", "链接", "入口", "怎么进", "网址", "网站")
HOW_WORDS = ("怎么生成", "怎么做的", "用什么", "什么工具", "什么软件", "教程", "提示词", "怎么做")
PACE_WORDS = ("变身", "长大", "太快", "节奏", "敲桌", "三下", "一下子")
SEQUEL_WORDS = ("100", "第100", "续集", "催更", "下一集", "后续", "更新")
PRAISE_WORDS = ("好看", "喜欢", "绝了", "笑死", "可爱", "厉害", "上头", "循环", "爱了", "牛", "强")
REQUEST_WORDS = ("来一个", "再来", "蹲一下", "蹲个", "安排一下", "求一个", "出一个", "整一个", "想要一个", "给一个")

# 模板红线（豆干AI 2026-12-21 定）：自动回复不放任何链接/网址、不引导私信或站外联系；
# 不报未确认的价格数字、不说完全免费。问入口只介绍工具本身，不给链接。
REPLY_TEMPLATES = {
    "tool_price": [
        "价格比官方价低很多，生成一条视频也就是一杯奶茶钱上下，具体以实际生成为准。",
        "不贵，这条就是我用它生成的，成本压得很低。",
        "问价格的很多，统一说一下：按生成量算，比开会员划算。",
    ],
    "tool_where": [
        "就是我平时用的AI生成工具，生图生视频都能做，不用下载软件。",
        "用的是AI生成工具，选好模型写提示词就能出图出视频。",
    ],
    "tool_how": [
        "就是用AI工具生成的，生图生视频都能做。下一条我把过程拆开讲，蹲一下。",
        "用的是AI生成，提示词写好就能出。想看教程的话评论区扣个1，人多我出一条完整的。",
        "AI生成的，我把角色卡和提示词都备好了，下一条讲怎么做的。",
    ],
    "pick_vote": [
        "{name}这一票记上了！现在票数咬得很紧，截止后给冠军单独安排一段。",
        "收到，{name}+1。你Pick的这位目前势头不错，继续蹲结果。",
        "{name}的票我数好了。按票数排制作顺序，冠军先上。",
    ],
    "sequel_100": [
        "100收到！《第100次》剧本已经备好了，开拍就发。",
        "看到你的100了，续集在排产队列里，拍好第一时间发。",
        "催更有效，100记上了。这次相亲会不会成，拍出来你就知道了。",
    ],
    "transform_pace": [
        "节奏这条反馈收到了。变身集中在几秒内这点我也注意到了，提的人多的话就重做一版均分的。",
        "谢谢指出节奏问题。三下敲桌的版本在考虑重做，先看这条的整体反馈再定。",
    ],
    "new_pair_vote": [
        "{choice}票记上了！新角色第一条就按投票结果拍。",
        "收到你的{choice}。这对新面孔先测脸再开拍，你的票算一份。",
        "{choice}+1。这对搭不搭，你这票很重要，结果出来我置顶公布。",
    ],
    "question": [
        "好问题，我记下来了，下一条视频里集中回答，蹲一下。",
        "这个问题问得好，已经记进待答清单，拍下一条时一起说。",
    ],
    "praise": [
        "谢谢喜欢！这条做出来我也反复看了几遍，下一条在路上了。",
        "被夸到了，动力拉满。下一条会更用心，继续蹲我。",
        "谢谢支持！你喜欢的点我记住了，后面会多安排。",
    ],
    "request": [
        "安排！下一条就上，蹲一下[比心]",
        "收到，马上安排。做出来第一时间发，记得来看。",
        "好嘞，记进制作清单了。下一条见，蹲住。",
    ],
    "emoji": [
        "被你盯上了[看] 下一条继续整活，蹲一下。",
        "围观收到[看] 后面还有更离谱的，蹲住。",
        "[看]懂了，你在蹲后续。下一条安排上。",
    ],
    "other": [
        "谢谢评论！你的意见我看到了，会认真考虑。",
        "收到，谢谢你看完还留言，下一条见。",
    ],
    "negative": [""],   # 负面/投诉：不自动回复，转人工
    "spam": [""],       # 广告/引流：不回复，转人工（可删评）
}


def load_config() -> dict:
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_PATH.exists():
        cfg.update(json.loads(CONFIG_PATH.read_text(encoding="utf-8")))
    account = cfg.get("accounts", {}).get(cfg.get("active_account", ""), {})
    if account.get("own_account_names"):
        cfg["own_account_names"] = account["own_account_names"]
    return cfg


def active_account(cfg: dict) -> dict:
    return cfg.get("accounts", {}).get(cfg.get("active_account", ""), {})


def cli_auth_dir(cfg: dict) -> str:
    if os.environ.get("DOUYIN_OPEN_CLI_AUTH_DIR"):
        return os.environ["DOUYIN_OPEN_CLI_AUTH_DIR"]
    raw = active_account(cfg).get("auth_dir") or "~/.config/douyin-open-cli-auth/dou-gan-ai"
    return str(Path(raw).expanduser())


def fingerprint(user: str, text: str, video_title: str) -> str:
    """评论指纹：创作者中心未必暴露真实 comment_id，用「评论者+原文+作品」兜底去重。"""
    norm = lambda s: re.sub(r"\s+", "", (s or "").strip())
    return f"{norm(user)}|{norm(text)}|{norm(video_title)}"


def load_ledger() -> dict:
    if LEDGER_PATH.exists():
        ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
        ledger.setdefault("replied", {})
        ledger.setdefault("sent_log", [])
        ledger.setdefault("fingerprints", {})
        return ledger
    return {"replied": {}, "sent_log": [], "fingerprints": {}}


def save_ledger(ledger: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    LEDGER_PATH.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")


def detect_character(text: str) -> str | None:
    for name, keywords in CHARACTERS.items():
        if any(k in text for k in keywords):
            return name
    return None


def detect_abc(text: str) -> str | None:
    if re.search(r"(?<![A-Za-z])A(?![A-Za-z])|新老板", text):
        return "A《新老板》"
    if re.search(r"(?<![A-Za-z])B(?![A-Za-z])|电梯", text):
        return "B《电梯里的人》"
    if re.search(r"(?<![A-Za-z])C(?![A-Za-z])|变装|走秀", text):
        return "C《红绿变装走秀》"
    return None


def classify(text: str) -> dict:
    text = (text or "").strip()
    if any(w in text for w in NEGATIVE_WORDS):
        return {"category": "negative", "detail": "", "needs_human": True}
    if any(w in text for w in SPAM_WORDS):
        return {"category": "spam", "detail": "", "needs_human": True}
    if any(w in text for w in PRICE_WORDS):
        return {"category": "tool_price", "detail": "", "needs_human": False}
    if any(w in text for w in WHERE_WORDS):
        return {"category": "tool_where", "detail": "", "needs_human": False}
    if any(w in text for w in HOW_WORDS):
        return {"category": "tool_how", "detail": "", "needs_human": False}
    character = detect_character(text)
    abc = detect_abc(text)
    if abc and re.search(r"选|投|票|老板|电梯|变装|走秀", text):
        return {"category": "new_pair_vote", "detail": abc, "needs_human": False}
    if character and re.search(r"pick|选|投|票|喜欢|最爱|站", text, re.I):
        return {"category": "pick_vote", "detail": character, "needs_human": False}
    if any(w in text for w in SEQUEL_WORDS):
        return {"category": "sequel_100", "detail": "", "needs_human": False}
    if any(w in text for w in PACE_WORDS):
        return {"category": "transform_pace", "detail": "", "needs_human": False}
    if any(w in text for w in REQUEST_WORDS):
        return {"category": "request", "detail": "", "needs_human": False}
    # 纯表情评论（如 [看][看][看]）：去掉表情标记后无实质文字
    if text and not re.sub(r"\[[^\]]+\]|[\U0001F300-\U0001FAFF☀-➿\s]", "", text):
        return {"category": "emoji", "detail": "", "needs_human": False}
    if "?" in text or "？" in text or any(w in text for w in ("怎么", "什么时候", "几点")):
        return {"category": "question", "detail": "", "needs_human": False}
    if character or any(w in text for w in PRAISE_WORDS):
        return {"category": "praise", "detail": character or "", "needs_human": False}
    return {"category": "other", "detail": "", "needs_human": False}


def draft_reply(category: str, detail: str, index: int, cfg: dict) -> str:
    templates = REPLY_TEMPLATES.get(category, REPLY_TEMPLATES["other"])
    tpl = templates[index % len(templates)]
    if not tpl:
        return ""
    return tpl.format(name=detail or "这位", choice=detail or "这一票", entry=cfg.get("entry_hint", ""))


def read_comments(path: Path) -> list[dict]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data if isinstance(data, list) else data.get("comments", [])
        return [
            {
                "comment_id": str(r.get("comment_id") or r.get("id") or i + 1),
                "user": str(r.get("user") or r.get("nickname") or ""),
                "text": str(r.get("text") or r.get("content") or ""),
                "video_title": str(r.get("video_title") or r.get("video") or ""),
                "has_reply": bool(r.get("has_reply") or r.get("replied")),
            }
            for i, r in enumerate(rows)
        ]
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [
            {
                "comment_id": str(r.get("comment_id") or i + 1),
                "user": (r.get("user") or "").strip(),
                "text": (r.get("text") or "").strip(),
                "video_title": (r.get("video_title") or "").strip(),
                "has_reply": str(r.get("has_reply", "")).strip().lower() in ("1", "true", "yes"),
            }
            for i, r in enumerate(csv.DictReader(f))
        ]


def cmd_draft(args) -> int:
    cfg = load_config()
    ledger = load_ledger()
    comments = read_comments(Path(args.input))
    out_dir = STATE_DIR / f"draft-{datetime.now():%Y%m%d-%H%M%S}"
    out_dir.mkdir(parents=True, exist_ok=True)
    counters: Counter = Counter()
    cat_index: Counter = Counter()
    drafts = []
    skipped = 0
    for c in comments:
        if (
            c["user"] in cfg["own_account_names"]
            or c["has_reply"]
            or c["comment_id"] in ledger["replied"]
            or fingerprint(c["user"], c["text"], c["video_title"]) in ledger["fingerprints"]
        ):
            skipped += 1
            continue
        cls = classify(c["text"])
        counters[cls["category"]] += 1
        if cls["detail"]:
            counters[f"{cls['category']}:{cls['detail']}"] += 1
        idx = cat_index[cls["category"]]
        cat_index[cls["category"]] += 1
        reply = draft_reply(cls["category"], cls["detail"], idx, cfg)
        auto = (
            cfg["mode"] == "full"
            and cls["category"] in cfg["full_auto_whitelist"]
            and not cls["needs_human"]
        )
        drafts.append({
            **c,
            "category": cls["category"],
            "detail": cls["detail"],
            "needs_human": "yes" if cls["needs_human"] else "no",
            "draft_reply": reply,
            "approved": "yes" if auto else "no",
        })
    drafts_path = out_dir / "drafts.csv"
    with drafts_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["comment_id", "user", "text", "video_title", "category", "detail", "needs_human", "draft_reply", "approved"])
        writer.writeheader()
        writer.writerows([{k: d[k] for k in writer.fieldnames} for d in drafts])
    tally = {"total_in": len(comments), "drafted": len(drafts), "skipped": skipped, "counts": dict(counters)}
    (out_dir / "tally.json").write_text(json.dumps(tally, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"drafts_csv": str(drafts_path), **tally}, ensure_ascii=False, indent=2))
    return 0


def cmd_queue(args) -> int:
    cfg = load_config()
    ledger = load_ledger()
    rl = cfg["rate_limit"]
    today = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d")
    sent_today = sum(1 for s in ledger["sent_log"] if s["sent_at"].startswith(today))
    budget = max(0, rl["max_per_day"] - sent_today)
    with Path(args.drafts).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    queue, held = [], []
    for r in rows:
        if r["comment_id"] in ledger["replied"] or fingerprint(r.get("user", ""), r.get("text", ""), r.get("video_title", "")) in ledger["fingerprints"]:
            held.append({"comment_id": r["comment_id"], "reason": "已回复过（台账）"})
            continue
        if r.get("needs_human") == "yes" or not (r.get("draft_reply") or "").strip():
            held.append({"comment_id": r["comment_id"], "reason": "转人工"})
            continue
        if re.search(r"https?://|www\.|\.com|\.cn|加微信|私信我|VX|vx", r["draft_reply"]):
            held.append({"comment_id": r["comment_id"], "reason": "含链接/引流词，拦截转人工"})
            continue
        if (r.get("approved") or "").strip().lower() != "yes":
            held.append({"comment_id": r["comment_id"], "reason": "未批准"})
            continue
        if len(queue) >= budget:
            held.append({"comment_id": r["comment_id"], "reason": f"超出今日上限 {rl['max_per_day']}"})
            continue
        queue.append({
            "comment_id": r["comment_id"], "user": r["user"], "text": r["text"],
            "video_title": r["video_title"], "reply": r["draft_reply"],
            "min_interval_seconds": rl["min_interval_seconds"],
        })
    out = STATE_DIR / "send_queue.json"
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"generated_at": datetime.now().astimezone().isoformat(), "queue": queue, "held": held}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"send_queue": str(out), "queued": len(queue), "held": len(held), "sent_today": sent_today}, ensure_ascii=False, indent=2))
    return 0


def cmd_mark_sent(args) -> int:
    ledger = load_ledger()
    now = datetime.now().astimezone().isoformat()
    ledger["replied"][args.comment_id] = {"sent_at": now, "reply": args.reply or ""}
    ledger["sent_log"].append({"comment_id": args.comment_id, "sent_at": now})
    if args.user or args.text or args.video:
        ledger["fingerprints"][fingerprint(args.user or "", args.text or "", args.video or "")] = args.comment_id
    save_ledger(ledger)
    # 同步把已发条目从发送队列摘除，防止旧队列被误用导致重复回复
    pruned = 0
    queue_path = STATE_DIR / "send_queue.json"
    if queue_path.exists():
        try:
            data = json.loads(queue_path.read_text(encoding="utf-8"))
            before = len(data.get("queue", []))
            data["queue"] = [q for q in data.get("queue", []) if q.get("comment_id") != args.comment_id]
            pruned = before - len(data["queue"])
            if pruned:
                queue_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        except (json.JSONDecodeError, OSError):
            pass
    print(json.dumps({"marked": args.comment_id, "sent_at": now, "queue_pruned": pruned}, ensure_ascii=False))
    return 0


def run_cli(*cli_args: str) -> dict:
    env = dict(os.environ, DOUYIN_OPEN_CLI_AUTH_DIR=cli_auth_dir(load_config()))
    proc = subprocess.run([CLI_BIN, *cli_args], capture_output=True, text=True, env=env, timeout=120)
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"ok": False, "raw_stdout": proc.stdout[-2000:], "stderr": proc.stderr[-2000:], "returncode": proc.returncode}


def cmd_videos(args) -> int:
    print(json.dumps(run_cli("video", "list", "--count", str(args.count)), ensure_ascii=False, indent=2))
    return 0


def cmd_status(args) -> int:
    cfg = load_config()
    ledger = load_ledger()
    today = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d")
    sent_today = sum(1 for s in ledger["sent_log"] if s["sent_at"].startswith(today))
    auth = run_cli("auth", "status")
    print(json.dumps({
        "mode": cfg["mode"],
        "active_account": cfg.get("active_account"),
        "account_name": active_account(cfg).get("name", ""),
        "replied_total": len(ledger["replied"]),
        "sent_today": sent_today,
        "auth": auth.get("data", auth),
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_switch_account(args) -> int:
    cfg = load_config()
    if args.key not in cfg.get("accounts", {}):
        print(json.dumps({"ok": False, "error": f"未知账号键 {args.key}", "accounts": list(cfg.get("accounts", {}))}, ensure_ascii=False))
        return 1
    cfg["active_account"] = args.key
    CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "active_account": args.key, "account_name": active_account(cfg).get("name", "")}, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="抖音自动回复编排")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("draft"); p.add_argument("input"); p.set_defaults(fn=cmd_draft)
    p = sub.add_parser("queue"); p.add_argument("drafts"); p.set_defaults(fn=cmd_queue)
    p = sub.add_parser("mark-sent"); p.add_argument("comment_id"); p.add_argument("--reply", default=""); p.add_argument("--user", default=""); p.add_argument("--text", default=""); p.add_argument("--video", default=""); p.set_defaults(fn=cmd_mark_sent)
    p = sub.add_parser("videos"); p.add_argument("--count", type=int, default=10); p.set_defaults(fn=cmd_videos)
    p = sub.add_parser("status"); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("switch-account"); p.add_argument("key"); p.set_defaults(fn=cmd_switch_account)
    args = parser.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
