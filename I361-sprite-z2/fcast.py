import sys, json
sys.path.insert(0, "/home/sprite/w361z2/solver/inner_conv")
import numpy as np, nk_pilot as P
from fractions import Fraction
o = json.load(open(sys.argv[1])); r0 = float(Fraction(o["rho"])); w = float(o["omega"])
Jc, Mc = 100, 45
for rho in [float(Fraction(v)) for v in sys.argv[2:]]:
    g = rho / r0; y = np.zeros((Jc + 1, 2 * Mc + 1), complex)
    for j, m, a, b in o["Y"]:
        if j <= Jc and abs(m) <= Mc: y[j, m + Mc] = (a + 1j * b) * g ** j
    s = P.Inner(Jc, Mc, rho, Jc + 40, Mc + 60); f, (c, Wf, Z) = s.F(y, w, True)
    G = P.conv2(c, Z, s.N, s.L); prof = lambda a: np.abs(a).sum(0)
    def sp(parts):
        size = 2 * s.L * 3 + 1; tot = np.zeros(size)
        for x, gg in parts:
            v = np.ones(1)
            for a in gg: v = np.convolve(v, prof(a))
            h = len(v) // 2; v = np.concatenate([v[h:h + 1], v[h + 1:] + v[h - 1::-1]]); tot[:len(v)] += x * v
        return tot[::-1].cumsum()[::-1][1:]
    far = sp([(1 / rho, (c, c)), (0.5, (c, Wf, y)), (rho / 2, (G, y))])
    nc, nY, nW, nG = np.abs(c).sum(), np.abs(y).sum(), np.abs(Wf).sum(), np.abs(G).sum()
    print(f"rho {rho:.5f} |Y| {nY:.2f} |c| {nc:.3f} |cZ| {nG:.1f}  far(s) at s=20,40,60,80,100,120,140:", " ".join(f"{far[k]:.0e}" for k in (20, 40, 60, 80, 100, 120, 140)),
          " high(J=70,100,130):", " ".join(f"{nc*nc/rho/(2*J+3)+rho/2*nY/(J+3)*(nc*nW/rho+nG)/(2*J+5):.2f}" for J in (70, 100, 130)))
