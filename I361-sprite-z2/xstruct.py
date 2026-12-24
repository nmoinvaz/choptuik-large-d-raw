import sys, json
sys.path.insert(0, "/home/sprite/w361z2/solver/inner_conv")
import numpy as np, nk_pilot as P
from fractions import Fraction
o = json.load(open(sys.argv[1])); J, M = int(sys.argv[2]), int(sys.argv[3]); rf = float(Fraction(sys.argv[4]))
Mc = 45; g = rf / float(Fraction(o["rho"])); w = float(o["omega"])
y = np.zeros((J + 1, 2 * M + 1), complex)
for j, m, a, b in o["Y"]:
    if j <= J and abs(m) <= M: y[j, m + M] = (a + 1j * b) * g ** j
s = P.Inner(J, M, rf, J + 40, M + 60)
f, fl = s.F(y, w); n = (J + 1) * (M + 1)
Jm = np.zeros((n + 1, n + 1), complex); Jm[:n, :n] = np.eye(n) - s.K(y, w, fl, J, M, J, M); Jm[:n, n] = P.block(s.dw(w, fl, J, M), M)
mo = np.arange(-M, M + 1); mo = mo[mo % 2 == 1]; k0 = [int(np.nonzero(mo == v)[0][0]) for v in (-1, 1)]; Jm[n, k0] = 1
sv = np.linalg.svd(Jm, compute_uv=False); print("smallest sv", sv[-6:], "largest", sv[:2])
X = np.linalg.inv(Jm); col = np.abs(X).sum(0)
print("col max", col.max(), "at", np.argmax(col), "n", n)
c2 = col[:n].reshape(J + 1, -1)
print("col by j (max over mu):", np.array2string(c2.max(1)[::5], precision=1))
print("col by |mu| (max over j):", np.array2string(c2.max(0), precision=1))
print("omega col", col[n], " row-sum of omega row", np.abs(X[n]).sum())
u, s_, vt = np.linalg.svd(Jm); v = vt[-1].conj(); print("null vector: omega part", abs(v[n]), " largest", np.sort(abs(v))[-5:])
