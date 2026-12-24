"""m64_at_7.py [--mutate]: the M 64 walk's Delta interpolated to D 7.00390625 (degree 4 in D - 7 through the nine rows D 6.875 .. 7.125 of
start_errors.tsv, fit by solver/proof/la.polyfit), against the M 96 form S value of formA_D7.0039. Two degrees (4, 5) give the fit's own spread.
--mutate adds 1e-4 to one row (the interpolation must move by about that much and the printed difference rises)."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326d/solver/proof"))
import numpy as np, la
rows = {}
for l in open(os.path.expanduser("~/Source/out-1326d/start_errors.tsv")):
    f = l.split("\t")
    if len(f) > 6 and f[0].replace(".", "").isdigit() and f[6][:2].replace(".", "").isdigit() and float(f[0]) >= 6.875 and float(f[0]) <= 7.125 and "FAILED" not in f[6]:
        rows[float(f[0])] = float(f[6])
if "--mutate" in sys.argv: rows[7.03125] += 1e-4
D = np.array(sorted(rows)); Y = np.array([rows[d] for d in D]); x = 0.00390625
print("rows", len(D), D)
v = [np.polyval(la.polyfit(D - 7, Y, k), x) for k in (4, 5)]
print("M 64 at D 7.00390625: deg 4 %.12f deg 5 %.12f" % tuple(v))
print("M 96 form S (formA_D7.0039, it 1) 4.194033452891230; M 64 - M 96 = %+.2e (deg 5) , deg 4 %+.2e" % (v[1] - 4.194033452891230, v[0] - 4.194033452891230))
