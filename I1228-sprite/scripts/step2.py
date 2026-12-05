#!/usr/bin/env python3
"""#1228 steps 2 and 3 and the engine checks E0 (rules in REPORT.md): the A7 fit, the fit with the four new direct rows, leave-one-out over them.

    HP_DIR=$HOME/w1228/hp nice -n 10 ~/venv/bin/python -I step2.py OUTDIR
"""
import csv
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from flint import arb, ctx  # noqa: E402

import fitlib as L  # noqa: E402

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
t0 = time.time()
log = open(os.path.join(out, "step2.out"), "w")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.write(s + "\n")
    log.flush()


R = L.R
rows = L.load_a7_rows()
n_use = len(rows)
recs = L.new_direct_records()
new_idx = []
for Ds, Dl, sig, path in recs:
    new_idx.append(len(rows))
    rows.append(L.make_row(Ds, Dl, sig, "direct", path, "new"))
GRID = [70.0 + 10 * k for k in range(18)]                        # 70 .. 240
grid_idx = []
for D in GRID:
    grid_idx.append(len(rows))
    rows.append(L.synth_row(f"{D:.1f}", 1.0, "grid"))
P(f"rows {n_use} A7 + {len(new_idx)} new + {len(grid_idx)} grid; loaded in {time.time() - t0:.0f} s")
for i, (Ds, Dl, sig, path) in zip(new_idx, recs):
    P(f"  new row D {Ds}: Delta {Dl}  err_sum {sig!r}  ({path})")

stored = {48: json.load(open(os.path.join(out, "..", "step1", "K48.json"))),
          56: json.load(open(os.path.join(L.RAW, "I1206-mac", "final", "formula_cut_refit_ns-18.2_K56_a7.json")))}
ladder_di, E = R.ladder()
P(f"ladder Delta_inf {ladder_di}, E {E:.4e}")
ctx.prec = 256
EPS = 1e-40


def cdiff(c, strs):
    ctx.prec = 512
    return max(float(abs(a - arb(s))) for a, s in zip(c, strs))


def fl(x):
    return float(x)


