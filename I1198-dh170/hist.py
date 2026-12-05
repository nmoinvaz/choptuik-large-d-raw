#!/usr/bin/env python3
"""hist.py REC.jsonl...: conv, final |F| and each iterate of the polish history (F, first correction, dDelta, lam taken)."""
import json
import sys

for p in sys.argv[1:]:
    r = json.loads(open(p).readline())
    print(f"== {p}: plant {r['plant']} conv {r['conv']} |F| {r['F']:.3e} steps {r['steps']} s {r['seconds']} state {r['source'].split('/')[-1]}")
    for h in r["hist"]:
        fn, dn = h.get("F_new"), h.get("dz_new")
        print(f"   it {h['it']} F {h['F']:.3e} dz {h['dz']:.3e} dDelta {h.get('dDelta', float('nan')):+.2e} piv {h['piv'][0]:.2e} lam {h.get('lam')} "
              f"F_new {'-' if fn is None else format(fn, '.3e')} dz_new {'-' if dn is None else format(dn, '.3e')}")
