"""|F_inf| -+ |G_inf| from lim_symF, lim_symG (DarbouxSigma.lean; D_entire.md 6.2's limits) at w/w_inf = 0.99, 1, 1.01."""
import sys
from mpmath import mp, mpf, mpc
mp.dps = 30
I = mpc(0, 1)
OMI = mpf("3.82213590")                                  # omega_inf, README.md
bad = 0
for s in ("0.99", "1", "1.01"):
    w = OMI * mpf(s)
    F = I * (7 - w**2 - 2 * I * w) / 8
    G = I * (7 - w**2 + 5 * I * w) / 16
    lo, hi = abs(F) - abs(G), abs(F) + abs(G)
    print(f"w/w_inf {s:5}  |F_inf| {mp.nstr(abs(F), 6)}  |G_inf| {mp.nstr(abs(G), 6)}  range {mp.nstr(lo, 4)} to {mp.nstr(hi, 5)}")
    if s == "1":
        meas = [mpf(v) for v in ("1.92", "2.48", "2.56", "2.05", "1.04")]  # D_entire.md 6.2, j = 50..800
        ok = all(lo <= v <= hi for v in meas)
        print("measured j^2|dR_j/K| inside the range:", ok)
        bad += not ok
        if "--mutate=G16" in sys.argv:                  # G's limit over 8: the range must no longer contain them
            G8 = 2 * abs(G)
            ok8 = all(abs(F) - G8 <= v <= abs(F) + G8 for v in meas) and abs(F) - G8 > 0
            print("mutated (G over 8), range", mp.nstr(abs(F) - G8, 4), "to", mp.nstr(abs(F) + G8, 5), "valid:", ok8)
            bad += not ok8
sys.exit(1 if bad else 0)
