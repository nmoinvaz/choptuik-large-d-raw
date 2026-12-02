"""Exploration: joint least-squares fit y_k/t0(k) = sum_j a_j/k^j + r_k sum_j b_j/k^j, r_k = t_-1(k)/t0(k)."""
import sys
import mpmath as mp
exec(open("explore_yk.py").read().split("for sg in")[0].replace("K = int(sys.argv[1]); mp.mp.dps = int(sys.argv[2])", ""))
K = int(sys.argv[1]); mp.mp.dps = int(sys.argv[2]); J = int(sys.argv[3]); k0 = int(sys.argv[4])
for sg in (1, -1):
    s = 1j * w * sg; a, b = (1 + s) / 2, (2 + s) / 2
    for xs in ("0.5", "0.9"):
        x = mp.mpf(xs); Phi = mp.log(x) - mp.log(1 - x * x) / 2
        tau = {l: Phi - 1j * mp.pi * (l + mp.mpf(1) / 2) for l in (0, -1)}
        Kc = {l: mp.exp(-(2 * l + 1) * 1j * mp.pi * (1 + s)) * mp.power(2, -s - mp.mpf(1) / 2) for l in (0, -1)}
        Q = x ** 2 * mp.power(1 - x * x, -1 - s) / (mp.gamma(a) * mp.gamma(b))
        y = ycoef(x, s, K)
        rows, rhs = [], []
        for k in range(k0, K + 1):
            g = mp.gamma(k + s + mp.mpf(1) / 2)
            t = {l: Kc[l] * Q * g * mp.power(tau[l], -(k + s + mp.mpf(1) / 2)) for l in (0, -1)}
            big = 0 if abs(t[0]) > abs(t[-1]) else -1
            sm = -1 - big
            r = t[sm] / t[big]
            rows.append([mp.mpf(k) ** (-j) for j in range(J + 1)] + [r * mp.mpf(k) ** (-j) for j in range(J + 1)])
            rhs.append(y[k] / t[big])
        A = mp.matrix(rows); B = mp.matrix(rhs)
        AH = A.H
        c = mp.lu_solve(AH * A, AH * B)
        res = max(abs(v) for v in (A * c - B))
        print(f"mu {sg:+d} x {xs} J {J} k {k0}..{K}: dominant a0 {mp.nstr(c[0], 8)}, small b0 {mp.nstr(c[J + 1], 8)}, "
              f"a1 {mp.nstr(c[1], 6)}, b1 {mp.nstr(c[J + 2], 6)}, max resid {mp.nstr(res, 3)}")
