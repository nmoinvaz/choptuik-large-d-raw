#!/usr/bin/env python3
"""beta(D) of the low-D family's centre slope through the sonic closing (#368 step 1; predictions in README.md, written before the run).

    python3 beta_scan.py REPO RAW OUT_DIR [--mutate=shift]

beta = the slope of -ln|F_k| against odd k (solver/lowD_spectrum.py `decay`), F = sqrt(D - 2) dp/dx at x = 0, over three windows:
default (9 .. last harmonic above 1e3 times the noise floor), 21:35 (LOW_D.md's) and 21:63 (common to every state).
--mutate=shift reads the window one octave too high (k 42:126). It did NOT fire: it moves beta by 9e-4 against a window spread of 1.6e-3, because
the spectrum is close to a pure exponential (logs/beta_scan_mutate.log); it is kept as a record, not as the control.
--plant=closing replaces every state's spectrum by a planted e^(-beta_pl k) with beta_pl = 0.057 (D - D*) (a strip that closes at D* = 3.04312),
--plant=flat by beta_pl = 0.034 for every D, with the real states' |F_k| noise floor, through the same fit and line code. The prediction's rule
(strip closes: |D0 - 3.043| <= 0.003 or ratio < 0.15; finite: D0 < 3.035 and ratio in [0.3, 0.8]) must read closing on the first and "ratio above 0.8" on the second.
Writes beta_scan.csv, and prints the table, the line through beta(D) on 3.043..3.10 and the two predicted readings.
"""
import glob
import os
import re
import sys

import numpy as np

repo, raw, out = sys.argv[1:4]
mutate = "shift" if "--mutate=shift" in sys.argv else ""
plant = next((a.split("=")[1] for a in sys.argv if a.startswith("--plant=")), "")
sys.path.insert(0, os.path.join(repo, "solver"))
import lowD_spectrum as S  # noqa: E402

files = glob.glob(os.path.join(repo, "hp/data/lowD_states/*.npz")) + glob.glob(os.path.join(raw, "I945-win2/leg/states/*.npz")) \
    + glob.glob(os.path.join(raw, "I343-win2/states/*.npz"))
sel = {}
for f in sorted(files):
    b = os.path.basename(f)
    if any(t in b for t in ("p1", "ckpt", "fail", "_rn")):
        continue
    m = re.search(r"_D(3\.\d+)_M(\d+)\.npz$", b)
    if m and float(m.group(1)) <= 3.1001 and int(m.group(2)) >= 256:
        sel.setdefault((float(m.group(1)), int(m.group(2))), f)
rows = []
for (Dn, M), f in sorted(sel.items()):
    D, res, Delta, fields, floor = S.dd_fields(f)
    F = np.sqrt(D - 2) * fields[0][1]
    if plant:
        kk = np.arange(len(F))
        bpl = 0.057 * (D - 3.04312) if plant == "closing" else 0.034
        F = np.where(kk % 2 == 1, F[1] * np.exp(-bpl * (kk - 1)) + 1e-28 * F[1], 0.0)
    wins = {"default": (None, None), "21:35": (21, 35), "21:63": (21, 63)}
    if mutate:
        wins = {k: (42, 126) for k in wins}
    b = {k: S.decay(F, floor, *w) for k, w in wins.items()}
    rows.append(dict(D=D, M=M, Delta=Delta, F1=float(F[1]), F3F1=float(F[3] / F[1]), file=os.path.basename(f),
                     **{f"beta_{k}": (v[0] if v[0] is not None else float("nan")) for k, v in b.items()},
                     fit_default=f"{b['default'][1]}..{b['default'][2]}"))
with open(os.path.join(out, "beta_scan.csv" if not (mutate or plant) else f"beta_scan_{mutate or plant}.csv"), "w") as fh:
    fh.write("D,M,Delta,F1,F3_over_F1,beta_default,beta_21_35,beta_21_63,fit_default,file\n")
    for r in rows:
        fh.write(f"{r['D']:.6f},{r['M']},{r['Delta']:.12f},{r['F1']:.6f},{r['F3F1']:.6f},{r['beta_default']:.5f},{r['beta_21:35']:.5f},"
                 f"{r['beta_21:63']:.5f},{r['fit_default']},{r['file']}\n")
