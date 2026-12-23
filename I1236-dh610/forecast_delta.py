"""Forecast of Delta(D + i eta) at M 96 from the real-axis M 96 rows of hp/data/delta_dd_lowD.csv (status clean).
Delta(D+i eta) = Delta - eta^2 Delta''/2 + i (eta Delta' - eta^3 Delta'''/6), derivatives of the least-squares polynomial
in x = D - D0 through the rows within +-w of D0, degrees 5..9 (solver/proof/la.polyfit, double-double). The ± is the
spread over the degrees (a fit-choice spread, not an enclosure); the first dropped term is listed beside it."""
import csv, sys, math
import numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/solver/proof")
import la
D0, eta, w = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
M = int(sys.argv[4]) if len(sys.argv) > 4 else 96
rows = [(float(r["D"]), float(r["Delta_hi"]) + float(r["Delta_lo"])) for r in csv.DictReader(open("/home/nathan/Source/choptuik-1236/hp/data/delta_dd_lowD.csv"))
        if int(r["M"]) == M and r["status"] == "clean" and abs(float(r["D"]) - D0) <= w + 1e-12]
rows.sort()
x = np.array([r[0] - D0 for r in rows]); y = np.array([r[1] for r in rows])
print(f"{len(rows)} rows, D {rows[0][0]}..{rows[-1][0]}, M {M}")
out = []
for deg in range(4, min(10, len(rows) - 1)):
    c = la.polyfit(x, y, deg)[::-1]
    d = [c[k] * math.factorial(k) for k in range(deg + 1)] + [0.0] * 6
    res = np.abs(np.polyval(c[::-1], x) - y).max()
    re = d[0] - eta**2 * d[2] / 2 + eta**4 * d[4] / 24
    im = eta * d[1] - eta**3 * d[3] / 6 + eta**5 * d[5] / 120
    re3 = d[0] - eta**2 * d[2] / 2
    im3 = eta * d[1] - eta**3 * d[3] / 6
    out.append((deg, d[0], d[1], d[2], d[3], d[4], re3, im3, re, im, res))
    print(f"deg {deg}: Delta {d[0]:.12f} D' {d[1]:.9f} D'' {d[2]:.7f} D''' {d[3]:.5f} D'''' {d[4]:.3f} | formula (to eta^3) Re {re3:.10f} Im {im3:.10f} | to eta^5 Re {re:.10f} Im {im:.10f} | max resid {res:.1e}")
o = np.array(out)
last = o[-3:]
print("spread over the last three degrees: Delta %.1e D' %.1e D'' %.1e D''' %.1e | Re(formula) %.1e Im(formula) %.1e | Re(full poly) %.1e Im(full) %.1e" % tuple(np.ptp(last[:, k]) for k in (1, 2, 3, 4, 6, 7, 8, 9)))
print("first dropped term: eta^4 D''''/24 = %.2e, eta^5 D^(5)/120 term shown by Im full - Im formula = %.2e" % (eta**4 * last[-1, 5] / 24, last[-1, 9] - last[-1, 7]))
