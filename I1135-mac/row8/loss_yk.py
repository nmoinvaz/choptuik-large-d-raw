"""Digits lost to cancellation in y_k = sum_j c_j e_j[k - j]: log10(max_j |term| / |y_k|) at dps 40 (magnitudes only)."""
import mpmath as mp
mp.mp.dps = 40
w = 2 * mp.pi / mp.mpf("1.64389375")
K = 400
for xs in ("0.5", "0.9"):
    x = mp.mpf(xs); s = 1j * w; a, b = (1 + s) / 2, (2 + s) / 2
    e = [mp.mpf(1)] + [mp.mpf(0)] * K
    mx = [mp.mpf(0)] * (K + 1)
    T = mp.mpc(1)
    for j in range(K + 1):
        if j:
            for m in range(1, K + 1):
                e[m] = e[m] - (2 * j - 1) * e[m - 1]
            T = T * (a + j - 1) * (b + j - 1) / j
        c = abs(T * 2 ** j * x ** (2 * j + 1))
        for m in range(K - j + 1):
            mx[j + m] = max(mx[j + m], c * abs(e[m]))
    Phi = mp.log(x) - mp.log(1 - x * x) / 2
    t0 = Phi - 1j * mp.pi / 2
    for k in (100, 200, 300, 400):
        yk = abs(mp.gamma(k + s + 0.5) * mp.power(t0, -(k + s + 0.5)))  # |y_k| up to a k-independent factor
        print(f"x {xs} k {k}: log10 max term {mp.nstr(mp.log10(mx[k]), 5)}, log10 |Gamma/tau^k| {mp.nstr(mp.log10(yk), 5)}")
