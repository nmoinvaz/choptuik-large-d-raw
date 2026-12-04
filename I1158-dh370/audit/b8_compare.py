#!/usr/bin/env python3
"""Compares the outputs of b8_chain_regen.sh (run in place in the work copy) with the stored files of the checkout.
Writes results/b8_chain.json. Files named by the chain's commands (> file, >> file, --json=, --log=)."""
import json
import os
import re
import sys

SCR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCR)
import audit_run as ar  # noqa: E402

work = os.path.join(ar.REPO, "proof")
sh = open(os.path.join(ar.WORK, "runs", "b8_chain.out")).read()
names = set()
for m in re.finditer(r"(?:>>?|--json=|--log=|--lipcheck=)\s*([A-Za-z0-9_.\-]+\.(?:log|out|json))", sh):
    names.add(m.group(1))
res = {}
for n in sorted(names):
    if n == "/dev/null":
        continue
    res[n] = ar.compare(os.path.join(work, n), os.path.join(ar.CHECKOUT, n), {})
json.dump({"id": "b8_chain", "fam": "b8", "cmd": "b8_chain_regen.sh", "exit": 0, "expected_exit": 0, "files": res},
          open(os.path.join(SCR, "results", "b8_chain.json"), "w"), indent=1)
for n, v in res.items():
    print(n, v["status"], {k: v[k] for k in ("lines", "differ", "max_rel", "leaves") if k in v})

# mixed logs: text lines compared as text, JSON lines by leaf with run times ignored
for n, v in list(res.items()):
    if v["status"] != "differs" or not n.endswith(".out"):
        continue
    a = open(os.path.join(work, n)).read().splitlines()
    b = open(os.path.join(ar.CHECKOUT, n)).read().splitlines()
    if len(a) != len(b):
        continue
    bad, mx = 0, 0.0
    for x, y in zip(a, b):
        if x == y:
            continue
        if x.startswith("{") and y.startswith("{"):
            r = ar.cmp_jsonl([json.loads(x)], [json.loads(y)])
            if r["status"] != "equal":
                bad += 1
                mx = max(mx, r["max_rel"])
        else:
            bad += 1
            mx = 1.0
    res[n] = {"status": "equal" if not bad else "differs", "lines": len(a), "differ": bad, "max_rel": mx,
              "kind": "JSON lines by leaf, run times ignored"}
json.dump({"id": "b8_chain", "fam": "b8", "cmd": "b8_chain_regen.sh", "exit": 0, "expected_exit": 0, "files": res},
          open(os.path.join(SCR, "results", "b8_chain.json"), "w"), indent=1)
print("after the mixed-log pass:")
for n, v in res.items():
    if v["status"] != "equal":
        print(n, v)
