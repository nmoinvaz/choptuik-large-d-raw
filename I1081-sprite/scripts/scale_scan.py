#!/usr/bin/env python3
"""Scale of the quantity c1check compares, as a function of h (#1081 item 2). Reads a C^1 ray (ray.json) and recomputes the
double-precision points of c1check (lemma6b1_cover_M.c1_values, unchanged), then tabulates for every row j, with
V = the stored derivative columns over X (mid of lo.var_box()), c = the centre set (lo.c + Q q, no columns):

  r_c     radius of the centre set (largest real/imag radius over the nd components)
  eta_c   |y_dp(x^) - mid(c)|, sup over components of the real and imag parts: the double-precision path's error at the
          centre against the validated centre value (h-independent; r_c is an enclosure, this is a measured error)
  |V|min  min_i of sup_k |mid V[k,i]|: the size of the derivative columns, so h*|V|min is the first-order displacement
  dev/h   min over the 2(M+1) moved points of sup_k |y_dp(x^ +- h e_i)_k - mid(c)_k| / h  (what the mutation must exceed)
  rel     max over i of | sup|y_dp(x^ +- h e_i) - y_dp(x^)| / (h sup|V_i|) - 1 |, the departure from the first-order law
          (the C^1 remainder, of relative size h |d2y|/|dy|, plus eta/(h |V_i|))
  exC0    excess of the centre point over the centre set (the double-precision error that r_c does not absorb; h-independent)
  exN     min over the moved points of the excess over the centre set (the quantity of `--mutate=nov`, before the inflation)
  exF     max over all points of the excess over the full set (the quantity of the unmutated check, before the inflation)
  R_full  radius of the full set

usage: scale_scan.py NAME X H RUNSDIR    (NAME for the printout; X the comma-separated centre as in --x; H as in --h)
Writes nothing: output on stdout. Not rigorous: the points are double precision, as in c1check.
"""
import json
import os
import sys

NEW = os.path.expanduser("~/w1081/solver/proof")
sys.path.insert(0, NEW)
os.chdir(NEW)
import lemma6b1_cover_M as L  # noqa: E402
from flint import arb_mat, acb, arb  # noqa: E402

name, xs, hs, rd = sys.argv[1:5]
L.FPM.ZEROS[3] = xs.split(",")
L.RUNSDIR = rd
M = 3
h = float(hs)
rows = (1, 6, 9, 11)
pts, vals = L.c1_values(M, hs, rows)
with open(os.path.join(rd, "ray.json")) as fh:
    ray = json.load(fh)
nd = L.UM.SysUM(M).nd
design = L.design(M)


def sup(zs):
    return max(max(abs(float(z.real)), abs(float(z.imag))) for z in zs)


def rad(Xb):
    return max(max(float(z.real.rad()), float(z.imag.rad())) for z in Xb)


def mids(Xb):
    return [complex(float(z.real.mid()), float(z.imag.mid())) for z in Xb]


out = {"name": name, "h": hs, "tol": L.c1_tol(hs), "rows": {}}
print(f"## {name}: h = {hs}, c1_tol(h) = {L.c1_tol(hs):.1e}")
print(f"{'row':>3} {'|u|':>7} {'r_c':>9} {'eta_c':>9} {'|V|min':>9} {'dev/h min':>9} {'rel':>9} {'exC0':>9} {'exN min':>9} {'exF max':>9} {'R_full':>9}")
for j in rows:
    lo = L.lohner_restore(M, ray["sets"][str(j)])
    n = lo.s.n
    Qq = lo.Q * arb_mat([[x] for x in lo.q])
    Xc = [lo.c[i] + acb(Qq[i, 0], Qq[n + i, 0]) for i in range(nd)]
    Xf = lo.box()[:nd]
    V = lo.var_box()
    mc = mids(Xc)
    y0 = vals["centre"][j]
    eta = max(max(abs(y0[k].real - mc[k].real), abs(y0[k].imag - mc[k].imag)) for k in range(nd))
    Vmid = [[complex(float(V[k, i].real.mid()), float(V[k, i].imag.mid())) for k in range(nd)] for i in range(M + 1)]
    Vsup = [max(max(abs(z.real), abs(z.imag)) for z in col) for col in Vmid]
    exC0 = L.c1_excess(Xc, y0)
    devmin, rel = float("inf"), 0.0
    exN, exF = float("inf"), 0.0
    for pname, _ in pts:
        y = vals[pname][j]
        exF = max(exF, L.c1_excess(Xf, y))
        if pname == "centre":
            continue
        exN = min(exN, L.c1_excess(Xc, y))
        i = int(pname[1])
        dev = max(max(abs(y[k].real - mc[k].real), abs(y[k].imag - mc[k].imag)) for k in range(nd))
        devmin = min(devmin, dev / h)
        dd = max(max(abs(y[k].real - y0[k].real), abs(y[k].imag - y0[k].imag)) for k in range(nd))
        rel = max(rel, abs(dd / (h * (1 - 1e-6) * Vsup[i]) - 1))
    rec = {"rho": design[j]["rho"], "r_c": rad(Xc), "eta_c": eta, "Vmin": min(Vsup), "dev_over_h_min": devmin, "rel": rel, "exC0": exC0,
           "exN_min": exN, "exF_max": exF, "R_full": rad(Xf)}
    out["rows"][str(j)] = rec
    print(f"{j:>3} {design[j]['rho']:>7} {rec['r_c']:9.2e} {eta:9.2e} {min(Vsup):9.2e} {devmin:9.2e} {rel:9.2e} {exC0:9.2e} {exN:9.2e} {exF:9.2e} {rec['R_full']:9.2e}")
out["exN_min_over_rows"] = min(r["exN_min"] for r in out["rows"].values())
out["exN_over_h"] = out["exN_min_over_rows"] / h
out["exC0_max_over_rows"] = max(r["exC0"] for r in out["rows"].values())
out["exF_max_over_rows"] = max(r["exF_max"] for r in out["rows"].values())
print(f"min exN {out['exN_min_over_rows']:.2e} = {out['exN_over_h']:.3f} h; max exF {out['exF_max_over_rows']:.1e}; tol {out['tol']:.1e}; "
      f"nov fires iff exN > tol: {out['exN_min_over_rows'] > out['tol']}")
print("JSON " + json.dumps(out))
