"""Krawczyk slopes from a C^1 log's derivative radii alone: Y from the stored midpoints at the end, |Y| rad(J') X' / X' for the X' of a chart."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-sa-i360/solver/proof/capd_flow"))
import box_test as T, flow_io as F
S = F.S
log, tag, box2, chart = sys.argv[1:5]
ch = F.load(chart); M = ch["M"]; X = np.array([float(F.Fraction(v)) for v in ch["X"]]); m = M + 1
jac = F.read_log(log)[1][tag]
def J(get):
    out = []
    for nu in range(1, M + 1, 2):
        a, b = nu + M, M - nu
        out += [(get(a), get(b)), (get(a + 1), get(b + 1))]
    return out
mid, rad = np.zeros((m, m)), np.zeros((m, m))
for k in range(m):
    for i, (p, q) in enumerate(J(lambda c: jac[c, k])):
        s = -1 if i % 2 == 0 else 1
        mid[i, k] = float(S.mid(p)) + s * float(S.mid(q)); rad[i, k] = float(S.rad(p)) + float(S.rad(q))
import mpmath as mp
mp.mp.dps = 60
Y = mp.matrix(mid.tolist()) ** -1
Y = np.array([[float(Y[i, j]) for j in range(m)] for i in range(m)])
if tag in ("arc8", "end"):
    _, _, V = T.stored_end(box2)
    D = np.array([[float(v) for v in col] for col in [[S.mid(x) for x in c] for c in V]])
print("column maxima of D: mid", ["%.1e" % max(abs(float(S.mid(jac[i, k]))) for i in range(6 * M + 9)) for k in range(m)])
print("column maxima of D: rad", ["%.1e" % max(float(S.rad(jac[i, k])) for i in range(6 * M + 9)) for k in range(m)])
print("slopes", ["%.2e" % v for v in (np.abs(Y) @ rad @ X) / X])
