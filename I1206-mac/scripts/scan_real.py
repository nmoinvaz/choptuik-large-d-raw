#!/usr/bin/env python3
"""#1206 real-data scan (criteria.md, "Scan, selection and pass rule" and Amendment 3): the K scan at each n_s on the real rows, and its variants.

Rows as formula_cut_refit.load_rows (data pinned at --data-commit, the tilted rows of step1/tilted_points.csv); the held-out fit leaves out H_t
and H_d. Prints per n_s the table of the scan, the selected K, and for no selection the K of the smallest W with the bar it misses, by how
much, and at which D. Variants (a tag in the output): --floor (sigma floor of the direct rows), --tilted-scale (scales the single-M tilted
sigma), --include-excluded 1 (the seven excluded direct rows join the fit), --drop-below D (Amendment 5: the direct rows under D leave the
fit and the bars).
    python3 scan_real.py [--ns -18.2,-18.0,-18.5,-19.0,-19.3,-20.0] [--tag primary] [--floor 1e-25] [--tilted-scale 1] [--include-excluded 0]
                         [--drop-below 0] [--tilted FILE] [--out DIR]
"""
import json
import os
import sys
import time

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import plants as P  # noqa: E402
import scan_lib as S  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HERE = os.path.dirname(os.path.abspath(__file__))
KS, E = P.KS, P.E


def load(floor, tscale, incl, tilted=None, commit=os.environ.get("DATA_COMMIT", "fae52d9b"), drop=0.0):
    rows = R.load_rows(commit, tilted or P.TILTED, floor)
    for r in rows:
        if r.group == "tilted" and r.tag.startswith("model"):
            r.sigma *= tscale
        if incl and r.role == "excl":
            r.role = "fit"
        if r.group == "direct" and r.D < drop:      # Amendment 5: predicted and reported, in no fit and no bar
            r.role = "drop"
    return rows


def worst_rows(rows, m, key, role):
    idx = R.indices(rows, (role,))
    z = np.abs(m[key])
    j = int(np.argmax(z))
    return float(z[j]), rows[idx[j]].D


def main():
    t0 = time.time()
    tag = arg("--tag", "primary")
    out = arg("--out", os.path.join(HERE, "..", "real"))
    os.makedirs(out, exist_ok=True)
    nss = [float(x) for x in arg("--ns", "-18.2,-18.0,-18.5,-19.0,-19.3,-20.0").split(",")]
    floor, tscale, incl = float(arg("--floor", 1e-25)), float(arg("--tilted-scale", 1)), arg("--include-excluded", "0") == "1"
    drop = float(arg("--drop-below", 0))
    rows = load(floor, tscale, incl, arg("--tilted", None), drop=drop)
    ctx.prec = 1024
    di_str, _ = R.ladder()
    dref = arb(di_str)
    y = [r.y for r in rows]
    print(f"[{tag}] floor {floor:g}, tilted sigma x{tscale:g}, excluded rows {'in the fit' if incl else 'out'}; {sum(r.role == 'fit' for r in rows)} fit rows, "
          f"H_t {sum(r.role == 'Ht' for r in rows)}, H_d {sum(r.role == 'Hd' for r in rows)}; setup {time.time() - t0:.0f} s")
    rep = dict(tag=tag, floor=floor, tilted_scale=tscale, include_excluded=incl, E=E, Delta_inf_ladder=di_str, scans={})
    for ns in nss:
        sc = P.Scan(rows, ns)
        res, ok, Ksel, Kbest = sc.run(y, dref)
        print(f"\n== n_s {ns:g}: selected K {Ksel} (with (a)-(c) read from the 1024-bit fit at every K: {sc.Ksel1024})")
        entries = {}
        for K in KS:
            d = res[K]
            p = d["p"]
            m = d["m"][p["source"]]
            zt, Dt = worst_rows(rows, m, "zHt", "Ht")
            zd, Dd = worst_rows(rows, m, "zHd", "Hd")
            sj, sinf = sc.formal(K, 1024)
            print(P.row(K, d) + f"  | worst z: Ht {zt:.3g} at D {Dt:g}, Hd {zd:.3g} at D {Dd:g}; formal sigma(Dinf) {sinf:.2e}")
            entries[K] = dict(passes=p, max_zHt=zt, D_zHt=Dt, max_zHd=zd, D_zHd=Dd, max_rHt=float(np.abs(m["rHt"]).max()),
                              max_rHd=float(np.abs(m["rHd"]).max()), dinf_over_E=m["dinf"] / E, formal_sigma_dinf=sinf,
                              zHt=[float(v) for v in m["zHt"]], zHd=[float(v) for v in m["zHd"]],
                              vHt=[float(v) for v in sc.v[K]["Ht"]], vHd=[float(v) for v in sc.v[K]["Hd"]])
        W = {K: res[K]["p"]["W"] for K in KS}
        rep["scans"][f"{ns:g}"] = dict(Ksel=Ksel, Ksel_1024_reading=sc.Ksel1024, Kbest=Kbest, W=W, entries=entries)
        if Ksel is None:
            e = entries[Kbest]
            miss = [name for name, flag in (("a (H_t z)", e["passes"]["a"]), ("b (H_d z)", e["passes"]["b"]), ("c (Delta_inf)", e["passes"]["c"]),
                                           ("d (precision)", e["passes"]["d"])) if not flag]
            print(f"   no K passes at two successive scan points. Smallest W {W[Kbest]:.3g} at K {Kbest}: misses {', '.join(miss) or 'none'}; "
                  f"max|z| H_t {e['max_zHt']:.3g} at D {e['D_zHt']:g}, H_d {e['max_zHd']:.3g} at D {e['D_zHd']:g}, dDelta_inf = {e['dinf_over_E']:.3g} E")
    json.dump(rep, open(os.path.join(out, f"scan_{tag}.json"), "w"), indent=1, default=float)
    print(f"\ndone in {time.time() - t0:.0f} s; written {os.path.join(out, f'scan_{tag}.json')}")


if __name__ == "__main__":
    main()
