#!/usr/bin/env python3
"""#1177 B4: held_control.fold_fit's planted test at D* 259.9033 on the pilot grid, then the fits on the five sv_kf3 rows.

    python3 b4_foldfit.py HPDIR rows.csv      (rows.csv: D, gain, sigma3, sigma4 at kfreeze 3)

Planted, as held_control.py planted but on this grid: gain = (D* - D)^-1/2 (1 + 0.05 (D - 263)) at the grid's D below D*;
D* 259.9033 must come back within 1e-3, D* moved to 260.1 must move the fit by the planted 0.1967 within 5%, and with
the exponent -1/4 (control) the fit must miss by more than 1e-3. Real: gain^-2, sigma3^2 and sigma4^2 on all five D;
B4 fails when a D* lies within 0.01 of 259.9033 and passes when every D* is more than 0.2 from it.
"""
import csv, sys
sys.path.insert(0, sys.argv[1] + "/i1087")
from held_control import fold_fit

GRID = [250.0, 255.05502977642467, 258.06797467813294, 259.89943950473935, 263.0]
W = 259.9033
SM = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
ok = True
ref = None
for Ds, e, want in ((W, -0.5, True), (260.1, -0.5, True), (W, -0.25, False)):
    pts = [D for D in GRID if D < Ds - 1e-4]
    y = [((Ds - D) ** e * (1 + SM * (D - 263))) ** -2 for D in pts]
    Dst, c, r = fold_fit(pts, y)
    if Ds == 260.1:
        hit = abs((Dst - ref) - (260.1 - W)) <= 0.05 * (260.1 - W)
        what = f"moved {Dst - ref:.4f} of the planted {260.1 - W:.4f}"
    else:
        hit = abs(Dst - Ds) <= 1e-3
        what = f"{abs(Dst - Ds):.1e} from D*"
        if e == -0.5:
            ref = Dst
    good = hit == want
    ok &= good
    print(f"planted D* {Ds}, exponent {e}, on {len(pts)} D: fit D* {Dst:.5f} ({what}): {'as required' if good else 'WRONG'}")
print(f"planted: {'PASS' if ok else 'FAIL'}")
rows = list(csv.DictReader(open(sys.argv[2])))
Ds = [float(r["D"]) for r in rows]
verdict = ok
for key, f in (("gain^-2", lambda r: float(r["gain"]) ** -2), ("sigma3^2", lambda r: float(r["sigma3"]) ** 2),
               ("sigma4^2", lambda r: float(r["sigma4"]) ** 2)):
    Dst, c, rmax = fold_fit(Ds, [f(r) for r in rows])
    d = abs(Dst - W)
    v = "BAD" if d <= 0.01 else ("OK" if d > 0.2 else "WATCH")
    verdict &= v == "OK"
    print(f"{key}: D* {Dst:.4f}, slope {c:.3e}, largest relative residual {rmax:.2e}, |D* - 259.9033| {d:.3g}: {v}")
print(f"B4: {'PASS' if verdict else 'not passed'}")
sys.exit(0 if verdict else 1)
