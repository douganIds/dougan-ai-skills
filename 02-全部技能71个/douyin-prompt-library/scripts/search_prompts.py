#!/usr/bin/env python3
import json,sys,pathlib
data=json.loads((pathlib.Path(__file__).parent.parent/"references/提示词库.json").read_text())
q=" ".join(sys.argv[1:])
for e in data:
 if not q or q in e["category"]+e["name"]+e["prompt"]:
  print(e["id"],e["category"],e["name"]);print(e["prompt"]);print()
