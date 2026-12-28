#!/usr/bin/env python3
"""场景库搜索/按剧情匹配：python3 search_scenes.py "审案 心声" [--cat 国风] [--limit 5]"""
import argparse, re
from pathlib import Path
LIB=Path.home()/"workspace/custom-skills/scene-library/references/场景库.md"
def main():
    ap=argparse.ArgumentParser();ap.add_argument("query",nargs="*",default=[]);ap.add_argument("--cat",default="");ap.add_argument("--limit",type=int,default=8);a=ap.parse_args()
    lines=[l.strip() for l in LIB.read_text(encoding="utf-8").splitlines() if re.match(r"^(-|\d+\.)\s*\[",l.strip())]
    terms=[t for q in a.query for t in re.split(r"[\s,，/]+",q) if t]
    scored=[]
    for l in lines:
        if a.cat and f"[{a.cat}]" not in l: continue
        s=sum(3 if t in l.split("：")[0] else 1 for t in terms if t in l)
        if terms and s==0: continue
        scored.append((s,l))
    scored.sort(key=lambda x:-x[0])
    print(f"场景库共{len(lines)}个，命中{len(scored)}个")
    for s,l in scored[:a.limit]: print(f"({s}) {l}")
if __name__=="__main__": main()
