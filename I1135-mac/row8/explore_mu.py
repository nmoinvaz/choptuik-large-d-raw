"""Late orders of y = x 2F1 at s = -i omega (mu = -1): two-ratio singulant chi, against Phi -+ i pi/2."""
import mpmath as mp
mp.mp.dps = 120
K = 124
w = 2 * mp.pi / mp.mpf("1.64389375")
for sg in (1, -1):
    s = 1j * w * sg; a, b = (1 + s) / 2, (2 + s) / 2
    e = [[mp.mpf(1)] + [mp.mpf(0)] * K]
    for j in range(1, K + 1):
        prev, q = e[-1], 2 * j - 1
        cur, acc = [], mp.mpf(0)
        for m in range(K + 1):
            acc = prev[m] - q * acc if m else prev[0]
            cur.append(acc)
        e.append(cur)
    T = [mp.mpf(1)]
    for j in range(1, K + 1):
        T.append(T[-1] * (a + j - 1) * (b + j - 1) / j)
    yk = lambda k, x: sum(T[j] * 2 ** j * x ** (2 * j + 1) * e[j][k - j] for j in range(k + 1))
    for xs in ("0.5", "0.9"):
        x = mp.mpf(xs); Phi = mp.log(x) - mp.log(1 - x * x) / 2
        ys = {k: yk(k, x) for k in range(118, 123)}
        k = 120
        r0, r1 = ys[k + 1] / ys[k], ys[k + 2] / ys[k + 1]
        chi = 1 / (r1 - r0)
        print(f"mu {sg:+d} x {xs}: chi(k=120) {mp.nstr(chi, 7)}; Phi - i pi/2 = {mp.nstr(Phi - 0.5j*mp.pi, 7)}, Phi + i pi/2 = {mp.nstr(Phi + 0.5j*mp.pi, 7)}")
