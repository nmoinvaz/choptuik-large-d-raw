"""prototype: conformal two-slit map + Pade in u, S(x) by a contour integral in u"""
import sys
import time

sys.path.insert(0, r"D:/choptuik-s1zeros/solver/independent_second_zero")
import mpmath as mp

import lapl
import third_zero as tz


class Map:
    """t = phi(u) = A u (1-u/e1)^-beta (1-u/e2)^(beta-2): unit disk onto the plane minus the radial slits from t1, t2"""

    def __init__(self, t1, t2):
        beta = mp.fmod((mp.arg(t1) - mp.arg(t2)) / mp.pi + 4, 2)
        self.beta = beta

        def tips(d):
            e1, e2 = mp.expj(d), mp.expj(-d)
            g = mp.asin((1 - beta) * mp.sin(d))
            c1, c2 = mp.expj(mp.pi - g), mp.expj(g)

            def phi0(u):
                return u * (1 - u / e1) ** (-beta) * (1 - u / e2) ** (beta - 2)
            return phi0(c1), phi0(c2), e1, e2

        def f(d):
            p1, p2, _, _ = tips(d)
            return mp.log(abs(p1) / abs(p2)) - mp.log(abs(t1) / abs(t2))
        d = mp.findroot(f, (mp.mpf("0.05"), mp.pi - mp.mpf("0.05")), solver="anderson", tol=mp.mpf("1e-30"), maxsteps=200)
        p1, p2, e1, e2 = tips(d)
        self.d, self.e1, self.e2 = d, e1, e2
        self.A = abs(t1) / abs(p1) * mp.expj(mp.arg(t1) - mp.arg(p1))
        self.check = abs(self.A * p2 - t2) / abs(t2)

    def series(self, n):
        """phi(u)/u up to u^(n-1)"""
        a, b = -self.beta, self.beta - 2
        s1 = [mp.binomial(a, k) * (-1 / self.e1) ** k for k in range(n)]
        s2 = [mp.binomial(b, k) * (-1 / self.e2) ** k for k in range(n)]
        return [self.A * mp.fsum(s1[j] * s2[k - j] for j in range(k + 1)) for k in range(n)]

    def phi(self, u):
        return self.A * u * (1 - u / self.e1) ** (-self.beta) * (1 - u / self.e2) ** (self.beta - 2)

    def dlog(self, u):
        """u phi'/phi"""
        return 1 + self.beta * u / (self.e1 - u) + (2 - self.beta) * u / (self.e2 - u)


def compose(c, mapping):
    """b_k of F(phi(u)) = sum c_n phi(u)^n, k < len(c)"""
    K = len(c)
    ph = mapping.series(K)             # phi/u
    b = [mp.mpc(0)] * K
    pw = [mp.mpc(1)] + [mp.mpc(0)] * (K - 1)   # (phi/u)^n
    for n in range(K):
        for k in range(K - n):
            b[n + k] += c[n] * pw[k]
        new = [mp.mpc(0)] * (K - n - 1) if K - n - 1 > 0 else []
        for i in range(len(new)):
            new[i] = mp.fsum(pw[j] * ph[i - j] for j in range(i + 1))
        pw = new
    return b


class Contour:
    def __init__(self, mapping, r=mp.mpf("0.8"), N=400):
        self.u = [r * mp.expj(2 * mp.pi * (j + mp.mpf("0.5")) / N) for j in range(N)]
        self.z = [1 / mapping.phi(u) for u in self.u]
        self.w = [mapping.dlog(u) / N for u in self.u]

    def zero(self, G, x0, tol=mp.mpf("1e-20"), maxit=40):
        gw = [g * w for g, w in zip(G, self.w)]
        x = mp.mpc(x0)
        for it in range(maxit):
            s = ds = mp.mpc(0)
            for gv, z in zip(gw, self.z):
                t = gv * mp.exp(x * z)
                s += t
                ds += t * z
            dx = s / ds
            x -= dx
            if abs(dx) < tol * abs(x):
                return x
        return None


def pade_u(b, L, M):
    p, q = mp.pade(b[:L + M + 1], L, M)
    return p, q


def estimate_conf(sigstrs, za, zp, stretch=(1.0, 1.0), Ms=range(6, 12), x0=19, verbose=False, R=mp.mpf("0.95")):
    mp.mp.dps = 60
    c = lapl.laplace_coeffs(tz.as_mpc(sigstrs))
    mapping = Map(1 / (zp * stretch[1]), 1 / (za * stretch[0]))
    ct = Contour(mapping)
    b = compose(c, mapping)
    n = len(c)
    out = []
    for M in Ms:
        L = n - 1 - M
        if L < 4:
            continue
        p, q = pade_u(b, L, M)
        roots = mp.polyroots(q[::-1], maxsteps=200, extraprec=200) if M else []
        bad = [abs(r) for r in roots if abs(r) < R]
        G = [mp.polyval(p[::-1], u) / mp.polyval(q[::-1], u) for u in ct.u]
        x = ct.zero(G, x0)
        out.append((L, M, x, min([abs(r) for r in roots], default=mp.inf)))
    return mapping, b, out


if __name__ == "__main__":
    import planted
    family = sys.argv[1]
    ncoef = int(sys.argv[2])
    fam = tz.Planted(family, 1.187)
    mp.mp.dps = 50
    for w in ["1.19"]:
        truth = fam.x1(w)
        sig = tz.to_str(planted.noisy(fam.sigma(w, ncoef), 99, 1e-12))
        mp.mp.dps = 60
        c = lapl.laplace_coeffs(tz.as_mpc(sig))
        zds = lapl.domb_sykes(c, len(c) - 3)[0]
        if family == "arc":
            p = fam.base.params(mp.mpf(w) - fam.shift)
            za, zp = p["za"], p["zp"]
        else:
            import planted as pl
            za, zp, _, _ = pl._params(mp.mpf(w) - fam.shift, fam.base.fit)
        print(family, "truth", mp.nstr(truth, 12), "za", mp.nstr(za, 5), "zp", mp.nstr(zp, 5), "DS", mp.nstr(zds, 5))
        for zp_use, zname in [(zds, "DS"), (zp, "exact")]:
            for za_use in [za, mp.mpf("0.75")]:
                for st in [(1.0, 1.0), (0.9, 1.1)]:
                    t0 = time.time()
                    mapping, b, out = estimate_conf(sig, za_use, zp_use, st, x0=truth)
                    print(f" zp {zname}, za {mp.nstr(za_use, 4)}, stretch {st}: beta {mp.nstr(mapping.beta, 4)}, "
                          f"check {mp.nstr(mapping.check, 2)}, |b_k| {mp.nstr(abs(b[0]), 2)} {mp.nstr(abs(b[10]), 2)} "
                          f"{mp.nstr(abs(b[-1]), 2)} [{time.time() - t0:.0f}s]")
                    for L, M, x, rmin in out:
                        print(f"    [{L}/{M}] err {mp.nstr(x - truth, 3) if x is not None else None}  min pole |u| "
                              f"{mp.nstr(rmin, 3)}", flush=True)
