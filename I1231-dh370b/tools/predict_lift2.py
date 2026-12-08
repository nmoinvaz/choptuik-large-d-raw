#!/usr/bin/env python3
"""#1231 lift2: the predictions written before the launch. Estimators, not bounds: err after = err now x a ratio of successive
changes |D(M) - D(M below)| taken from the same D and from neighbouring D.
    predict_lift2.py ROWS.csv RAW_DIR [--mutate]
--mutate parses the hi parts as decimal strings (not the doubles they print): the control against the table's change column must fail.
ROWS.csv: hp/data/delta_dd_lowD.csv of mm5's wip/i1231-lift-rows (53d2414b7), copied to inputs/. RAW_DIR: a raw checkout holding
I1231-dh370/out (the M 384 timings)."""
import csv, json, sys
from fractions import Fraction as Fr

MUT = "--mutate" in sys.argv
num = (lambda x: Fr(x)) if MUT else (lambda x: Fr(float(x)))  # noqa: E731
rows = {}
for r in csv.DictReader(open(sys.argv[1])):
    if r["status"] == "clean" or r["status"].startswith("provisional"):
        rows[(r["D"], int(r["M"]))] = r
val = lambda D, M: num(rows[(D, M)]["Delta_hi"]) + num(rows[(D, M)]["Delta_lo"])  # noqa: E731
chg = lambda D, a, b: abs(val(D, b) - val(D, a))  # noqa: E731


def ratio(D, a, b, c):
    """change(b -> c) / change(a -> b)"""
    return chg(D, b, c) / chg(D, a, b)


# control: the change computed here against the table's own change_from_lower_M, for every row the ratios use
bad = 0
for D, a, b in [("3.06875", 256, 320), ("3.06875", 320, 384), ("3.0475", 320, 384), ("3.0475", 384, 512), ("3.05", 320, 384),
                ("3.05", 384, 512), ("3.11875", 256, 320), ("3.1", 256, 320), ("3.1", 320, 384), ("3.1125", 256, 320),
                ("3.1125", 320, 384), ("3.125", 256, 320), ("3.125", 320, 384)]:
    t = rows[(D, b)]["change_from_lower_M"]
    if t:
        rel = abs(float(chg(D, a, b)) - abs(float(t))) / abs(float(t))
        bad += rel > 1e-6
        print(f"control D {D} {a}->{b}: {float(chg(D, a, b)):.4e} against the table's {abs(float(t)):.4e}, relative difference {rel:.1e}")
print("control", "FAILED" if bad else "ok", f"({bad} rows differ by more than 1e-6)")
if bad:
    sys.exit(1)
print("D 3.06875, M 384 -> 512 (err now = change 320 -> 384):")
e = chg("3.06875", 320, 384)
own = ratio("3.06875", 256, 320, 384)
print(f"  err now {float(e):.4e}; own ratio change(320->384)/change(256->320) = {float(own):.4e} (1/{float(1/own):.0f}) -> {float(e*own):.2e}")
for D in ("3.0475", "3.05"):
    r = ratio(D, 320, 384, 512)
    print(f"  D {D}: change(384->512)/change(320->384) = {float(r):.4e} (1/{float(1/r):.0f}) -> {float(e*r):.2e}")
print("D 3.11875, M 320 -> 384 (err now = change 256 -> 320):")
e = chg("3.11875", 256, 320)
print(f"  err now {float(e):.4e}")
for D in ("3.1", "3.1125", "3.125"):
    r = ratio(D, 256, 320, 384)
    print(f"  D {D}: change(320->384)/change(256->320) = {float(r):.4e} (1/{float(1/r):.0f}) -> {float(e*r):.2e}")
print("dh370 M 384 lifts, seconds (points file: pass 1, pass 2; wall of the record less the passes = plan + one Newton step):")
for D in ("3.1", "3.075"):
    pts = [json.loads(l) for l in open(f"{sys.argv[2]}/I1231-dh370/out/lift_D{D}_points.jsonl") if l.strip()]
    rec = [json.loads(l) for l in open(f"{sys.argv[2]}/I1231-dh370/out/lift_D{D}.jsonl") if l.strip()]
    p = [x["seconds"] for x in pts if x["M"] == 384 and x.get("converged")]
    r = [x for x in rec if x["M"] == 384][0]
    print(f"  D {D}: passes {p}, sum {sum(p):.0f}; wall {r['wall']:.0f}; overhead {r['wall']-sum(p):.0f}; Newton step {r['s_newton_step']}")
