#!/usr/bin/env python3
import json,sys,pathlib
p=pathlib.Path(__file__).parent.parent/"references/提示词库.json"
data=json.loads(p.read_text())
q=" ".join(sys.argv[1:])
for e in data:
 if not q or q in e["name"]+e["category"]+e["action"]:
  print(e["id"],e["name"],e["category"]); print(e["prompt"]); print()