res = {"E": E, "ladder_Delta_inf": ladder_di, "new_rows": [dict(D=r[0], Delta=r[1], err_sum=r[2], file=r[3]) for r in recs], "grid": GRID, "fits": {}, "loo": {}, "checks": {}}
tab = {}
for bits in (256, 1024):
    for K in (48, 56):
        t1 = time.time()
        B = L.Base(rows, K, bits)
        c0, N0, cert0 = B.solve()
        add_all = [B.item(i) for i in new_idx]
        c1, N1, cert1 = B.solve(add=add_all)
        # full rebuild with the four rows in the row list
        sy = R.System(rows, B.T, B.use + new_idx, K, bits)
        cf = sy.solve()
        ctx.prec = bits
        key = f"K{K}_b{bits}"
        r = {}
        r["certified"] = [cert0, cert1, sy.certified]
        if bits == 256:
            r["A7_vs_stored_c"] = cdiff(c0, stored[K]["c"])                    # E0(a)
        r["rank1_vs_rebuild_c"] = float(max(abs(a - b) for a, b in zip(c1, cf)))     # E0(b)
        dg = lambda c: [B.value(c, B.T[i]) for i in grid_idx]  # noqa: E731
        g0, g1, gf = dg(c0), dg(c1), dg(cf)
        r["rank1_vs_rebuild_grid"] = max(float(abs(a - b)) for a, b in zip(g1, gf))
        r["rank1_vs_rebuild_dinf"] = float(abs(B.delta_inf(c1) - B.delta_inf(cf)))
        # fit summaries
        Ninv0, Ninv1 = B.inv(N0), B.inv(N1)
        dinf0, dinf1 = B.delta_inf(c0), B.delta_inf(c1)
        r0 = B.resid(c0, B.use)
        extra = [B.item(i) for i in new_idx]
        r1 = B.resid(c1, B.use, extra)
        n1 = len(B.use) + len(new_idx)
        r["A7"] = dict(dinf=dinf0.str(25, radius=False), dinf_minus_ladder=float(dinf0 - arb(ladder_di)), max_r=float(np.abs(r0).max()),
                       chi2_dof=float((r0 ** 2).sum() / (len(B.use) - K - 1)), formal_dinf=B.formal_dinf(Ninv0))
        r["new"] = dict(dinf=dinf1.str(25, radius=False), dinf_minus_ladder=float(dinf1 - arb(ladder_di)), dinf_minus_A7=float(dinf1 - dinf0),
                        max_r=float(np.abs(r1).max()), max_r_old_rows=float(np.abs(r1[:len(B.use)]).max()), max_r_new_rows=float(np.abs(r1[len(B.use):]).max()),
                        r_new_rows=[float(x) for x in r1[len(B.use):]], chi2_dof=float((r1 ** 2).sum() / (n1 - K - 1)), formal_dinf=B.formal_dinf(Ninv1))
        r["grid_A7"] = [g.str(25, radius=False) for g in g0]
        r["grid_new"] = [g.str(25, radius=False) for g in g1]
        r["grid_formal_sigma_A7"] = [float(B.var(Ninv0, B.T[i]).sqrt()) for i in grid_idx]
        r["grid_formal_sigma_new"] = [float(B.var(Ninv1, B.T[i]).sqrt()) for i in grid_idx]
        tab[key] = dict(g0=g0, g1=g1, d1=dinf1)
        res["fits"][key] = r
        P(f"== K {K} at {bits} bits ({time.time() - t1:.0f} s), certified {r['certified']}")
        for k in ("A7_vs_stored_c", "rank1_vs_rebuild_c", "rank1_vs_rebuild_grid", "rank1_vs_rebuild_dinf"):
            if k in r:
                P(f"  {k}: {r[k]:.3e}")
        P("  A7 :", json.dumps(r["A7"]))
        P("  new:", json.dumps(r["new"]))
        if bits == 256:
            # C3: leave-one-out over the new rows, and the A7-only prediction
            loo = {}
            for j, i in enumerate(new_idx):
                row = rows[i]
                y = row.y
                s = row.sigma
                others = [B.item(k) for k in new_idx if k != i]
                cl, Nl, certl = B.solve(add=others)
                vl = B.value(cl, B.T[i])
                Nli = B.inv(Nl)
                v = float(B.var(Nli, [t / arb(s) for t in B.T[i]]))
                loo[row.Ds] = dict(pred=vl.str(25, radius=False), miss=float(vl - y), miss_err_sum=float((vl - y) / arb(s)), z=float((vl - y) / arb(s)) / np.sqrt(1 + v),
                                   v=v, certified=certl)
            a7 = {}
            for i in new_idx:
                row = rows[i]
                va = B.value(c0, B.T[i])
                v = float(B.var(Ninv0, [t / arb(row.sigma) for t in B.T[i]]))
                a7[row.Ds] = dict(pred=va.str(25, radius=False), miss=float(va - row.y), miss_err_sum=float((va - row.y) / arb(row.sigma)),
                                  z=float((va - row.y) / arb(row.sigma)) / np.sqrt(1 + v), v=v)
            res["loo"][f"K{K}"] = dict(LOO3=loo, A7_only=a7)
            P(f"  LOO-3 and A7-only misses (formula - Delta; err_sum units; z = r/(sigma sqrt(1+v))):")
            for Ds in loo:
                P(f"    D {Ds}: LOO-3 miss {loo[Ds]['miss']:+.3e} = {loo[Ds]['miss_err_sum']:+.2f} err_sum (z {loo[Ds]['z']:+.2f}, v {loo[Ds]['v']:.3g}); "
                  f"A7-only miss {a7[Ds]['miss']:+.3e} = {a7[Ds]['miss_err_sum']:+.2f} err_sum (z {a7[Ds]['z']:+.2f}); A7-only pred {a7[Ds]['pred']}")

# E0 / C3a checks
chk = res["checks"]
f256_48, f256_56 = res["fits"]["K48_b256"], res["fits"]["K56_b256"]
chk["E0a"] = dict(K48=f256_48["A7_vs_stored_c"], K56=f256_56["A7_vs_stored_c"], ok=max(f256_48["A7_vs_stored_c"], f256_56["A7_vs_stored_c"]) <= EPS)
chk["E0b"] = dict(max_c=max(res["fits"][k]["rank1_vs_rebuild_c"] for k in res["fits"]),
                  max_grid=max(res["fits"][k]["rank1_vs_rebuild_grid"] for k in res["fits"]), max_dinf=max(res["fits"][k]["rank1_vs_rebuild_dinf"] for k in res["fits"]))
