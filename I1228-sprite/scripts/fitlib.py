"""#1228: the A7 cut-formula fit as normal equations that take rows added and removed by rank-1 updates (rules E0, C2-C4 in REPORT.md).

Rows, basis and System are hp/formula_cut_refit.py's (main, HP_DIR), loaded as Amendment 7's final_a7.py loads them: every row in, H_d by the registered list.
N and g are formed once from the 1285 A7 rows; `Base.solve(add, sub)` adds the rows `add` and removes `sub` ((T, sigma, y) with T the row's basis) and solves as
System.solve does (midpoints at the working precision, ball LU, approx LU if the ball LU cannot certify).
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)                                  # -I drops the script's directory
os.environ.setdefault("HP_DIR", os.path.expanduser("~/w1228/hp"))
import numpy as np  # noqa: E402
from flint import arb, arb_mat, ctx  # noqa: E402

import scan_lib as S  # noqa: E402

R = S.R
COMMIT = "b540c8c9e"
RAW = os.path.expanduser("~/raw1228")
TILTED = os.path.join(RAW, "I1206-mac", "step1", "tilted_points_a7.csv")
NS = -18.2
USE_ROLES = ("fit", "Ht", "Hd")


def load_a7_rows():
    """the 1285 rows of the final fit (final_a7.py's load_rows_all)"""
    rows = R.load_rows(COMMIT, TILTED)
    n = 0
    for r in rows:
        if r.role == "excl":
            r.role = "fit"
            n += 1
    assert n == 7 and len(rows) == 1285, (n, len(rows))
    return rows


def new_direct_records():
    """[(D_str, Delta_str, err_sum, path)] of the four below-216 records, read from the files"""
    out = []
    for p in sorted(glob.glob(os.path.join(RAW, "I1177-win2", "below216_records", "D*", "record", "direct_s.jsonl"))):
        lines = [json.loads(x) for x in open(p) if x.strip()]
        assert len(lines) == 1, p
        j = lines[0]
        out.append((j["D_str"], j["Delta"], float(j["err_sum"]), os.path.relpath(p, RAW)))
    assert sorted(float(o[0]) for o in out) == [150.0, 187.5, 196.0, 206.0], out
    return sorted(out, key=lambda o: float(o[0]))


def make_row(Ds, Delta_str, sigma, group, tag, role):
    ctx.prec = 256
    r = R.Row(float(Ds), Ds, arb(Delta_str), sigma, group, tag)
    r.role = role
    return r


def synth_row(Ds, sigma, role="cand"):
    r = R.Row(float(Ds), Ds, arb(0), sigma, "synthetic", "synthetic", )
    r.role = role
    return r


def mid_mat(M, n, m=None):
    m = n if m is None else m
    return arb_mat([[arb(M[i, j].mid()) for j in range(m)] for i in range(n)])


class Base:
    """the A7 normal equations at order K and `bits`; `rows` carries every row any later call needs (new, candidate, grid rows have a role outside USE_ROLES)"""

    def __init__(self, rows, K, bits):
        ctx.prec = bits
        self.rows, self.K, self.bits = rows, K, bits
        self.T = R.basis(rows, NS, K, bits)
        self.use = [i for i, r in enumerate(rows) if r.role in USE_ROLES]
        self.sy = R.System(rows, self.T, self.use, K, bits)
        ctx.prec = bits
        b = arb_mat([[rows[i].y / arb(rows[i].sigma)] for i in self.use])
        g = self.sy.W * b
        self.N0 = self.sy.N
        self.g0 = arb_mat([[arb(g[i, 0].mid())] for i in range(K + 1)])

    # (T, sigma, y) of row i
    def item(self, i, y=None):
        r = self.rows[i]
        return (self.T[i], r.sigma, r.y if y is None else y)

    def system(self, add=(), sub=()):
        ctx.prec = self.bits
        K = self.K
        N, g = self.N0, self.g0
        for sign, items in ((1, add), (-1, sub)):
            for T, sig, y in items:
                w = arb_mat([[arb(t) / arb(sig)] for t in T[:K + 1]])
                N = N + (w * w.transpose()) * sign
                g = g + w * (arb(y) / arb(sig) * sign)
        return mid_mat(N, K + 1), mid_mat(g, K + 1, 1)

    def solve(self, add=(), sub=()):
        """(coefficients, N, certified)"""
        N, g = self.system(add, sub)
        ctx.prec = self.bits
        cert = True
        try:
            c = N.solve(g)
            if max(float(c[i, 0].rad()) for i in range(self.K + 1)) > 1e-30:       # the default `lu` path can return a wide ball (K 48 at 512 bits, step2/diag_solve512.out)
                c = N.solve(g, algorithm="precond")
                if max(float(c[i, 0].rad()) for i in range(self.K + 1)) > 1e-30:
                    cert = False
        except ZeroDivisionError:
            cert = False
            c = N.solve(g, algorithm="approx")
        return [arb(c[i, 0].mid()) for i in range(self.K + 1)], N, cert

    def value(self, c, T):
        ctx.prec = self.bits
        return sum((ck * t for ck, t in zip(c, T)), arb(0))

    def resid(self, c, idx, extra=()):
        """(formula - value)/sigma over rows idx and over the (T, sigma, y) of extra"""
        ctx.prec = self.bits
        out = [float((self.value(c, self.T[i]) - self.rows[i].y) / arb(self.rows[i].sigma)) for i in idx]
        out += [float((self.value(c, T) - arb(y)) / arb(s)) for T, s, y in extra]
        return np.array(out)

    def delta_inf(self, c):
        ctx.prec = self.bits
        return sum((ck * (1 if k % 2 == 0 else -1) for k, ck in enumerate(c)), arb(0))

    def inv(self, N):
        ctx.prec = self.bits
        return N.inv()

    def var(self, Ninv, T):
        """T^T N^-1 T: the formal variance of the formula at the row with basis T, under the rows' sigmas"""
        ctx.prec = self.bits
        K = self.K
        t = [arb(x) for x in T[:K + 1]]
        return sum((t[a] * Ninv[a, b].mid() * t[b] for a in range(K + 1) for b in range(K + 1)), arb(0))

    def formal_dinf(self, Ninv):
        ctx.prec = self.bits
        a = [1 if k % 2 == 0 else -1 for k in range(self.K + 1)]
        q = sum((a[i] * a[j] * Ninv[i, j].mid() for i in range(self.K + 1) for j in range(self.K + 1)), arb(0))
        return float(abs(q).sqrt())
