#!/usr/bin/env python3
"""summ.py DIAG.json...: per iterate the weak spectrum and each trial's acceptance ratios (b3_diag3.py records)."""
import json
import sys

for p in sys.argv[1:]:
    r = json.load(open(p))
    print(f"== {p}: D {r['D']} kf {r['kfreeze']} plant {r['plant']}")
    for b in r["iters"]:
        sg = b["sigma"]
        print(f" it {b['it']}: |F| {b['F']:.3e}  max|dz| {b['dz']:.3e}  dDelta {b['dDelta']:+.2e}  piv_min {b['piv'][0]:.2e}  "
              f"sigma[0,2,4,6] {sg[0]:.1e} {sg[2]:.1e} {sg[4]:.1e} {sg[6]:.1e}  free share max/2-norm {b['free_share_max']:.4f}/{b['free_share_2']:.6f}"
              f"  free dDelta {b['free_delta_part']:+.1e}")
        for t in b.get("trials", []):
            if "exception" in t:
                print(f"    lam {t['lam']:<8.5g} exception {t['exception']}")
                continue
            print(f"    lam {t['lam']:<8.5g} |F|/|F0| {t['F_residual'] / b['F']:.2e}  2-norm ratio {t['n2_ratio']:.4f}  armijo {str(t['armijo']):5}  "
                  f"dz/dz0 {t['ratio_dz']:.4f}  junk-removed ratio {t['ratio_proj'] if t['ratio_proj'] is None else round(t['ratio_proj'], 4)}  "
                  f"dDelta {t['dDelta']:+.2e}  accepted {t['accepted']}")
        if b.get("stalled"):
            print("    STALLED")
