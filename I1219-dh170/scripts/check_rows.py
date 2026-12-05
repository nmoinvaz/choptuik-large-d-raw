#!/usr/bin/env python3
"""#1219 Amendment 1: which evaluation point, D_dec or D_f, do the direct solves at the band's check rows prefer?
    python3 -I check_rows.py BAND.csv DELTA_ALL.csv EVAL_FLOAT.json [--shiftdirect=0]
Per check row found as a direct row of the table (matched by float(D)): s = sqrt(err_d^2 + E^2), q_dec = |Delta_band - Delta_direct| / s,
q_f = |Delta_L(D_f) - Delta_direct| / s, the shift in s. --shiftdirect=N moves the direct value by N s (control).
"""
import csv
import json
import sys

from flint import arb, ctx

ctx.prec = 256
opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
tab = {float(r["D"]): r for r in csv.DictReader(open(pos[1])) if r["kind"] == "direct"}
ev = {r["D_str"]: r for r in json.load(open(pos[2]))["rows"]}
mv = float(opt.get("shiftdirect", 0))
print(f"{'D':>20s} {'err_d':>8s} {'E':>9s} {'shift/s':>9s} {'q_dec':>8s} {'q_f':>8s}  reading")
ok = True
n = nd = 0
for b in csv.DictReader(open(pos[0])):
    if b["use"] != "check":
        continue
    r = tab.get(float(b["D"]))
    if r is None:
        print(f"{b['D']:>20s}   no direct row in the table")
        continue
    E, ed = float(b["E"]), float(r["err"])
    s = (E * E + ed * ed) ** 0.5
    dd = arb(r["Delta"]) + arb(mv * s)
    qd = float(abs(arb(b["Delta"]) - dd) / s)
    qf = float(abs(arb(ev[b["D"]]["Delta"]) - dd) / s)
    sh = float((arb(ev[b["D"]]["Delta"]) - arb(b["Delta"])) / s)
    n += 1
    if abs(sh) > 3:
        nd += 1
        read = "f closer" if qf < qd else "DEC closer"
        ok &= qf < qd
    else:
        read = "shift under 3 s: cannot tell"
    print(f"{b['D']:>20s} {ed:8.1e} {E:9.2e} {sh:+9.3g} {qd:8.3g} {qf:8.3g}  {read}")
print(f"{n} check rows with a direct row, {nd} with |shift| > 3 s; q_f < q_dec on all of those: {ok}")
