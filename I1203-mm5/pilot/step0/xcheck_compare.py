#!/usr/bin/env python3
"""step 0: D_m of this machine at the stored D 3.044375 M' 96 state against win2's scan (I1078-win2/scan_m96.jsonl) at the same
lam. Bar (criteria.md): signs equal, |ln|det| difference| <= 1e-6. The control (--mutate=shift) adds 1e-5 to this machine's ln|det|:
it must fail.   python3 -I xcheck_compare.py MINE.jsonl WIN2_SCAN.jsonl [--mutate=shift]"""
import json, sys
mine = {x["lam"]: x for x in (json.loads(l) for l in open(sys.argv[1])) if x.get("kind") == "det" and x["which"] == "m"}
ref = {x["lam"]: x for x in (json.loads(l) for l in open(sys.argv[2])) if x.get("kind") == "det" and x["which"] == "m"}
shift = 1e-5 if "--mutate=shift" in sys.argv else 0.0
ok = True
for lam in sorted(mine):
    a, b = mine[lam], ref[lam]
    d = a["ln"] + shift - b["ln"]
    good = a["sign"] == b["sign"] and abs(d) <= 1e-6
    ok &= good
    print(f"lam {lam}: sign {a['sign']:+.0f} / win2 {b['sign']:+.0f}, ln|det| {a['ln'] + shift!r} / win2 {b['ln']!r}, diff {d:+.2e} (bar 1e-6), pivot ratio {a['ratio']:.2e} / {b['ratio']:.2e}, "
          f"F_out {a['F_out']:.3e} / {b['F_out']:.3e}, F_m {a['F_m']:.3e} / {b['F_m']:.3e}, steps_m {a['steps_m']} / {b['steps_m']}: {'ok' if good else 'FAIL'}")
print(f"xcheck{' --mutate=shift' if shift else ''}: {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
