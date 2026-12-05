#!/usr/bin/env python3
"""#1203: score predictions written before a pivot_where run against its JSON.

    python3 -I pivot_predict.py PIVOT_WHERE.json [--P=N] [--pmin=shared|own] [--pmax_out=shared|own]
                                [--pmax_m=shared|own] [--own_min_out=LO:HI] [--own_ratio_out=LO:HI]

Each flag is one prediction; a prediction that the JSON does not meet prints FAIL and the exit code is 1. P is the first
column in which the two matrices differ; pmin and pmax_out/pmax_m say whether the smallest pivot (of both matrices) and the
largest pivot of D_out / D_m sit in the shared columns (k < P) or in the matrix's own columns (k >= P). own_min_out and
own_ratio_out are closed intervals for D_out's smallest pivot over its own columns and for that over the largest.
Controls: a wrong value on a real JSON must FAIL (--P=2496 at D 3.2, --pmax_out=shared at D 3.2)."""
import json
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
d = json.load(open(args[0]))
P = d["P"]
bad = 0


def where(k):
    return "shared" if k < P else "own"


def check(name, ok, detail):
    global bad
    print(("ok   " if ok else "FAIL ") + f"{name}: {detail}")
    bad += not ok


if "P" in opt:
    check("P", d["P"] == int(opt["P"]), f"predicted {opt['P']}, found {d['P']}")
if "pmin" in opt:
    ks = (d["out"]["kmin"], d["mat"]["kmin"])
    check("pmin", all(where(k) == opt["pmin"] for k in ks), f"predicted {opt['pmin']}; D_out k {ks[0]}, D_m k {ks[1]}, P {P}")
if "pmax_out" in opt:
    k = d["out"]["kmax"]
    check("pmax_out", where(k) == opt["pmax_out"], f"predicted {opt['pmax_out']}; D_out largest at k {k}, P {P}")
if "pmax_m" in opt:
    k = d["mat"]["kmax"]
    check("pmax_m", where(k) == opt["pmax_m"], f"predicted {opt['pmax_m']}; D_m largest at k {k}, P {P}")
own = d["out"]["own"]
if "own_min_out" in opt:
    lo, hi = map(float, opt["own_min_out"].split(":"))
    check("own_min_out", lo <= own["min"] <= hi, f"predicted [{lo}, {hi}], found {own['min']:.4g} (k {own['argmin']})")
if "own_ratio_out" in opt:
    lo, hi = map(float, opt["own_ratio_out"].split(":"))
    r = own["min"] / own["max"]
    check("own_ratio_out", lo <= r <= hi, f"predicted [{lo:g}, {hi:g}], found {r:.4g}")
print(f"pivot_predict: {'FAIL' if bad else 'PASS'}")
sys.exit(1 if bad else 0)
