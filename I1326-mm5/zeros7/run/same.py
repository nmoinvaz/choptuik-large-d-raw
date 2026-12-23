"""Criterion 3 of REPORT.md: is the M = 7 record the same zero as Z2's M = 3 and M = 5 ones? Argument: the tuned M = 7
record at the zero. --mutate=far and --mutate=index must fail."""
import json, re, sys
from mpmath import mp, matrix, mpf, det, lu_solve
mp.dps = 60
OUT = __file__.rsplit("/run/", 1)[0]
def load(f):
    return json.load(open(f"{OUT}/{f}"))
def p(f):
    return [float(x) for x in load(f)["p_tuned"]]
tuned, = [a for a in sys.argv[1:] if not a.startswith("--")]
m3, m5, m7 = p("s1/loc/at/e1.json"), p("z2grid/loc/e6.json"), p(tuned)
if "--mutate=far" in sys.argv:
    m7[2] += 0.1
F = lambda q, k: complex(q[2 * k], q[2 * k + 1])
d35, d57, r5 = abs(F(m5, 1) - F(m3, 1)), abs(F(m7, 1) - F(m5, 1)), abs(F(m7, 2) - F(m5, 2)) / abs(F(m5, 2))
# dr1/d(A,w) by differences of tuned points (the stored 8x8 Dg has too few digits for its 2x2 reduction)
others = ["z2/m7/w1_r010.json", "z2/m7/loc010/e7.json"]
rho = [re.search(r"rho ([0-9.]+), xi1", open(f"{OUT}/{f[:-5]}.log").readline()).group(1) for f in [tuned] + others]
if len(set(rho)) > 1:                                   # r1 is scaled by the radius, so its differences need one radius
    sys.exit(f"mixed radii {rho}: no index")
pts = []
for f in [tuned] + others:
    d = load(f)
    pts.append((mpf(d["A"]), mpf(d["w"]), mpf(d["r1"][0]), mpf(d["r1"][1])))
D = matrix([[q[0] - pts[0][0], q[1] - pts[0][1]] for q in pts[1:]])
J = matrix([list(lu_solve(D, matrix([q[2 + i] - pts[0][2 + i] for q in pts[1:]]))) for i in (0, 1)])
if "--mutate=index" in sys.argv:
    J[1, 0], J[1, 1] = -J[1, 0], -J[1, 1]
ok = d57 < d35 and r5 < 0.3 and det(J) > 0
print(f"|F3(M7)-F3(M5)| {d57:.4f} < |F3(M5)-F3(M3)| {d35:.4f}; F5 moves {r5:.3f} |F5| from M 5 to 7 (bar 0.3); "
      f"det dr1/d(A,w) {mp.nstr(det(J), 3)} (bar > 0): {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
