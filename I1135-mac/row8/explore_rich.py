"""Exploration: Richardson of y_k/(two-term prediction) - 1 in 1/k over a wide range of k."""
import sys
import mpmath as mp
exec(open("explore_yk.py").read().split("for sg in")[0].replace("K = int(sys.argv[1]); mp.mp.dps = int(sys.argv[2])", ""))
K = int(sys.argv[1]); mp.mp.dps = int(sys.argv[2]); J = int(sys.argv[3])
for sg in (1,):
    s = 1j * w * sg; a, b = (1 + s) / 2, (2 + s) / 2
    for xs in ("0.5", "0.9"):
        x = mp.mpf(xs); Phi = mp.log(x) - mp.log(1 - x * x) / 2
        tau = {l: Phi - 1j * mp.pi * (l + mp.mpf(1) / 2) for l in (0, -1)}
        Kc = {l: mp.exp(-(2 * l + 1) * 1j * mp.pi * (1 + s)) * mp.power(2, -s - mp.mpf(1) / 2) for l in (0, -1)}
        Q = x ** 2 * mp.power(1 - x * x, -1 - s) / (mp.gamma(a) * mp.gamma(b))
        y = ycoef(x, s, K)
        for terms in ((0,), (0, -1)):
            ks = [int(K / 4 + (K - K / 4) * i / J) for i in range(J + 1)]
            d = []
            for k in ks:
                g = mp.gamma(k + s + mp.mpf(1) / 2)
                d.append(y[k] / sum(Kc[l] * Q * g * mp.power(tau[l], -(k + s + mp.mpf(1) / 2)) for l in terms) - 1)
            M = mp.matrix([[mp.mpf(k) ** (-j) for j in range(J + 1)] for k in ks])
            c = mp.lu_solve(M, mp.matrix(d))
            print(f"x {xs} terms {terms} ks {ks[0]}..{ks[-1]} J {J}: c0 {mp.nstr(c[0], 4)}  c1 {mp.nstr(c[1], 6)}")
