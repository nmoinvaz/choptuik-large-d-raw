#!/usr/bin/env python3
"""#1221: the real rows. LOO, the extrapolation matrix, the three targets, and the controls (REPORT.md section 0.4, 0.3, 0.5).

    nice -n 10 ~/venv/bin/python -I real.py WORKTREE PREDICT_E.csv PLANTED.json OUT.json
WORKTREE: the code repository (for hp/data/ladder_fit_band.csv). PREDICT_E.csv: predict.py's output for D 206 .. 150.
"""
import csv
import json
import os
import sys
from decimal import Decimal
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
import tailfit as tf  # noqa: E402

WT, PE, PL, OUT = sys.argv[1:5]
U = tf.U
rows = tf.load_rows()
n = len(rows)

# E(D) by exact decimal
E = {}
for r in csv.DictReader(open(os.path.join(WT, "hp/data/ladder_fit_band.csv"))):
    E[Fraction(Decimal(r["D"]))] = (float(r["E"]), "hp/data/ladder_fit_band.csv")
for r in csv.DictReader(open(PE)):
    E[Fraction(Decimal(r["D_str"]))] = (float(r["E"]), "hp/i1087/predict.py (predict_E.csv)")


def Eof(Dstr):
    return E[Fraction(Decimal(Dstr))]


pl = json.load(open(PL))
cal = pl["err_sum"]["cal"]


def Fof(name):
    return max(cal[f"{t}|{name}"]["F"] for t in ("P1", "P2", "P3"))


y = [r["T"] for r in rows]
sig = [mp.mpf(r["err_sum"]) / U for r in rows]
res = []
for scn in tf.scenarios(rows):
    name, kind, fit, Dt, ti = scn
    p = tf.run_scn(rows, scn, y, sig)
    F = Fof(name)
    bar = float(max(p["h"], p["s"]) * U) * F
    d = dict(name=name, kind=kind, n_fit=len(fit), D=float(Dt), pred=float(p["value"] * U), central=list(p["central"]),
             h=float(p["h"] * U), s=float(p["s"] * U), F=F, u=bar, lo=float(p["lo"] * U), hi=float(p["hi"] * U),
             cand_vals=[float(v * U) for v in p["vals"]])
    if ti is not None:
        miss = d["pred"] - float(rows[ti]["T"] * U)
        Ev, src = Eof(rows[ti]["D_str"])
        d.update(D_str=rows[ti]["D_str"], T=float(rows[ti]["T"] * U), miss=miss, E=Ev, E_src=src, m=abs(miss) / Ev,
                 z_u=abs(miss) / bar, z_sigma=abs(miss) / rows[ti]["err_sum"], err_sum=rows[ti]["err_sum"],
                 gap=float(min(rows[i]["D"] for i in fit) - Dt))
    else:
        Dstr = name.split()[1]
        Ev, src = Eof(Dstr)
        d.update(D_str=Dstr, E=Ev, E_src=src, bar_over_E=bar / Ev, T_over_E=abs(d["pred"]) / Ev,
                 need_rel=0.1 * Ev / abs(d["pred"]), gap=float(min(rows[i]["D"] for i in fit) - Dt))
    res.append(d)

# the required precision across D (table of 0.1 E / |T|), at rows with E and at the targets
need = []
for r in rows:
    Ev, _ = Eof(r["D_str"])
    need.append(dict(D_str=r["D_str"], T=float(r["T"] * U), E=Ev, T_over_E=abs(float(r["T"] * U)) / Ev, need_rel=0.1 * Ev / abs(float(r["T"] * U))))

json.dump(dict(scenarios=res, need=need), open(OUT, "w"), indent=1)
loo = [d for d in res if d["kind"] == "loo"]
cell = [d for d in res if d["kind"] == "cell"]
print(f"LOO: {len(loo)} rows; z_u<=1 in {sum(d['z_u'] <= 1 for d in loo)}; m<0.1 in {sum(d['m'] < 0.1 for d in loo)}; max m {max(d['m'] for d in loo):.3g}")
print(f"cells: {len(cell)}; z_u<=1 in {sum(d['z_u'] <= 1 for d in cell)}; m<0.1 in {sum(d['m'] < 0.1 for d in cell)}; max m {max(d['m'] for d in cell):.3g}")
for d in res:
    if d["kind"] == "target":
        print(d["name"], f"pred {d['pred']:+.4e} h {d['h']:.2e} s {d['s']:.2e} F {d['F']:.2f} u {d['u']:.2e} E {d['E']:.2e} u/E {d['bar_over_E']:.3f} |T|/E {d['T_over_E']:.2f} range {d['lo']:.4e}..{d['hi']:.4e}")
