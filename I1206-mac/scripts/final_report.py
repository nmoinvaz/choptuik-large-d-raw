#!/usr/bin/env python3
"""#1206 final fit and its checks at one (n_s, K) (criteria.md): the refit on every row but the exclusions, then

 - the excluded direct rows and D 1414 as predictions of the final fit: r = (formula - Delta) / sigma and z = r / sqrt(1 + v), v from the
   final fit's N^-1 (1024 bits);
 - the gap check: the other tables' rows at D 67.7 to 260 (qd, pinned, chain_fit, ladder_fit of delta_all.csv at the pinned commit) against
   the formula, each as (formula - Delta) / err, not fitted;
 - the stored formula_cut.json (n_s -9, K 28) on the same rows, for comparison;
 - the real-data mutation analog: the held-out fit with c_j + 10 sigma_j (j = 1, K/2, K) against the held-out sets.
Writes final/final_<tag>.json. The coefficient file itself is written by `formula_cut_refit.py --ns .. --K ..`.
    python3 final_report.py --ns -18.2 --K 32 [--tag primary] [--floor 1e-25] [--tilted-scale 1] [--drop-below 0]
"""
import csv
import json
import os
import subprocess
import sys

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import plants as P  # noqa: E402
import scan_lib as S  # noqa: E402
import scan_real as SR  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HERE = os.path.dirname(os.path.abspath(__file__))
E = P.E
GAP_KINDS = ("qd", "pinned", "chain_fit", "ladder_fit")


def gap_rows(commit):
    blob = subprocess.run(["git", "-C", R.HERE, "show", f"{commit}:hp/data/delta_all.csv"], check=True, capture_output=True, text=True).stdout
    out = []
    for r in csv.DictReader(blob.splitlines()):
        if r["kind"] in GAP_KINDS and r["err"]:
            out.append(R.Row(float(r["D"]), r["D"], arb(r["Delta"]), float(r["err"]), r["kind"], r["source"]))
    return out


def formula_at(c, ns, bits, row):
    ctx.prec = bits
    x = 2 * R.zeta(row, ns) - 1
    T = [arb(1), x]
    for _ in range(len(c) - 2):
        T.append(2 * x * T[-1] - T[-2])
    return sum((ck * t for ck, t in zip(c, T)), arb(0))


