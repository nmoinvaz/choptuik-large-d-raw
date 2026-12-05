#!/usr/bin/env python3
"""summ_F.py DIAGF.json... [--shift=X]: per iterate of a b3_diag3 --path=F replay: |F|, first |dz|, dDelta, Delta - Delta(ref), the lam taken;
then the B3 verdict: recovered iff the last block has |F| <= 1e-50 and |Delta - ref - shift| <= 1e-24. --shift=1e-12 is the control that must miss."""
import json
import sys

opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
shift = float(opt.get("shift", 0.0))
rc = 0
for f in (a for a in sys.argv[1:] if not a.startswith("--")):
    r = json.load(open(f))
    print(f"== {f}: plant {r['plant']} D {r['D']} kf {r['kfreeze']}")
    for b in r["iters"]:
        lam = b.get("lam", "-" if "trials" not in b else ("stalled" if b.get("stalled") else "?"))
        print(f"  it {b['it']} F {b['F']:.3e} dz {b['dz']:.3e} dDelta {b['dDelta']:+.3e} Delta-ref {b.get('Delta_minus_ref', float('nan')):+.3e} lam {lam}")
    last = r["iters"][-1]
    ok = last["F"] <= 1e-50 and abs(last["Delta_minus_ref"] - shift) <= 1e-24
    print(f"  B3 (shift {shift:g}): {'recovered' if ok else 'not recovered'} after {len(r['iters'])} blocks, last |F| {last['F']:.3e}")
    rc |= 0 if ok else 1
sys.exit(rc)
