#!/usr/bin/env python3
"""#1203 follow-on: the roots of one D against the predictions written before the run (criteria_followon.md, predict_lambda.txt).

    python3 -I score_D.py D FOLDER [--mutate=shiftroot]

D is 3.3, 3.2, 3.1, 3.075 or 3.0625. FOLDER holds the D's records: step2/root_m96.jsonl and step3/root_m128.jsonl (the verdict rows of
mode_matched_bracket.py root). The predictions are typed from criteria_followon.md (my cubic lam and its band exp(+-3S), S 0.0100,
from predict_lambda.txt at raw 5f9c3b368; t5's #1207 gamma and its spread over fit choices, posted before the runs).
The band is a scale from held-out misses, not an enclosure; a spread over families is a spread over fit choices, not an error bar.
Checks (a finding when one fails, not a failure of the run): S5 the M' 96 root inside the band; S7 |gamma(128) - gamma(96)| below
1e-6; the #1207 gamma within its spread at M' 128. Exit 0 when all hold, 1 otherwise.
--mutate=shiftroot multiplies both lam by 1.05: the band check (and, where there is a #1207 prediction, its check) must fail."""
import json
import math
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = next((a[9:] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
D, FOLDER = float(args[0]), args[1]
S7 = 1e-6
PRED = {                                    # D: (family lam, band, #1207 (gamma, spread) or None, published (gamma, text) or None)
    3.3: (dict(quad=3.5091, cubic=3.5560, power=3.6577, offset=3.4918), (3.4509, 3.6643), (0.280712, 4.0e-5),
          (0.2807136672413638, "Ecker et al. 512 modes")),
    3.2: (dict(quad=3.9136, cubic=4.0061, power=4.1034, offset=3.8760), (3.8877, 4.1281), (0.248606, 2.0e-4),
          (0.2486065502832686, "Ecker et al. 512 modes")),
    3.1: (dict(quad=4.8118, cubic=4.9608, power=4.9948, offset=4.7416), (4.8141, 5.1118), (0.200477, 8.2e-4),
          (0.2005723277066773, "Ecker et al. 512 modes")),
    3.075: (dict(quad=5.2819, cubic=5.4206, power=5.4194, offset=5.2118), (5.2604, 5.5857), None, None),
    # D 3.0625: the three interpolants of criteria_D3.0625.md (predict_interp.py) in place of the four families; A is the centre
    3.0625: ({"A cubic ln-ln": 5.746001, "B quad ln-ln": 5.745007, "C cubic lin-lin": 5.747816}, (5.5762, 5.9210), None, None),
}
fam, BAND, P1207, PUB = PRED[D]
CENT = "cubic" if "cubic" in fam else "A cubic ln-ln"       # the family whose gamma is quoted as 'my cubic'
NAMES = "four families" if len(fam) == 4 else "three interpolants"


def verdict(path):
    return next(r for r in map(json.loads, open(path)) if r.get("kind") == "verdict" and r.get("test") == "bracket_root")


v = {96: verdict(f"{FOLDER}/step2/root_m96.jsonl"), 128: verdict(f"{FOLDER}/step3/root_m128.jsonl")}
if mut == "shiftroot":
    v = {M: dict(r, lam=r["lam"] * 1.05, gamma=r["gamma"] / 1.05) for M, r in v.items()}
bad = []


def check(name, ok, text):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    if not ok:
        bad.append(name)


print(f"D {D}\n| M' | lam | gamma | n sign changes | smallest pivot ratio |\n|---|---|---|---|---|")
for M in (96, 128):
    r = v[M]
    print(f"| {M} | {r['lam']!r} | {r['gamma']!r} | {r['n_signchanges']} | {r['min_pivot_ratio']:.2e} |")
dg = v[128]["gamma"] - v[96]["gamma"]
check("S7: M' change of gamma", abs(dg) <= S7,
      f"gamma(128) - gamma(96) = {dg:+.3e}, lam change {v[128]['lam'] - v[96]['lam']:+.3e} (a resolution change from one method, not a bound; bar {S7:g})")
lam = v[96]["lam"]
check("S5: M' 96 root in the band", BAND[0] <= lam <= BAND[1], f"lam {lam!r}, band {BAND}")
print("\nln(measured lam / predicted lam), M' 96 root; the spread over families is a spread over fit choices, not an error bar")
print("| family | predicted lam | ln miss |\n|---|---|---|")
for f, p in fam.items():
    print(f"| {f} | {p} | {math.log(lam / p):+.4f} |")
lo, hi = min(fam.values()), max(fam.values())
print(f"measured lam {lam:.6f} against the spread of the {NAMES} [{lo}, {hi}]: "
      f"{'inside' if lo <= lam <= hi else 'OUTSIDE (above)' if lam > hi else 'OUTSIDE (below)'}")
for M in (96, 128):
    g = v[M]["gamma"]
    print(f"\ngamma(M' {M}) {g!r}; my {CENT} {1 / fam[CENT]:.6f} (ln miss {math.log(g * fam[CENT]):+.4f})")
    if P1207:
        miss = g - P1207[0]
        text = f"gamma(M' {M}) - #1207 {P1207[0]} = {miss:+.3e}, {abs(miss) / P1207[1]:.2f} of its spread {P1207[1]:g} (a spread over fit choices)"
        if M == 128:
            check("#1207 gamma at M' 128 within its spread", abs(miss) <= P1207[1], text)
        else:
            print("  " + text)
    if PUB:
        print(f"  against {PUB[1]} {PUB[0]}: {g - PUB[0]:+.3e} (a published value, not a check; its source and commit are in ecker/README.md and every D is in grid_gamma.csv; the M' change beside it is {dg:+.3e})")
sys.exit(1 if bad else 0)
