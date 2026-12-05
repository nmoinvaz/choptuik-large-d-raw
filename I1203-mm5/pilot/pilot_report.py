#!/usr/bin/env python3
"""#1203 pilot at D 3.05: the roots against the predictions written before the run (criteria.md, predict_lambda.txt).

    python3 -I pilot_report.py CSV [--mutate=shiftroot]

CSV is the code repo's hp/data/gamma_tau_lowD.csv. Reads the pilot's own records (step2/root_m96.jsonl, step3/root_m128.jsonl).
The predictions are typed from predict_lambda.txt (raw I1203-mm5, 5f9c3b368), row D 3.05; the band is its exp(+-3S), S = 0.0100.
Exit 0 when the M' 96 root lies in the band and the M' change of gamma is below S7's 1e-6, 1 otherwise (a finding, not a failure of the run).
--mutate=shiftroot multiplies both lam by 1.05: the band check must fail."""
import csv
import json
import math
import sys

CSV = sys.argv[1]
mut = next((a[9:] for a in sys.argv[2:] if a.startswith("--mutate=")), None)
PRED = {"quad": 6.0684, "cubic": 6.1183, "power": 6.0798, "offset": 6.0399}   # predict_lambda.txt, D 3.05 row
BAND = (5.9375, 6.3046)
S7 = 1e-6
PUB = (0.16, 0.005)                                                           # hp/data/published_lowD_limits.json, two digits


def verdict(path):
    return next(r for r in map(json.loads, open(path)) if r.get("kind") == "verdict" and r.get("test") == "bracket_root")


v = {96: verdict("step2/root_m96.jsonl"), 128: verdict("step3/root_m128.jsonl")}
if mut == "shiftroot":
    v = {M: dict(r, lam=r["lam"] * 1.05, gamma=r["gamma"] / 1.05) for M, r in v.items()}
bad = []


def check(name, ok, text):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    if not ok:
        bad.append(name)


print("| M' | lam | gamma | n sign changes | smallest pivot ratio |\n|---|---|---|---|---|")
for M in (96, 128):
    r = v[M]
    print(f"| {M} | {r['lam']!r} | {r['gamma']!r} | {r['n_signchanges']} | {r['min_pivot_ratio']:.2e} |")
dg = v[128]["gamma"] - v[96]["gamma"]
check("S7: M' change of gamma", abs(dg) <= S7, f"gamma(128) - gamma(96) = {dg:+.3e}, lam change {v[128]['lam'] - v[96]['lam']:+.3e} (a resolution change from one method, not a bound; bar {S7:g})")
lam = v[96]["lam"]
check("S5: M' 96 root in the band", BAND[0] <= lam <= BAND[1], f"lam {lam!r}, band {BAND}")
print("\nln(measured lam / predicted lam), M' 96 root; the spread over families is a spread over fit choices, not an error bar")
print("| family | predicted lam | ln miss | in the band (cubic's) |\n|---|---|---|---|")
for f, p in PRED.items():
    print(f"| {f} | {p} | {math.log(lam / p):+.4f} | {'yes' if BAND[0] <= lam <= BAND[1] else 'NO'} |")
lo, hi = min(PRED.values()), max(PRED.values())
print(f"measured lam {lam:.6f} against the spread of the four families [{lo}, {hi}]: {'inside' if lo <= lam <= hi else 'OUTSIDE (above)' if lam > hi else 'OUTSIDE (below)'}")
g = v[128]["gamma"]
print(f"\ngamma(3.05) M' 128 {g!r}; cubic predicted {1 / PRED['cubic']:.6f} (ln {math.log(g * PRED['cubic']):+.4f}); published {PUB[0]} +- {PUB[1]}: "
      f"{abs(g - PUB[0]) / PUB[1]:.2f} half-units {'inside' if abs(g - PUB[0]) <= PUB[1] else 'OUTSIDE'}")
rows = {int(r["Mp"]): r for r in csv.DictReader(open(CSV, encoding="utf-8"))}
g0 = 1 / float(rows[128]["lam"])
p = math.log(g / g0) / math.log(0.05 / 0.044375)
print(f"local exponent d ln gamma / d ln(D-3) between D 3.044375 (M' 128, CSV, gamma {g0:.9f}) and D 3.05 (M' 128): {p:.4f}; "
      f"gamma(3.05)/gamma(3.044375) = {g / g0:.6f}")
sys.exit(1 if bad else 0)
