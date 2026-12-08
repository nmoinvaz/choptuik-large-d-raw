"""Evaluator of the cut formula at complex D (mpmath), for #1227.

    Delta(D) = sum_k c_k T_k(2 zeta - 1),  zeta = u - sqrt(u - 1) sqrt(u + 1)  (principal roots),
    u = (2 D - 3 - D_s) / (3 - D_s),  D_s = n_s_exact + 2.

Coefficients, n_s_exact and every D are parsed from decimal strings; nothing goes through float.
"""
import json
import os
from decimal import Decimal

import mpmath as mp

DATA = os.path.expanduser("~/w1227/hp/data")


def load(K, path=None):
    return json.load(open(path or os.path.join(DATA, f"formula_cut_refit_ns-18.2_K{K}_allrows.json")))


def cplx(re, im="0"):
    """a complex D from two decimal strings"""
    return mp.mpc(mp.mpf(re), mp.mpf(im))


class Formula:
    """one coefficient file; all arithmetic under the dps given at call"""

    def __init__(self, J):
        self.J = J
        self.K = J["K"]
        self.cs = list(J["c"])
        self.nss = J["n_s_exact"]

    def _setup(self):
        c = [mp.mpf(s) for s in self.cs]
        Ds = mp.mpf(self.nss) + 2
        return c, Ds

    def zeta(self, D, branch="principal"):
        """returns (u, s, zeta); branch: principal | other | halfplane | hp"""
        c, Ds = self._setup()
        u = (2 * D - 3 - Ds) / (3 - Ds)
        s = mp.sqrt(u - 1) * mp.sqrt(u + 1)
        if branch == "principal":
            z = u - s
        elif branch == "other":
            z = u + s
        elif branch == "halfplane":                  # control: the wrong root below the real axis only
            z = u - s if mp.im(D) >= 0 else u + s
        elif branch == "hp":                         # hp/formula_cut.py: the root inside the disc of u -+ sqrt(u^2 - 1)
            r = mp.sqrt(u * u - 1)
            z1, z2 = u - r, u + r
            z = z1 if abs(z1) <= abs(z2) else z2
        else:
            raise ValueError(branch)
        return u, s, z

    def value(self, D, branch="principal"):
        """Clenshaw sum of c_k T_k(x), x = 2 zeta - 1"""
        c, _ = self._setup()
        _, _, z = self.zeta(D, branch)
        x = 2 * z - 1
        b1 = b2 = mp.mpc(0)
        for k in range(len(c) - 1, 0, -1):
            b1, b2 = c[k] + 2 * x * b1 - b2, b1
        return c[0] + x * b1 - b2

    def deriv(self, D, mutate=False):
        """d Delta / d D = sum_k c_k k U_{k-1}(x) * 2 dzeta/dD, dzeta/du = -zeta / s, du/dD = 2 / (3 - D_s)"""
        c, Ds = self._setup()
        u, s, z = self.zeta(D)
        x = 2 * z - 1
        Um, Uc = mp.mpc(0), mp.mpc(1)           # U_{k-2}, U_{k-1} at k = 1: U_{-1} = 0, U_0 = 1
        acc = mp.mpc(0)
        for k in range(1, len(c)):
            acc += c[k] * k * Uc                # T_k' = k U_{k-1}
            Um, Uc = Uc, 2 * x * Uc - Um
        dz_du = -z / s
        du_dD = mp.mpf(1) if mutate else 2 / (3 - Ds)
        return acc * 2 * dz_du * du_dD

    def b_round(self, D):
        """1e-50 sum |c_k| |T_k(x)|: the effect of rounding the stored coefficients to 50 digits, as an upper bound"""
        c, _ = self._setup()
        _, _, z = self.zeta(D)
        x = 2 * z - 1
        t0, t1 = mp.mpc(1), x
        acc = abs(c[0]) + abs(c[1]) * abs(x)
        for k in range(2, len(c)):
            t0, t1 = t1, 2 * x * t1 - t0
            acc += abs(c[k]) * abs(t1)
        return mp.mpf("1e-50") * acc


def series_value(cs, x):
    """Clenshaw for a plain coefficient list (mp numbers) at x"""
    b1 = b2 = mp.mpc(0)
    for k in range(len(cs) - 1, 0, -1):
        b1, b2 = cs[k] + 2 * x * b1 - b2, b1
    return cs[0] + x * b1 - b2


def real_flint(J, Dstr, prec=512):
    """independent real evaluation: python-flint arb, repo's form u - sqrt(u^2 - 1), forward recurrence, D exact from its string"""
    from flint import arb, ctx
    ctx.prec = prec
    ns = arb(J["n_s_exact"])
    D = arb(Dstr)
    u = (2 * (D - 2) - (1 + ns)) / (1 - ns)
    z = u - (u * u - 1).sqrt()
    x = 2 * z - 1
    t0, t1 = arb(1), x
    s = arb(J["c"][0]) + arb(J["c"][1]) * x
    for ck in J["c"][2:]:
        t0, t1 = t1, 2 * x * t1 - t0
        s += arb(ck) * t1
    return s


def scan_ims():
    """pre-registered: Im D = 0, 0.05, ..., 8; extension after no crossing was seen on Re D 20 and 50: x1.05 steps up to 5000"""
    ims = [Decimal(j) * Decimal("0.05") for j in range(161)]
    v = Decimal(8)
    while v < 5000:
        v = (v * Decimal("1.05")).quantize(Decimal("0.001"))
        ims.append(v)
    return ims
