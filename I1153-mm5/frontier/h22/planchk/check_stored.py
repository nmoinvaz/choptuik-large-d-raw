#!/usr/bin/env python3
"""check_stored.py LOG WALK.json [--factor=F] [--mutate] : the stored-plan |F| of rii.py --check_only (line "plan stored; |F| x") against the
walk record's final |F|; ok when the ratio lies in [1/F, F] (F = 2 unless t5 says another). Exit 0 ok, 1 not. --mutate multiplies the
logged |F| by 10x F and must fail."""
import json, re, sys
log, walk = sys.argv[1], sys.argv[2]
m = re.search(r"plan stored; \|F\| ([0-9.]+e[+-][0-9]+)", open(log).read())
if not m:
    print("no stored-plan |F| line in", log); sys.exit(1)
fac = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--factor=")), 2.0)
f = float(m.group(1)) * (10 * fac if "--mutate" in sys.argv else 1)
w = float(json.load(open(walk))["F"])
r = f / w
ok = 1 / fac <= r <= fac
print(f"stored |F| {f:.3e}, walk record's final |F| {w:.3e}, ratio {r:.3f}: {'ok' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
