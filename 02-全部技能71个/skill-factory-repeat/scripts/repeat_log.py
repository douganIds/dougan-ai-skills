#!/usr/bin/env python3
"""重复活台账计数：add <活名> / list。本地原创。"""
import sys, pathlib
LEDGER = pathlib.Path(__file__).resolve().parent.parent / "references" / "重复活台账.md"
def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); return
    if sys.argv[1] == "list":
        print(LEDGER.read_text(encoding="utf-8")); return
    if sys.argv[1] == "add" and len(sys.argv) > 2:
        name = " ".join(sys.argv[2:])
        text = LEDGER.read_text(encoding="utf-8")
        if name in text:
            print(f"已在台账: {name}（次数+1请更新台账，≥2提议、≥3成技能）")
        else:
            LEDGER.write_text(text.rstrip() + f"\n| {name} | 1 | 观察中 | - |\n", encoding="utf-8")
            print(f"已记台账: {name} 第1次")
        return
    print(__doc__)
if __name__ == "__main__":
    main()
