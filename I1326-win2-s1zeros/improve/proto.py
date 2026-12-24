import sys, json, time
sys.path.insert(0, r"D:/choptuik-s1zeros/solver/independent_second_zero")
import mpmath as mp
import planted, arc_family, lapl
mp.mp.dps = 50

kf = planted.load_fit()
arc = arc_family.ArcBase()
for w in ["1.10", "1.15", "1.19", "1.23"]:
    za, zp, a, b = planted._params(mp.mpf(w), kf)
    p = arc.params(w)
    print(w, "kummer za", mp.nstr(za, 6), "zp", mp.nstr(zp, 6), "a", mp.nstr(a, 4), "b", mp.nstr(b, 4))
    print(w, "arc    za", mp.nstr(p["za"], 6), "zp", mp.nstr(p["zp"], 6), "kap", mp.nstr(p["kap"], 4), "al", mp.nstr(p["al"], 4), "be", mp.nstr(p["be"], 4))

# Natural zeros near 19 of both fitted families
fam_k = planted.Family("1.095")
fam_k.da = mp.mpc(0)


def cheb_moments(c, za, zp):
    m, h = (za + zp) / 2, (zp - za) / 2
    P0 = [mp.mpc(1)]
    P1 = [-m / h, 1 / h]
    M = [c[0], mp.fsum(P1[i] * c[i] for i in range(2))]
    for k in range(2, len(c)):
        P = [mp.mpc(0)] * (k + 1)
        for i, v in enumerate(P1):
            P[i] += 2 * (-m / h) * v
            P[i + 1] += 2 * v / h
        for i, v in enumerate(P0):
            P[i] -= v
        P0, P1 = P1, P
        M.append(mp.fsum(P[i] * c[i] for i in range(k + 1)))
    return M, m, h


def Sseg(x, M, m, h, K, deriv=True):
    hx = h * x
    I = [mp.besseli(k, hx) for k in range(K + 2)]
    s = I[0] * M[0] + 2 * mp.fsum(I[k] * M[k] for k in range(1, K + 1))
    ds = I[1] * M[0] + 2 * mp.fsum((I[k - 1] + I[k + 1]) / 2 * M[k] for k in range(1, K + 1))
    e = mp.exp(m * x)
    return e * s, e * (m * s + h * ds)


def zero_seg(M, m, h, K, x0, maxit=40):
    x = mp.mpc(x0)
    for it in range(maxit):
        s, ds = Sseg(x, M, m, h, K)
        dx = s / ds
        x -= dx
        if abs(dx) < mp.mpf("1e-20") * abs(x):
            return x
    return None


if __name__ != "__main__":
    raise_ = None
which = sys.argv[1] if __name__ == "__main__" else None
for w in (["1.19"] if which else []):
    if which == "kummer":
        sig = fam_k.sigma(mp.mpf(w), 26)
        t0 = time.time()
        x = fam_k.x1(mp.mpf(w), mp.mpc(19, 0))
        p = planted._params(mp.mpf(w), kf)
        za, zp = p[0], p[1]
    else:
        sig = arc.sigma(mp.mpf(w), 26)
        x = arc.x1(mp.mpf(w), mp.mpc(19, 0))
        pp = arc.params(w)
        za, zp = pp["za"], pp["zp"]
    print(which, "true zero", mp.nstr(x, 15), "za", mp.nstr(za, 6), "zp", mp.nstr(zp, 6))
    c = lapl.laplace_coeffs(sig)
    zds = lapl.domb_sykes(c[:23], 20)[0]
    print("domb-sykes zeta(23)", mp.nstr(zds, 8))
    for dz_a, dz_p in [(0, 0), (0.05, 0), (0, 0.02), (-0.1, 0.05), (0.2j, 0)]:
        t0 = time.time()
        M, m, h = cheb_moments(c, za + dz_a, zp + dz_p)
        print(" endpoints off by", dz_a, dz_p, "|M_k| k=10,16,22,26:", [mp.nstr(abs(M[k]), 3) for k in (0, 10, 16, 22, 26)])
        for K in (16, 19, 22, 26):
            r = zero_seg(M, m, h, K, x)
            print("   K", K, "zero err", mp.nstr(r - x, 4) if r is not None else None, f"[{time.time() - t0:.1f}s]", flush=True)
