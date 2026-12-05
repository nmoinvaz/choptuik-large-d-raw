#!/usr/bin/env python3
"""#1203 step 2: predictions of gamma and lambda = 1/gamma at the grid D, from laws fitted to stored values, written
before any run of step 3.

    ~/venv-314/bin/python -I predict_lambda.py CODE RAW REV [--mutate=lowfamily | --mutate=shiftdata | --mutate=shiftheld]

CODE is a checkout of the code repo (its hp/data/), RAW a clone of choptuik-large-d-raw (blob-filtered is fine; files are
read with `git cat-file -p REV:path`), REV the raw commit. Exit 0 when every check holds, 1 otherwise.

Fit data (the order's "D 3.044375 and 3.5 to 4"): D 4.0 and 3.7 (uniform M 80, hp/data/lowD_gamma.jsonl), 3.6 (M 96,
lowD_gamma_local_B3.60.jsonl), 3.5 (M 128, lowD_gamma_i628.jsonl), 3.044375 (the matched root, M' 160, gamma_tau_lowD.csv).
Held out (never fitted): D 3.15 (mapped M' 128 L 0.7, raw I1072-dh370/gamma_D3.15.jsonl; D_m and D_out agree there to
5e-14, step 1 row 5) and D 3.1 (Ecker et al.'s 512-mode value 0.200572328, raw I1073-rpi5/report1073.txt line 11, typed
in here). The published two-digit gamma(3.05) = 0.16 is a third, coarser reference (hp/data/published_lowD_limits.json).

Families, y = ln gamma, eps = D - 3, x = ln eps: quad (y quadratic in x), cubic (y cubic in x), power (y linear in x:
gamma = a eps^p), offset (gamma = g0 + b eps^q, a nonlinear least-squares fit from several starts).
The primary law is the family with the smallest largest |ln miss| on the two held-out D; the spread over families is a
spread over fit choices, not an error bar.

Written before the held-out misses were computed: HELD_BAR = 0.03 in ln gamma (the desk's largest leave-out miss of the
quadratic recipe, 0.0251, rounded up). Planted truth: each family's own fit is turned into exact data at the fit D and
the same code must return that family's grid values (1e-9, offset 1e-6); the cross-family table gives the largest ln miss
at the grid D when the truth is one family and another is fitted.
--mutate=lowfamily  fits quad with degree 1 (the planted truth stays quadratic): the planted quad check must fail.
--mutate=shiftdata  raises gamma(3.5) by 5% before fitting: the check against the published 0.16 must fail (the held-out
                    bar need not: the cubic's held-out misses stay below it).
--mutate=shiftheld  raises the stored gamma(3.15) by 10%: the primary law's held-out bar check must fail."""
import csv
import json
import math
import subprocess
import sys

import numpy as np
from scipy.optimize import least_squares

CODE, RAW, REV = sys.argv[1:4]
mut = next((a[9:] for a in sys.argv[4:] if a.startswith("--mutate=")), None)
HELD_BAR = 0.03
GRID = [3.3, 3.2, 3.1, 3.075, 3.05]
bad = []


def rd(path):
    return subprocess.run(["git", "-C", RAW, "cat-file", "-p", f"{REV}:{path}"], check=True, capture_output=True, text=True).stdout


def jl(path, raw=False):
    txt = rd(path) if raw else open(f"{CODE}/hp/data/{path}", encoding="utf-8").read()
    return [json.loads(x) for x in txt.splitlines() if x.strip()]


def pick(path, D, M):
    r = [x for x in jl(path) if abs(x["D"] - D) < 1e-12 and x["M"] == M and x["gamma"] is not None]
    assert len(r) >= 1, (path, D, M)
    return r[0]["gamma"]


def check(name, ok, text):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    if not ok:
        bad.append(name)


csvrows = {int(r["Mp"]): r for r in csv.DictReader(open(f"{CODE}/hp/data/gamma_tau_lowD.csv", encoding="utf-8"))}
D0 = 3.044375
FIT = {4.0: pick("lowD_gamma.jsonl", 4.0, 80), 3.7: pick("lowD_gamma.jsonl", 3.7, 80), 3.6: pick("lowD_gamma_local_B3.60.jsonl", 3.6, 96),
       3.5: pick("lowD_gamma_i628.jsonl", 3.5, 128), D0: float(csvrows[160]["gamma"])}
g315 = [x for x in jl("I1072-dh370/gamma_D3.15.jsonl", raw=True) if x["M"] == 128][0]["gamma"]
HELD = {3.15: g315, 3.1: 0.200572328}
if mut == "shiftdata":
    FIT[3.5] *= 1.05
if mut == "shiftheld":
    HELD[3.15] *= 1.10


def fit_poly(ds, gs, deg):
    x = np.log(np.array(ds) - 3.0)
    c = np.polyfit(x, np.log(gs), deg)
    return lambda D: math.exp(np.polyval(c, math.log(D - 3.0)))