chk["E0b"]["ok"] = max(chk["E0b"]["max_grid"], chk["E0b"]["max_dinf"], chk["E0b"]["max_c"]) <= 1e-30
d_grid = {K: max(float(abs(a - b)) for a, b in zip(tab[f"K{K}_b256"]["g1"], tab[f"K{K}_b1024"]["g1"])) for K in (48, 56)}
ctx.prec = 512
d_dinf = {K: float(abs(tab[f"K{K}_b256"]["d1"] - tab[f"K{K}_b1024"]["d1"])) for K in (48, 56)}
chk["E0c"] = dict(grid_256_vs_1024=d_grid, dinf_256_vs_1024=d_dinf, ok=max(d_grid.values()) <= 1e-30 and max(d_dinf.values()) <= 1e-30)
l48, a48 = res["loo"]["K48"]["LOO3"], res["loo"]["K48"]["A7_only"]
q187, q150 = a48["187.5"]["miss"], a48["150.0"]["miss"]
chk["C3a"] = dict(miss_187_5=q187, quoted_187_5=4.7e-20, rel_187_5=abs(q187 - 4.7e-20) / 4.7e-20, miss_150=q150, quoted_150=1.25e-18, rel_150=abs(abs(q150) - 1.25e-18) / 1.25e-18,
                  pred_150=a48["150.0"]["pred"], quoted_pred_150="1.711867026613914796452512", pred_150_equal=a48["150.0"]["pred"] == "1.711867026613914796452512")
chk["C3a"]["ok"] = chk["C3a"]["rel_187_5"] <= 0.05 and chk["C3a"]["rel_150"] <= 0.05 and chk["C3a"]["pred_150_equal"]
# E0 mutation controls at K 48, 256 bits
B = L.Base(rows, 48, 256)
c0, N0, _ = B.solve()
g0 = [B.value(c0, B.T[i]) for i in grid_idx]
cm, _, _ = B.solve(sub=[B.item(i) for i in new_idx])                                   # downdate (the new rows are not in N0): flipped sign
gm = [B.value(cm, B.T[i]) for i in grid_idx]
mut_sign = max(float(abs(a - b)) for a, b in zip(g0, gm))
i150 = new_idx[0]
y_shift = rows[i150].y + arb("1e-18")
cs, _, _ = B.solve(add=[B.item(k) if k != i150 else B.item(k, y_shift) for k in new_idx])
cn, _, _ = B.solve(add=[B.item(k) for k in new_idx])
mut_y = float(abs(B.value(cs, B.T[i150]) - B.value(cn, B.T[i150])))
chk["E0m"] = dict(sign_flip_moves_grid_by=mut_sign, y_shift_moves_value_at_D150_by=mut_y, ok=mut_sign > 1e-19 and mut_y > 1e-20)
P("== checks")
for k, v in chk.items():
    P(f"  {k}: {json.dumps(v)}")

# grid table
with open(os.path.join(out, "grid.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["D", "K48_A7", "K56_A7", "K56-K48_A7", "K48_new", "K56_new", "K56-K48_new", "formal_sigma_K48_A7", "formal_sigma_K48_new", "formal_sigma_K56_A7", "formal_sigma_K56_new"])
    ctx.prec = 256
    for j, D in enumerate(GRID):
        a48, a56, n48, n56 = (tab["K48_b256"]["g0"][j], tab["K56_b256"]["g0"][j], tab["K48_b256"]["g1"][j], tab["K56_b256"]["g1"][j])
        f48, f56 = res["fits"]["K48_b256"], res["fits"]["K56_b256"]
        w.writerow([f"{D:g}", a48.str(25, radius=False), a56.str(25, radius=False), f"{float(a56 - a48):.4e}", n48.str(25, radius=False), n56.str(25, radius=False),
                    f"{float(n56 - n48):.4e}", f"{f48['grid_formal_sigma_A7'][j]:.3e}", f"{f48['grid_formal_sigma_new'][j]:.3e}",
                    f"{f56['grid_formal_sigma_A7'][j]:.3e}", f"{f56['grid_formal_sigma_new'][j]:.3e}"])
json.dump(res, open(os.path.join(out, "step2.json"), "w"), indent=1)
P(f"done in {time.time() - t0:.0f} s")
