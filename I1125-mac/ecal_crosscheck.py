"""Cross-check of `ladder_d1e6.py ecal` on the validation seeds 21-40 against planted_main.json (python3 ecal_crosscheck.py
ecal_x20_check.json x20). Compares, per truth, each seed's whole-ladder E (planted Et x Ft) and the largest forward |z| and
the number of unrun forward fits per point over all 20 seeds (the seed without a whole-ladder quote included, as in
planted_main). Exits 1 on a difference above 1e-9 relative, or an unrun count that differs."""
import json
import os
import sys

H = os.path.dirname(os.path.abspath(__file__))
chk = json.load(open(sys.argv[1] if os.path.isabs(sys.argv[1]) else os.path.join(H, sys.argv[1])))
lk = sys.argv[2]
pm = json.load(open(os.path.join(H, "planted_main.json")))["ladders"][lk]
Ft = pm["Ft"]
assert abs(Ft - chk["Ft"]) < 1e-12
ncal = 20
bad = 0
rows = []
for k in ["T1", "T2", "T3", "T4", "T5"]:
    cols = chk["truths"][k]["cols"]
    pc = pm["truths"][k]["cols"]
    dE = 0.0
    nq_m = nq_p = 0
    for j, c in enumerate(cols):
        p = pc[ncal + j]
        if p is None:
            nq_p += 1
            nq_m += c["E"] is None
            bad += c["E"] is not None
            continue
        if c["E"] is None:
            nq_m += 1
            bad += 1
            continue
        dE = max(dE, abs(c["E"] - Ft * p["Et"]) / (Ft * p["Et"]))
    held = pm["held"]["fwd " + k]
    pts = chk["fwd_points"]
    mz, un = {}, {}
    for pi, D in enumerate(pts):
        v = [c["fz"][pi] for c in cols]
        mz[D] = max([x for x in v if x is not None], default=None)
        un[D] = sum(1 for x in v if x is None)
    ddz = 0.0
    dun = 0
    for D in pts:
        pz = held["maxz_by_D"].get("%g" % D)
        if (pz is None) != (mz[D] is None):
            dun += 1
        elif pz is not None:
            ddz = max(ddz, abs(pz - mz[D]) / pz)
        dun += abs(held["unchecked_by_D"].get("%g" % D, 0) - un[D])
    rows.append((k, dE, nq_m, nq_p, ddz, dun))
    bad += dE > 1e-9 or ddz > 1e-9 or dun > 0
print("| truth | max rel diff of E | no-quote seeds (here, planted_main) | max rel diff of largest forward |z| | unrun-count differences |")
print("|---|---|---|---|---|")
for k, dE, a, b, dz, du in rows:
    print("| %s | %.1e | %d, %d | %.1e | %d |" % (k, dE, a, b, dz, du))
print("cross-check %s: %s" % (lk, "PASS" if bad == 0 else "FAIL (%d differences)" % bad))
sys.exit(1 if bad else 0)
