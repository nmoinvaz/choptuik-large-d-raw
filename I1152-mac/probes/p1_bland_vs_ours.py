#!/usr/bin/env python3
"""#1152 probe 1: Bland's thesis Table 4.4 against our Delta and gamma, and our Delta(D) series summed down to D 3.02.

    python3 p1_bland_vs_ours.py REPO SERIES_DIR OUT_DIR [--mutate]

REPO is a checkout of choptuik-large-d (hp/data/delta_all.csv, hp/data/lowD_gamma*.jsonl); SERIES_DIR holds the
Delta(D) Taylor series at D0 3.0475 of raw I1067-dh610 (M 512) and I1014-dh170 (M 384p, M 320). Writes
bland_vs_ours.csv and series_3p02.csv into OUT_DIR. Exit 1 if the control fails.

Bland's values are transcribed from the page image of J. B. Bland, PhD thesis, U. Manitoba (2007), MSpace handle
1993/20437, Table 4.4, printed p. 149 (PDF p. 162): "Critical phenomena for 3 < d <= 4".

The series: Delta(D0 + h) = sum_k Delta_k h^k (anm_lowd.py --save_series; Delta_k = delta_hi + delta_lo). Orders 0-8
of M 512 agree with M 384 to 7.4e-4 or better (#1067), so the sum uses k <= 8. The bar is the last term times
r/(1 - r), r the ratio of the last two terms: a geometric-tail estimate, not a bound.
Control: the same sum at D 3.04315 must equal Newton's Delta there (delta_all.csv, M 384) to 1e-9, where the order-8
truncation is about 1e-11. --mutate scales Delta_3 by 1.001 (a change of 3.6e-8 at D 3.04315): the control must fail.
"""
import csv
import glob
import json
import os
import sys

import numpy as np

repo, sdir, out = sys.argv[1:4]
mutate = "--mutate" in sys.argv

BLAND = [  # d, Delta, err, gamma, err  (Table 4.4, p. 149)
    (3.02, 2.083, 0.024, 0.1379, 0.0042), (3.05, 2.526, 0.025, 0.1628, 0.0008), (3.1, 2.783, 0.015, 0.1989, 0.0014),
    (3.2, 3.097, 0.011, 0.2495, 0.0010), (3.3, 3.254, 0.019, 0.2853, 0.0024), (3.4, 3.354, 0.016, 0.3053, 0.0027),
    (3.5, 3.411, 0.017, 0.3235, 0.0018), (3.7, 3.451, 0.013, 0.3476, 0.0015), (3.9, 3.453, 0.014, 0.3672, 0.0023),
    (4.0, 3.445, 0.013, 0.3744, 0.0022)]

delta = {}
for r in csv.DictReader(line for line in open(os.path.join(repo, "hp/data/delta_all.csv")) if not line.startswith("#")):
    delta[round(float(r["D"]), 6)] = (float(r["Delta"]), r["M"], r["err"])
gam = {}
for f in glob.glob(os.path.join(repo, "hp/data/lowD_gamma*.jsonl")):
    for line in open(f):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("gamma") is not None:
            D, M = round(float(r["D"]), 6), int(r["M"])
            if D not in gam or M > gam[D][1]:
                gam[D] = (float(r["gamma"]), M, os.path.basename(f))


def series(name):
    z = np.load(os.path.join(sdir, name), allow_pickle=False)
    c = np.array(z["delta_hi"], dtype=float) + np.array(z["delta_lo"], dtype=float)
    return float(z["D0"]), int(z["M"]), c


def tsum(c, h, kmax):
    terms = [c[k] * h ** k for k in range(kmax + 1)]
    r = abs(terms[-1] / terms[-2])
    return sum(terms), abs(terms[-1]) * r / (1 - r) if r < 1 else float("inf"), terms


D0, M512, c512 = series("series_D3.0475_M512_N12.npz")
_, M384, c384 = series("series_D3.0475_M384p_N12.npz")
_, M320, c320 = series("series_D3.0475_M320_N12.npz")
if mutate:
    c512 = c512.copy()
    c512[3] *= 1.001

ok = True
with open(os.path.join(out, "bland_vs_ours.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["d", "bland_Delta", "bland_Delta_err", "ours_Delta", "ours_M", "ours_source", "dDelta_bland_minus_ours",
                "dDelta_over_err", "bland_gamma", "bland_gamma_err", "ours_gamma", "ours_gamma_M", "dgamma_over_err"])
    for d, Db, eDb, gb, egb in BLAND:
        if round(d, 6) in delta:
            Do, Mo, src = delta[round(d, 6)][0], delta[round(d, 6)][1], "delta_all.csv"
        elif d < 3.0431:
            s, _, _ = tsum(c512, d - D0, 8)
            Do, Mo, src = s, M512, "series D0 3.0475 k<=8 (continuation)"
        else:
            Do, Mo, src = None, "", "none"
        go = gam.get(round(d, 6))
        w.writerow([d, Db, eDb, "" if Do is None else f"{Do:.10f}", Mo, src,
                    "" if Do is None else f"{Db - Do:+.4f}", "" if Do is None else f"{(Db - Do) / eDb:+.2f}",
                    gb, egb, "" if go is None else f"{go[0]:.10f}", "" if go is None else go[1],
                    "" if go is None else f"{(gb - go[0]) / egb:+.2f}"])
        print(f"d {d}: Bland Delta {Db} +- {eDb}, ours {'-' if Do is None else f'{Do:.6f}'} ({src}); "
              f"gamma {gb} +- {egb}, ours {'-' if go is None else f'{go[0]:.6f}'}")

with open(os.path.join(out, "series_3p02.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["series", "M", "D", "h", "kmax", "sum", "tail_est", "last_term", "newton_Delta", "sum_minus_newton"])
    for lab, M, c, kmax in (("M512", M512, c512, 8), ("M512", M512, c512, 7), ("M384p", M384, c384, 7),
                            ("M320", M320, c320, 7)):
        for D in (3.04315, 3.03, 3.025, 3.02):
            s, tail, terms = tsum(c, D - D0, kmax)
            nw = delta.get(round(D, 6), (None,))[0]
            w.writerow([lab, M, D, f"{D - D0:+.5f}", kmax, f"{s:.12f}", f"{tail:.2e}", f"{terms[-1]:.2e}",
                        "" if nw is None else f"{nw:.12f}", "" if nw is None else f"{s - nw:+.2e}"])
            print(f"{lab} k<={kmax} D {D}: sum {s:.10f}, tail est {tail:.1e}"
                  + ("" if nw is None else f", minus Newton {s - nw:+.2e}"))
            if lab == "M512" and kmax == 8 and nw is not None:
                good = abs(s - nw) < 1e-9
                ok &= good
                print(f"control at D {D}: |sum - Newton| = {abs(s - nw):.2e} {'< 1e-9 PASS' if good else '>= 1e-9 FAIL'}")
print("PASS" if ok else "FAIL", "(mutated Delta_3)" if mutate else "")
sys.exit(0 if ok else 1)