def fit_offset(ds, gs):
    e = np.array(ds) - 3.0
    gs = np.array(gs)
    best = None
    for q0 in (0.15, 0.3, 0.6, 1.0, 1.5):
        for g00 in (0.0, 0.05, 0.1):
            p0 = [g00, (gs[0] - g00) / e[0] ** q0, q0]
            try:
                r = least_squares(lambda p: np.log(np.maximum(p[0] + p[1] * e ** p[2], 1e-300) / gs), p0,
                                  bounds=([-1.0, 1e-9, 0.01], [1.0, 1e3, 4.0]), xtol=1e-15, ftol=1e-15, gtol=1e-15)
            except ValueError:
                continue
            if best is None or r.cost < best.cost:
                best = r
    g0, b, q = best.x
    return lambda D: g0 + b * (D - 3.0) ** q


def fit_all(ds, gs, low=False):
    return {"quad": fit_poly(ds, gs, 1 if low else 2), "cubic": fit_poly(ds, gs, 3), "power": fit_poly(ds, gs, 1),
            "offset": fit_offset(ds, gs)}


FAMS = ["quad", "cubic", "power", "offset"]
ds = sorted(FIT, reverse=True)
laws = fit_all(ds, [FIT[d] for d in ds], low=mut == "lowfamily")

print("fit data (D, gamma): " + ", ".join(f"{d}: {FIT[d]:.10f}" for d in ds))
print("rms ln residual on the fit data: " + ", ".join(
    f"{f} {math.sqrt(sum(math.log(laws[f](d) / FIT[d]) ** 2 for d in ds) / len(ds)):.2e}" for f in FAMS))

print("\nheld-out misses, ln(predicted gamma / stored gamma) (bar %.2f on the primary law)" % HELD_BAR)
print("| family | D 3.15 | D 3.1 | largest |")
print("|---|---|---|---|")
miss = {}
for f in FAMS:
    m = [math.log(laws[f](d) / HELD[d]) for d in (3.15, 3.1)]
    miss[f] = max(abs(v) for v in m)
    print(f"| {f} | {m[0]:+.4f} | {m[1]:+.4f} | {miss[f]:.4f} |")
primary = min(FAMS, key=lambda f: miss[f])
check("primary law passes the held-out bar", miss[primary] <= HELD_BAR, f"primary {primary}, largest held-out miss {miss[primary]:.4f}, bar {HELD_BAR}")

print("\npredictions at the grid, gamma and lambda = 1/gamma")
S = max(miss[primary], 0.01)
print("| D | " + " | ".join(f"{f} lam" for f in FAMS) + f" | primary gamma | primary lam | lam spread over families (min to max) | band exp(+-3S), S {S:.4f} |")
print("|---|" + "---|" * (len(FAMS) + 4))
pred = {}
for D in GRID:
    g = {f: laws[f](D) for f in FAMS}
    lam = {f: 1 / g[f] for f in FAMS}
    pred[D] = (g[primary], 1 / g[primary], min(lam.values()), max(lam.values()))
    print(f"| {D} | " + " | ".join(f"{lam[f]:.4f}" for f in FAMS) + f" | {g[primary]:.6f} | {1 / g[primary]:.4f} | {min(lam.values()):.4f} to {max(lam.values()):.4f} | {math.exp(-3 * S) / g[primary]:.4f} to {math.exp(3 * S) / g[primary]:.4f} |")
print("\nreferences at the grid D with stored values (information): D 3.1 Ecker lam = %.4f, D 3.05 published gamma 0.16 +- 0.005 -> lam %.2f to %.2f" % (
    1 / HELD[3.1], 1 / 0.165, 1 / 0.155))
g305 = pred[3.05][0]
check("primary law at D 3.05 within the published 0.16 +- 0.005", abs(g305 - 0.16) <= 0.005, f"primary gamma {g305:.5f}")

# planted truth: each family's own fit, as exact data at the fit D; the same code must return its own grid values
print("\nplanted truth: truth family (rows) against fitted family (columns), largest |ln miss| over the grid D and the held-out D")
print("| truth \\ fit | " + " | ".join(FAMS) + " |")
print("|---|" + "---|" * len(FAMS))
TARGET = GRID + list(HELD)
for t in FAMS:
    truth = fit_all(ds, [FIT[d] for d in ds])[t]  # the truth is never mutated, the fit under test is
    pl = fit_all(ds, [truth(d) for d in ds], low=mut == "lowfamily")
    row = []
    for f in FAMS:
        row.append(max(abs(math.log(pl[f](d) / truth(d))) for d in TARGET))
    print(f"| {t} | " + " | ".join(f"{v:.2e}" for v in row) + " |")
    tol = 1e-6 if t == "offset" else 1e-9
    check(f"planted {t}: its own family returns its grid values to {tol:g}", row[FAMS.index(t)] <= tol, f"largest ln miss {row[FAMS.index(t)]:.2e}")

if mut is None:
    print("\nthe written criteria use: primary law %s; scale S = %.4f (its largest held-out miss, not below 0.01); a measured lam within exp(3 S)"
          " of the prediction is 'consistent with the law', outside it 'the law fails at this D' (a finding, not a failure of the run)" % (primary, S))
sys.exit(1 if bad else 0)
