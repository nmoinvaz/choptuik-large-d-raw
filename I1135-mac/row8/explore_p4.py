"""Exploration for FORMAL.md row 8 (Proposition 4): closed-form h_l, K, the l = -1 weight, mu < 0, x_+-."""
import sys
import mpmath as mp
mp.mp.dps = 60
w = 2 * mp.pi / mp.mpf("1.64389375")
sys.path.insert(0, "/Users/nathan/Source/choptuik-1135/solver/largeD_prop4")


def setup(s):
    a, b = (1 + s) / 2, (2 + s) / 2
    return a, b


def h_closed(tl, z, s):
    a, b = setup(s)
    return mp.exp((1 + s) * tl - (b - 1) * (mp.log(z) + mp.log(tl)) - a * (mp.log(2 * (1 - z)) + mp.log(-tl)))


def h_numeric(tl, z, s, N=3000):
    """Continue log H along the ray, as euler_late.logH_along, then the limit with (1 - lam)^a."""
    a, b = setup(s)
    def parts(t):
        return [mp.log(t), (2 * b - 1) * t, mp.log(1 - mp.exp(-2 * t)), mp.log(1 - z + z * mp.exp(-2 * t))]
    out = []
    for dl in ("1e-8", "1e-10"):
        lam_end = 1 - mp.mpf(dl)
        lam0 = mp.mpf("1e-6")
        prev = parts(lam0 * tl); acc = list(prev)
        for i in range(1, N + 1):
            lam = lam0 + (lam_end - lam0) * i / N
            cur = parts(lam * tl)
            for j in (0, 2, 3):
                d = mp.im(cur[j] - prev[j]); k = mp.nint(d / (2 * mp.pi))
                acc[j] = acc[j] + (cur[j] - prev[j]) - 2j * mp.pi * k
            acc[1] = cur[1]; prev = cur
        lh = (1 - b) * acc[0] + acc[1] + (b - 1) * acc[2] - a * acc[3]
        out.append(mp.exp(lh + a * mp.log(1 - lam_end)))
    return out[-1]


for sg in (1, -1):
    s = 1j * w * sg
    a, b = setup(s)
    for xs in ("0.5", "0.9", "0.95"):
        x = mp.mpf(xs); z = x * x
        Phi = mp.log(x) - mp.log(1 - z) / 2
        t0, tm = Phi - 1j * mp.pi / 2, Phi + 1j * mp.pi / 2
        h0c, hmc = h_closed(t0, z, s), h_closed(tm, z, s)
        h0n, hmn = h_numeric(t0, z, s), h_numeric(tm, z, s)
        K0 = mp.expj(-mp.pi * (1 + s)) * mp.power(2, -s - 0.5) / (mp.gamma(a) * mp.gamma(b))
        Km = mp.expj(mp.pi * (1 + s)) * mp.power(2, -s - 0.5) / (mp.gamma(a) * mp.gamma(b))
        lhs0 = x * mp.power(2, 1 - b) * h0c * mp.power(t0, s + 0.5) / (mp.gamma(a) * mp.gamma(b))
        lhsm = x * mp.power(2, 1 - b) * hmc * mp.power(tm, s + 0.5) / (mp.gamma(a) * mp.gamma(b))
        Q = x ** 2 * mp.power(1 - z, -1 - s)
        th = mp.arg(tm)
        wt = mp.exp(-2 * mp.im(s) * (mp.pi - th))
        print(f"sign {sg:+d} x {xs}: |h0c/h0n - 1| {mp.nstr(abs(h0c / h0n - 1), 3)}, |hmc/hmn - 1| {mp.nstr(abs(hmc / hmn - 1), 3)}; "
              f"K0 id {mp.nstr(abs(lhs0 / (K0 * Q) - 1), 3)}, Km id {mp.nstr(abs(lhsm / (Km * Q) - 1), 3)}; "
              f"|h_-1/h_0| {mp.nstr(abs(hmc / h0c), 4)} formula {mp.nstr(wt, 4)}")

# x_+- and the late orders at mu = -1
c = mp.sqrt(3) * mp.pi / 2
xm, xp = 1 / mp.sqrt(1 + mp.exp(2 * c)), 1 / mp.sqrt(1 + mp.exp(-2 * c))
print("x_- =", mp.nstr(xm, 8), " x_+ =", mp.nstr(xp, 8), " e^{sqrt3 pi} =", mp.nstr(mp.exp(2 * c), 8))
