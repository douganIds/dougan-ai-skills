#!/usr/bin/env python3
"""搜开头特效库：search_openings.py "卡片 价格" [--cat 卡片类]"""
import argparse, pathlib, re
LIB = pathlib.Path(__file__).resolve().parent.parent / "references" / "开头特效库.md"
ap = argparse.ArgumentParser(); ap.add_argument("query"); ap.add_argument("--cat", default="")
a = ap.parse_args()
terms = a.query.split()
rows = []
for line in LIB.read_text(encoding="utf-8").splitlines():
    if re.match(r"\d+\.\s*\[", line):
        if a.cat and f"[{a.cat}]" not in line: continue
        score = sum(1 for t in terms if t in line)
        if score: rows.append((score, line))
for _, line in sorted(rows, reverse=True)[:15]:
    print(line)
print(f"命中{len(rows)}个")
