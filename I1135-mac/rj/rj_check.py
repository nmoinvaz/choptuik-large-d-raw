"""#1135, r_j: an mpmath transcription of DSS/Route3Interior.lean's `rint` against route3_cancel.py's model.

(1) Identity. route3_cancel.py's remainder DR_j/K_nu - sum_lam C_lam(j) rho^lam_j (its order-3 recursion `order3`,
    the de-mixing and psi terms of `dr_builder`, and `tail`'s C_lam) equals `rint` at nu = 3, 4, 5, each perturbation
    mu = nu - 2, nu, nu + 2 alone, at the physical w and at w = 0.3 w_phys.
(2) Bound. |rint| <= CrTot(n_tau, 2, w, t1, t2, t3, 1/j) nu P |p| / j^2 (`rint_le`) with P = max_{l <= j+1} |rho^mu_l|,
    the smallest P its hypothesis allows, at j from max(2 nu, 10) to 60.

Shared with the Lean: nothing executed; the definitions of `rint` (lab, amp, deg, X, lapG, bI, trip, cj) and of CrTot,
PA, PB, PC, invk are transcribed by hand from DSS/Route3Interior.lean, DSS/Route3Tail.lean and DSS/DarbouxSigmaB.lean.
Shared with route3_cancel.py: the inputs (labels +1, -1 with d0 = -i, +i and one perturbation of label mu with amplitude p)
and the Pochhammer form of T^lam_l. Its recursion, de-mixing, psi term and tail() are not used by the rint side.

    python3 rj_check.py                   exit 0 iff (1) and (2) pass
    python3 rj_check.py --mutate=i2       rint's interior sums from i = 2: (1) must fail (exit 1)
    python3 rj_check.py --mutate=far      rint without the far end's middle (0 < l < j): (1) must fail
    python3 rj_check.py --mutate=P1       P = 1 for mu = nu + 2 (B2(i)'s weight where B2(ii)'s is needed): (2) must fail
    python3 rj_check.py --mutate=j3       the bound with 1/j^3 in place of 1/j^2: (2) must fail
    python3 rj_check.py --mutate=nu       the bound with nu/3 in place of nu: not a control, (2) passes (worst 0.213):
                                          the bound has a factor 14 to spare at nu <= 8 (worst ratio 0.071)

Run with the repository venv from lean/scratch1135/rj/ (it imports solver/proof/route3_cancel.py).
"""
import os
import sys
from functools import lru_cache

import mpmath as mp

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "solver", "proof"))
sys.argv = [sys.argv[0]]                                  # route3_cancel reads --mutate from argv at import
import route3_cancel as rc                                # noqa: E402
import sympy as sp                                        # noqa: E402
from flint import acb, arb, ctx                           # noqa: E402

mp.mp.dps = 60
I = mp.mpc(0, 1)
WPHYS = 2 * mp.pi / mp.mpf("1.64389375")


# ---------------------------------------------------------------- the Lean definitions
@lru_cache(maxsize=None)
def T(w, lam, l):
    if l == 0:
        return mp.mpc(1)
    al, be, m = (1 + I * lam * w) / 2, (2 + I * lam * w) / 2, l - 1
    return T(w, lam, m) * (m + al) * (m + be) / (m + 1)


def t(w, l):
    return abs(T(w, 1, l))


def lab(mu):
    return [mp.mpf(1), mp.mpf(-1), mp.mpf(mu)]


def amp(p):
    return [-I, I, p]


DEG = [0, 0, 1]


def X(w, mu, p, i, l):
    return amp(p)[i] * T(w, lab(mu)[i], l)


def lapG(u, v, m):
    return mp.fsum(u(l) * v(m - 1 - l) for l in range(m)) / (8 * m)


def bI(c, w, lr, u, v, z, j):
    lo = 2 if MUT == "i2" else 3
    s1 = mp.fsum(lapG(u, v, i) * ((2 * (j - i) + 1 + lr * w * I) * z(j - i)) for i in range(lo, j + 1))
    s2 = mp.fsum(lapG(u, v, i) * z(j + 1 - i) for i in range(lo, j + 1))
    s3 = 0 if MUT == "far" else mp.fsum(u(l) * v(j - l) for l in range(1, j)) / (8 * (j + 1)) * z(0)
    return c * s1 + s2 + s3


def trip(nu, mu):
    L = lab(mu)
    return [(a, b, c) for a in range(3) for b in range(3) for c in range(3)
            if L[a] + L[b] + L[c] == nu and DEG[a] + DEG[b] + DEG[c] == 1]


def cj(w, nu, j):
    return (2 * j + 2 + nu * w * I) / (4 * (j + 1))


def rint(w, nu, mu, p, j):
    s = mp.fsum(bI(cj(w, nu, j), w, lab(mu)[c], lambda l, a=a: X(w, mu, p, a, l), lambda l, b=b: X(w, mu, p, b, l),
                   lambda l, c=c: X(w, mu, p, c, l), j) for a, b, c in trip(nu, mu))
    return -s / T(w, nu, j + 1)


def invk(x, k):
    pr = mp.mpf(1)
    for q in range(k + 1):
        pr *= 1 - (q - mp.mpf(1) / 2) * x
    return 1 / pr


