#!/usr/bin/env python3
"""#1206: the cut formula's fits A7 (main's allrows JSONs) and A8 (a8/) at K 48 and 56 against #1220's loop of full solves, D 74-215
(loop/summary_1220.tsv: D, Delta, err_sum, grade). For each D: direct - K48, r = (direct - K48)/(K56 - K48) and |direct - K48| / err_sum.
    score_loop.py MAIN_CHECKOUT [--csv OUT]"""
import csv
import json
import os
import sys

from mpmath import chebyt, mp, mpf, sqrt

mp.dps = 60
MAIN = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))


def load(p):
    j = json.load(open(p))
    return [mpf(v) for v in j["c"]], mpf(j["n_s_exact"])


def f(fit, Ds):
    c, ns = fit
    u = (2 * (mpf(Ds) - 2) - (1 + ns)) / (1 - ns)
    z = u - sqrt(u * u - 1)
    return sum(ck * chebyt(k, 2 * z - 1) for k, ck in enumerate(c))


fits = {"A7": {K: load(os.path.join(MAIN, "hp", "data", f"formula_cut_refit_ns-18.2_K{K}_allrows.json")) for K in (48, 56)},
        "A8": {K: load(os.path.join(HERE, "..", "a8", f"formula_cut_refit_ns-18.2_K{K}_a8.json")) for K in (48, 56)}}
rows = []
for line in open(os.path.join(HERE, "..", "loop", "summary_1220.tsv")):
    p = line.rstrip("\n").split("\t")
    if len(p) < 4 or not p[1][:1].isdigit():
        continue
    v, e = p[1].split()
    rows.append((p[0], mpf(v), float(e), p[3].replace("FAIL ", "").strip()))
out = []
for Ds, v, e, grade in rows:
    rec = {"D": Ds, "Delta": mp.nstr(v, 40), "err_sum": e, "grade": grade}
    for name, F in fits.items():
        a, b = f(F[48], Ds), f(F[56], Ds)
        rec[f"{name}_miss"] = float(v - a)
        rec[f"{name}_spread"] = float(b - a)
        rec[f"{name}_r"] = float((v - a) / (b - a))
        rec[f"{name}_miss_over_err"] = float(abs(v - a) / e)
    out.append(rec)
arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None  # noqa: E731
if arg("--csv"):
    with open(arg("--csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
print(f"{len(out)} solves, D {out[0]['D']} to {out[-1]['D']}; rule |r| <= 3 (r = (direct - K48)/(K56 - K48))")
print("| D range | n | A7 max abs miss | A7 abs r > 3 | A8 max abs miss | A8 abs r > 3 | A8 median abs r |")
print("|---|---|---|---|---|---|---|")
import statistics  # noqa: E402
for lo, hi in ((74, 90), (90, 110), (110, 130), (130, 160), (160, 190), (190, 216)):
    s = [r for r in out if lo <= float(r["D"]) < hi]
    if not s:
        continue
    print(f"| {lo}-{hi} | {len(s)} | {max(abs(r['A7_miss']) for r in s):.2e} | {sum(abs(r['A7_r']) > 3 for r in s)} | "
          f"{max(abs(r['A8_miss']) for r in s):.2e} | {sum(abs(r['A8_r']) > 3 for r in s)} | {statistics.median(abs(r['A8_r']) for r in s):.2f} |")
for Ds in ("78.0", "92.0", "120.0"):
    r = next((x for x in out if x["D"] == Ds), None)
    if r:
        print(f"D {Ds}: A8 r {r['A8_r']:+.2f}, miss {r['A8_miss']:+.3e}; A7 r {r['A7_r']:+.2f}, miss {r['A7_miss']:+.3e}; err_sum {r['err_sum']:.1e}")
print(f"largest A8 miss / err_sum: {max(r['A8_miss_over_err'] for r in out):.3g}; smallest: {min(r['A8_miss_over_err'] for r in out):.3g}")
