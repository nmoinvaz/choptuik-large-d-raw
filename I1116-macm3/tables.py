#!/usr/bin/env python3
"""Tables of ell_coll.py eig records: per run (tag) the eigenvalue nearest NEAR, with resolution and diagnostics.
usage: python3 tables.py RECORDS.jsonl NEAR [REF ...]"""
import json, sys

recs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
near = float(sys.argv[2])
refs = [float(v) for v in sys.argv[3:]]
best = {}
for r in recs:
    key = (r.get("state", ""), r.get("tag", ""))
    d = abs(complex(r["lam_re"], r["lam_im"]) - near)
    if key not in best or d < best[key][0]:
        best[key] = (d, r)
print("| state | run | points | E | P | u_L | K | λ₁ | " + " | ".join(f"λ₁ − {v}" for v in refs) +
      " | residual | condition | translation residual |")
print("|---|---|---|---|---|---|---|---|" + "---|" * len(refs) + "---|---|---|")
for (st, tag), (_, r) in best.items():
    lam = r["lam_re"]
    cond = "-" if r.get("cond") is None else f"{r['cond']:.1e}"
    print(f"| {st} | {tag} | {r['nc']} | {r['E']} | {r['P']} | {r['uL']} | {r['K']} | {lam:.12f} | " +
          " | ".join(f"{lam - v:+.2e}" for v in refs) + f" | {r['res']:.1e} | {cond} | {r.get('trans_res', float('nan')):.1e} |")