def CrTot(ntr, kap, om, t1, t2, t3, x):
    g = (2 + t1) / 8
    c = (2 + 2 * x + om / kap) / (4 * (1 + x))
    LWx = (1 / kap + 2 * x) * om
    A = (g / 3 * t2 * (2 - 5 * x + LWx) * invk(x, 3) + g / 4 * t3 * (2 + LWx) * (1 - 6 * x) * invk(x, 4)
         + g * t2 * (5 * x + LWx) * x / (1 - 2 * x) * invk(x, 3) + g * t1 * (3 * x + LWx) / (1 - x) * invk(x, 2))
    B = g / 3 * t2 * invk(x, 2) + g / 4 * t3 * (1 - 5 * x) * invk(x, 3) + g * t2 * x / (1 - x) * invk(x, 2) + g * t1 * invk(x, 1)
    Fe = (2 * t1 * invk(x, 1) + (1 - 3 * x) * t2 * invk(x, 2)) / (8 * (1 + x))
    A5 = g * invk(x, 1) * (x / 3 + 5 * x * om / 3)
    return ntr * (x / 3 * (c * A + B + Fe) + c * A5)


# ---------------------------------------------------------------- route3_cancel's remainder
def model_resid(NU, sh, p, wf, js):
    """DR_j/K - sum C rho at the given j, for the one perturbation of label NU + sh with amplitude p; the other two
    perturbation labels enter with amplitude 0, as in numeric()"""
    ctx.prec = 256
    wv = acb(arb(str(wf)) * 2 * arb.pi() / arb("1.64389375"))
    Iv = acb(0, 1)
    eps = acb(10) ** -40
    pa = acb(arb(mp.nstr(p.real, 50)), arb(mp.nstr(p.imag, 50)))
    labels = [(1, -Iv, 0), (-1, Iv, 0)] + [(NU + k, eps * pa if k == sh else acb(0), 1) for k in (-2, 0, 2)]
    DR0, Tt, TN = rc.dr_builder(labels, NU, max(js) + 2, wv, 1, "")
    psym = sp.nsimplify(str(mp.nstr(p.real, 30))) + sp.I * sp.nsimplify(str(mp.nstr(p.imag, 30)))
    fam = rc.tail([(1, -sp.I, 0), (-1, sp.I, 0)] + [(NU + k, psym if k == sh else sp.Integer(0), 1)
                                                for k in (-2, 0, 2)], sp.Integer(NU), 1, mutate="")
    wmp = mp.mpf(wv.real.str(70, radius=False))
    fn = {lam: sp.lambdify((rc.j, rc.w), C_, "mpmath") for lam, C_ in fam.items()}
    out = {}
    for jv in js:
        v = DR0(jv) / eps
        vm = mp.mpc(mp.mpf(v.real.str(70, radius=False)), mp.mpf(v.imag.str(70, radius=False)))
        for lam, f in fn.items():
            rho = Tt[int(lam)][jv] / TN[jv]
            rm = mp.mpc(mp.mpf(rho.real.str(70, radius=False)), mp.mpf(rho.imag.str(70, radius=False)))
            vm -= f(mp.mpf(jv), wmp) * rm
        out[jv] = vm
    return out, wmp


def main():
    amps = {-2: mp.mpc(1), 0: mp.mpc("0.7", "0.3"), 2: mp.mpc("-0.4", "1.1")}
    js = [10, 11, 17, 25, 40]
    worst_id = mp.mpf(0)
    print("(1) identity: max over j in %s of |resid - rint| / |rint|" % js)
    for NU in (3, 4, 5):
        for sh in (-2, 0, 2):
            for wf in ("1.0", "0.3"):
                res, w = model_resid(NU, sh, amps[sh], wf, js)
                d = max(abs(res[jv] - rint(w, NU, NU + sh, amps[sh], jv)) / abs(rint(w, NU, NU + sh, amps[sh], jv))
                        for jv in js)
                worst_id = max(worst_id, d)
                print("  nu %d  mu %+d  wf %s  %s" % (NU, NU + sh, wf, mp.nstr(d, 3)))
    ok1 = worst_id < mp.mpf(10) ** -30
    print("(1) worst %s  (pass: < 1e-30)  %s" % (mp.nstr(worst_id, 3), "PASS" if ok1 else "FAIL"))

    print("(2) bound: max over j of |rint| j^2 / (CrTot nu P |p|)")
    worst_b = mp.mpf(0)
    for NU in (3, 4, 5, 8):
        for sh in (-2, 0, 2):
            for w in (WPHYS, mp.mpf("0.3") * WPHYS):
                p = amps[sh]
                ntr = len(trip(NU, NU + sh))
                rmax = mp.mpf(0)
                for jv in range(max(2 * NU, 10), 61, 5):
                    P = max(abs(T(w, NU + sh, l) / T(w, NU, l)) for l in range(jv + 2))
                    if MUT == "P1" and sh == 2:
                        P = mp.mpf(1)
                    fac = mp.mpf(NU) / 3 if MUT == "nu" else NU
                    x = mp.mpf(1) / jv
                    jp = 3 if MUT == "j3" else 2
                    bound = CrTot(ntr, 2, w, t(w, 1), t(w, 2), t(w, 3), x) * fac * P * abs(p) / jv ** jp
                    rmax = max(rmax, abs(rint(w, NU, NU + sh, p, jv)) / bound)
                worst_b = max(worst_b, rmax)
                print("  nu %d  mu %+d  w %s  ntr %d  %s" % (NU, NU + sh, mp.nstr(w, 5), ntr, mp.nstr(rmax, 4)))
    ok2 = worst_b <= 1
    print("(2) worst %s  (pass: <= 1)  %s" % (mp.nstr(worst_b, 4), "PASS" if ok2 else "FAIL"))
    print("mutation: %s" % (MUT or "none"))
    return 0 if ok1 and ok2 else 1


if __name__ == "__main__":
    sys.exit(main())