def main():
    ns, K, tag = float(arg("--ns", -18.2)), int(arg("--K", 32)), arg("--tag", "primary")
    floor, tscale = float(arg("--floor", 1e-25)), float(arg("--tilted-scale", 1))
    out = arg("--out", os.path.join(HERE, "..", "final"))
    os.makedirs(out, exist_ok=True)
    drop = float(arg("--drop-below", 0))
    rows = SR.load(floor, tscale, False, drop=drop)
    bits = 1024
    ctx.prec = bits
    T = R.basis(rows, ns, K, bits)
    fit_all = R.indices(rows, ("fit", "Ht", "Hd"))
    sf = R.System(rows, T, fit_all, K, bits)
    cf = sf.solve()
    dref = arb(R.ladder()[0])
    rep = dict(ns=ns, K=K, tag=tag, floor=floor, tilted_scale=tscale, drop_below=drop, Delta_inf_minus_ladder_over_E=float((sf.delta_inf(cf) - dref) / arb(E)))
    pr = []
    for r_i in [i for i, r in enumerate(rows) if r.role in ("excl", "drop") or r.D == R.VACUOUS_D]:
        r = rows[r_i]
        rr = float(sf.resid(cf, [r_i])[0])
        v = float(S.pred_var(sf, [r_i])[0])
        pr.append(dict(D=r.D, sigma=r.sigma, r=rr, v=v, z=rr / np.sqrt(1 + v), source=r.tag, role=r.role))
    rep["predictions"] = pr
    print(f"final fit n_s {ns:g} K {K} ({len(fit_all)} rows): Delta_inf - ladder = {rep['Delta_inf_minus_ladder_over_E']:.3g} E")
    print("excluded direct rows and D 1414 as predictions: D, sigma, r/sigma, v, z")
    for p in pr:
        print(f"  {p['D']:10.4f} {p['sigma']:9.2e} {p['r']:10.3g} {p['v']:9.3g} {p['z']:8.2f}  ({p['role']})")
    gap = gap_rows("fae52d9b")
    stored = json.load(open(os.path.join(R.HERE, "data", "formula_cut.json")))
    cst = [arb(c) for c in stored["c"]]
    kinds = {}
    for g in gap:
        d = formula_at(cf, ns, bits, g) - g.y
        ds = formula_at(cst, stored["n_s"], bits, g) - g.y
        kinds.setdefault(g.group, []).append((g.D, float(d / arb(g.sigma)), float(ds / arb(g.sigma)), float(d)))
    rep["gap"] = {}
    print("\ngap check, (formula - Delta) / err over the rows of each other table (the refit, then the stored n_s -9 formula):")
    for k, v in kinds.items():
        a = np.array(v)
        i, j = int(np.abs(a[:, 1]).argmax()), int(np.abs(a[:, 2]).argmax())
        rep["gap"][k] = dict(n=len(v), D_range=[float(a[:, 0].min()), float(a[:, 0].max())], max_abs_r_refit=float(np.abs(a[:, 1]).max()),
                             D_at_max_refit=float(a[i, 0]), max_abs_r_stored=float(np.abs(a[:, 2]).max()), D_at_max_stored=float(a[j, 0]),
                             median_abs_r_refit=float(np.median(np.abs(a[:, 1]))), max_abs_diff_refit=float(np.abs(a[:, 3]).max()))
        print(f"  {k:10s} {len(v):4d} rows D {a[:, 0].min():8.3f}-{a[:, 0].max():8.3f}: refit max |r| {rep['gap'][k]['max_abs_r_refit']:9.3g} at D "
              f"{a[i, 0]:.3f}, median {rep['gap'][k]['median_abs_r_refit']:.3g}; stored max |r| {rep['gap'][k]['max_abs_r_stored']:9.3g} at D {a[j, 0]:.3f}")
    # real-data mutation analog on the held-out fit
    st = R.System(rows, T, R.indices(rows, ("fit",)), K, bits)
    ct = st.solve()
    ht, hd = R.indices(rows, ("Ht",)), R.indices(rows, ("Hd",))
    v = dict(Ht=S.pred_var(st, ht), Hd=S.pred_var(st, hd))
    sj, _ = st.formal()
    m0 = S.metrics(st, ct, [r.y for r in rows], dref, bits, v)
    rep["held_out_unmutated"] = dict(max_zHt=float(np.abs(m0["zHt"]).max()), max_zHd=float(np.abs(m0["zHd"]).max()), dinf_over_E=m0["dinf"] / E)
    rep["mutations"] = {}
    print(f"\nheld-out fit: max|zHt| {rep['held_out_unmutated']['max_zHt']:.3g}, max|zHd| {rep['held_out_unmutated']['max_zHd']:.3g}, dDinf/E {m0['dinf'] / E:.3g}")
    for j in sorted({1, K // 2, K}):
        c = list(ct)
        c[j] = c[j] + arb(10 * sj[j])
        m = S.metrics(st, c, [r.y for r in rows], dref, bits, v)
        fire = dict(a=bool(np.abs(m["zHt"]).max() > S.MAXS), b=bool(np.abs(m["zHd"]).max() > S.MAXS), c=bool(abs(m["dinf"]) > E))
        rep["mutations"][j] = dict(fire=fire, max_zHt=float(np.abs(m["zHt"]).max()), max_zHd=float(np.abs(m["zHd"]).max()), dinf_over_E=m["dinf"] / E)
        print(f"  c_{j} + 10 sigma_j: fires {[k for k, f in fire.items() if f]}; max|zHt| {rep['mutations'][j]['max_zHt']:.3g} "
              f"max|zHd| {rep['mutations'][j]['max_zHd']:.3g} dDinf/E {m['dinf'] / E:.3g}")
    json.dump(rep, open(os.path.join(out, f"final_{tag}.json"), "w"), indent=1, default=float)
    print(f"written {os.path.join(out, f'final_{tag}.json')}")


if __name__ == "__main__":
    main()
