#!/usr/bin/env python3
"""showdiff.py ID [N]: the differing normalized lines of unit ID's outputs against the stored files."""
import difflib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_run as A
r = json.load(open(f"results/{sys.argv[1]}.json")); n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
for f, v in r["files"].items():
    if v["status"] == "equal":
        continue
    print("==", f, v["status"], {k: x for k, x in v.items() if k in ("differ", "max_rel", "structural", "kind", "lines")})
    new = os.path.join("new", r["id"], f.replace("/", "__"))
    if not os.path.exists(new) or f.endswith(".json"):
        continue
    a = [A.WROTE.sub(r"\1 P", A.HDR.sub("H", A.TIM2.sub("Ts", x))) for x in A.sc.norm_text(new, False) if not A.WRAP.match(x)]
    b = [A.WROTE.sub(r"\1 P", A.HDR.sub("H", A.TIM2.sub("Ts", x))) for x in A.sc.norm_text(os.path.join(A.CHECKOUT, f), False) if not A.WRAP.match(x)]
    k = 0
    for l in difflib.unified_diff(b, a, "stored", "new", n=0, lineterm=""):
        if l.startswith(("---", "+++", "@@")):
            continue
        print("  ", l[:230]); k += 1
        if k >= n * 2: break
