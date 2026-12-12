#!/usr/bin/env python3
"""gamma_block.csv of #1274 from the stored rows of each run (pilot/rii_m128_block and D<D>/rii_block), and each run's
pass line. Run from the folder I1274-mm5/:  python3 desk/make_csv.py"""
import csv
import glob
import json
import os
from decimal import Decimal

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = {}
for ln in open(os.path.join(HERE, "desk", "states.txt")):
    d, path, *note = ln.split(None, 2)
    SRC[d] = path + (" ; " + note[0].strip() if note else "")
DET = Decimal("6.331729147993894")  # determinant root of the pilot state (I1078-win2/root_m128.jsonl)


def rows(path):
    return [json.loads(x) for x in open(path)]


out = []
def order(p):
    d = p.split("/")[0][1:].split("_M")
    return (-float(d[0]), p) if len(d) < 2 else (-float(d[0]), int("".join(c for c in d[1].split("_")[0] if c.isdigit())), p)


for f in ["pilot/rii_m128_block"] + sorted(glob.glob("D*/rii_block"), key=order):
    p = os.path.join(HERE, f)
    if not os.path.exists(p):
        continue
    R = rows(p)
    fac = next(r for r in R if r["kind"] == "factor")
    res = next((r for r in R if r["kind"] == "result"), None)
    steps = [r for r in R if r["kind"] == "step"]
    if res is None:
        print(f"{f}: no result row (run did not finish)")
        continue
    lam = Decimal(res["lam"])
    key = "pilot" if f.startswith("pilot") else f"{res['D']:g}_{res['M']}"
    if f.split("/")[0] in SRC:
        key = f.split("/")[0]
    elif key not in SRC:
        key = f"{res['D']:g}"
    dl = abs(Decimal(repr(steps[-1]["dlam"]))) / lam
    ok = dl <= Decimal("1e-13") and res["residual"] <= 1e-15
    out.append(dict(D=repr(res["D"]), M=res["M"], sigma=res["sigma"], lam=res["lam"], gamma=res["gamma"],
                    steps=res["steps"], factor_s=fac["sec"], resid=f"{res['residual']:.3e}", source=SRC[key]))
    extra = f", lam - 6.331729147993894 = {lam - DET:.3e}" if key == "pilot" else f", lam - sigma = {lam - Decimal(res['sigma']):.4f}"
    cmp_ = next((r for r in R if r["kind"] == "compare"), None)
    newton = f", Newton |F| {' -> '.join(f'{x:.3e}' for x in fac['F_newton'])}" if fac.get("F_newton") else ""
    comp = f", lam(after) - lam(before) {cmp_['dlam']:.3e} (gamma {cmp_['dgamma']:+.3e})" if cmp_ else ""
    print(f"{f}: D {res['D']} M {res['M']} lam {res['lam'][:22]} steps {res['steps']} |dlam|/lam {dl:.2e} "
          f"resid {res['residual']:.3e} factor {fac['sec']} s -> {'PASS' if ok else 'FAIL'} (bar 1e-13), "
          f"{'PASS' if dl <= Decimal('1e-15') and res['residual'] <= 1e-15 else 'FAIL'} (bar 1e-15){extra}{newton}{comp}")
with open(os.path.join(HERE, "gamma_block.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["D", "M", "sigma", "lam", "gamma", "steps", "factor_s", "resid", "source"])
    w.writeheader()
    w.writerows(out)
