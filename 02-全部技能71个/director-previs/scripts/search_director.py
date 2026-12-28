#!/usr/bin/env python3
"""搜导演图库：python3 search_director.py "站位 审案" [--cat 站位类]"""
import argparse, re, sys
from pathlib import Path
LIB = Path.home()/"workspace/custom-skills/director-previs/references/导演图库.md"
ap=argparse.ArgumentParser();ap.add_argument("query",nargs="?",default="");ap.add_argument("--cat",default="")
a=ap.parse_args()
lines=[l for l in LIB.read_text(encoding="utf-8").splitlines() if re.match(r"^\d+\.\s*\[",l)]
kw=[k for k in re.split(r"[\s,，]+",a.query) if k]
hits=[l for l in lines if (not a.cat or f"[{a.cat}]" in l) and all(k in l for k in kw)]
if not hits and kw: hits=[l for l in lines if any(k in l for k in kw)]
print("\n".join(hits) if hits else "无命中，换关键词或按剧情组新导演图回填")
print(f"-- 共{len(lines)}个，命中{len(hits)}个",file=sys.stderr)