print("| D | M | Δ | \\|F1\\| | β default (k range) | β 21:35 | β 21:63 |")
print("|---|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r['D']:.5f} | {r['M']} | {r['Delta']:.9f} | {r['F1']:.3f} | {r['beta_default']:.4f} ({r['fit_default']}) | {r['beta_21:35']:.4f} | {r['beta_21:63']:.4f} |")
# the line through beta(D) on 3.043 .. 3.10: the highest M at each D, window 21:63
best = {}
for r in rows:
    if r["D"] >= 3.0431 and (r["D"] not in best or r["M"] > best[r["D"]]["M"]):
        best[r["D"]] = r
Ds = np.array(sorted(best))
bs = np.array([best[d]["beta_21:63"] for d in Ds])
c = np.polyfit(Ds, bs, 1)
D0 = -c[1] / c[0]
q = np.polyfit(np.log(Ds - 3), np.log(bs), 1)
ratio = best[min(Ds)]["beta_21:63"] / best[max(Ds)]["beta_21:63"]
print(f"line through beta(D), window 21:63, highest M, D {Ds.min():.5f}..{Ds.max():.5f} ({len(Ds)} points): zero at D0 = {D0:.4f}; "
      f"power law in (D - 3): beta ~ (D - 3)^{q[0]:.3f}")
print(f"beta({Ds.min():.5f}) / beta({Ds.max():.5f}) = {ratio:.3f}")
reading = "closing at D*" if (abs(D0 - 3.043) <= 0.003 or ratio < 0.15) else ("finite through D*" if (D0 < 3.035 and 0.3 <= ratio <= 0.8) else "neither rule")
print(f"reading: {reading}")
if not (mutate or plant):
    # the scaling in D - 3: beta / sqrt(D - 3) at each D (highest M, window 21:63; windows 21:35 and default in the spread), and |F1|'s exponent
    print("| D | beta / sqrt(D - 3), 21:63 | 21:35 | default | \\|F1\\| | local q = -dln\\|F1\\|/dln(D - 3) to the next row |")
    print("|---|---|---|---|---|---|")
    ordered = [best[d] for d in sorted(best)]
    for i, r in enumerate(ordered):
        r = r if not isinstance(r, tuple) else r
        D = r["D"]
        qq = ""
        if i + 1 < len(ordered):
            r2 = ordered[i + 1]
            qq = f"{-np.log(r2['F1'] / r['F1']) / np.log((r2['D'] - 3) / (D - 3)):.3f}"
        print(f"| {D:.5f} | {r['beta_21:63'] / np.sqrt(D - 3):.4f} | {r['beta_21:35'] / np.sqrt(D - 3):.4f} | {r['beta_default'] / np.sqrt(D - 3):.4f} | {r['F1']:.3f} | {qq} |")
    rr = [r["beta_21:63"] / np.sqrt(r["D"] - 3) for r in ordered]
    print(f"beta / sqrt(D - 3) over D {min(Ds):.5f}..{max(Ds):.5f}: {min(rr):.4f} .. {max(rr):.4f} (spread {100 * (max(rr) - min(rr)) / np.mean(rr):.1f}% of the mean)")
    for kname in ("beta_21:63", "beta_21:35", "beta_default"):
        bb = np.array([best[d][kname] for d in Ds])
        print(f"exponent of (D - 3) in beta, window {kname[5:]}: {np.polyfit(np.log(Ds - 3), np.log(bb), 1)[0]:.3f}")
    S37 = S.dd_fields(os.path.join(repo, "hp/data/lowD_states/highm15_D3.7000_M256.npz"))
    F37 = np.sqrt(S37[0] - 2) * S37[3][0][1][1]
    F31 = best[3.1]["F1"]
    print(f"|F1| at D 3.7 (M 256) {F37:.4f}; q between 3.7 and 3.1: {-np.log(F31 / F37) / np.log((3.1 - 3) / 0.7):.3f}; "
          f"LOW_D.md 2 has q = 1.09 between 3.7 and 3.046 from Ecker et al.'s |F1| = 437 there, ours at 3.05 is {best[3.05]['F1']:.1f}")
print("prediction (finite through D*): D0 < 3.035 and ratio in [0.3, 0.8];  falsified (strip closes at D*): |D0 - 3.043| <= 0.003 or ratio < 0.15")
