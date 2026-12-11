#!/usr/bin/env python3
"""R1 (CRITERIA.md): compare part2.py real output with the report's real_C.json for the windows both have.
   compare_real.py NEW.json OLD.json  -> prints each check, exits 1 if any fails"""
import json, sys
new, old = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
bad = 0
for w in sorted(set(new) & set(old), key=float):
    n, o = new[w], old[w]
    ok = n["verdict"] == o["verdict"]
    print(f"window {w}: verdict new {n['verdict']} old {o['verdict']} {'ok' if ok else 'FAIL'}"); bad += not ok
    for f in o["best"]:
        a, b = n["best"][f], o["best"][f]
        okk = (a["K"] == b["K"]) and (a.get("j") == b.get("j"))
        print(f"  {f}: K new {a['K']} old {b['K']} j {a.get('j')}/{b.get('j')} {'ok' if okk else 'FAIL'}"); bad += not okk
        loo_rel = abs(a["loo"] - b["loo"]) / abs(b["loo"])
        okl = loo_rel <= 1e-3
        print(f"     LOO rel diff {loo_rel:.2e} {'ok' if okl else 'FAIL'}"); bad += not okl
        if f in "PQ":
            dth = abs(a["theta"] - b["theta"]); tol = 1e-7
            okt = dth <= tol
            print(f"     theta diff {dth:.2e} (tol {tol:g}) {'ok' if okt else 'FAIL'}"); bad += not okt
        for D in ("3.02", "3.01", "3.0"):
            d = abs(n["pred"][f][D] - o["pred"][f][D])
            tol = 1e-9 if f != "Q" else 1e-6
            okd = d <= tol
            print(f"     pred {D}: diff {d:.2e} (tol {tol:g}) {'ok' if okd else 'FAIL'}"); bad += not okd
print("TOTAL failures:", bad)
sys.exit(1 if bad else 0)
