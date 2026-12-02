"""Exploration: exact y_k of y = x 2F1(a, b; (1 + 1/eps)/2; x^2) against the one- and two-term predictions."""
import sys
import mpmath as mp
K = int(sys.argv[1]); mp.mp.dps = int(sys.argv[2])
w = 2 * mp.pi / mp.mpf("1.64389375")


def ycoef(x, s, K):
    a, b = (1 + s) / 2, (2 + s) / 2
    # 1/(kappa)_j = (2 eps)^j prod_{i<j} 1/(1 + (2i+1) eps); e[m] its eps^m coefficients, updated in place
    e = [mp.mpf(1)] + [mp.mpf(0)] * K
    y = [mp.mpc(0)] * (K + 1)
    T = mp.mpc(1)
    for j in range(0, K + 1):
        if j:
            q = 2 * j - 1
            for m in range(1, K + 1):
                e[m] = e[m] - q * e[m - 1]
            T = T * (a + j - 1) * (b + j - 1) / j
        c = T * 2 ** j * x ** (2 * j + 1)
        for m in range(0, K - j + 1):
            y[j + m] += c * e[m]
    return y


for sg in (1, -1):
    s = 1j * w * sg; a, b = (1 + s) / 2, (2 + s) / 2
    for xs in ("0.5", "0.9"):
        x = mp.mpf(xs); Phi = mp.log(x) - mp.log(1 - x * x) / 2
        tau = {l: Phi - 1j * mp.pi * (l + mp.mpf(1) / 2) for l in (0, -1)}
        Kc = {l: mp.exp(-(2 * l + 1) * 1j * mp.pi * (1 + s)) * mp.power(2, -s - mp.mpf(1) / 2) for l in (0, -1)}
        Q = x ** 2 * mp.power(1 - x * x, -1 - s) / (mp.gamma(a) * mp.gamma(b))
        y = ycoef(x, s, K)
        for k in (K // 4, K // 2, K):
            g = mp.gamma(k + s + mp.mpf(1) / 2)
            t = {l: Kc[l] * Q * g * mp.power(tau[l], -(k + s + mp.mpf(1) / 2)) for l in (0, -1)}
            r1, r2 = y[k] / t[0] - 1, y[k] / (t[0] + t[-1]) - 1
            print(f"mu {sg:+d} x {xs} k {k}: one-term {mp.nstr(r1, 4)}  two-term {mp.nstr(r2, 4)}  k*|two| {mp.nstr(k*abs(r2), 4)}")
