"""Tropical dominant-balance enumerator (#1214).

Each equation is a list of terms (label, kind, exponent); the exponent is a sympy expression, linear in the
exponent variables, giving the power of eps of that term. kind 'd' = pure derivative term (may be the only dominant
term: the field is then constant at leading order), 'a' = algebraic term.
A balance picks per equation the set S of terms at the minimum exponent (|S| >= 2, or one 'd' term) and requires every
other term of the equation to have a strictly larger exponent. Feasibility is an LP (scipy) with margin; relations
are solved exactly (sympy).

python -I balance.py --toy | --toy-mut | --real
"""
import itertools
import sys

import numpy as np
import sympy as sp
from scipy.optimize import linprog

MARGIN = 1e-6
BOUND = 20.0


def lin(expr, vs):
    """coefficients (len(vs)) and constant of a linear sympy expression"""
    expr = sp.expand(expr)
    c = [float(expr.coeff(v)) for v in vs]
    k = float(expr.subs({v: 0 for v in vs}))
    return np.array(c), k


class System:
    """vs: list of exponent variables; eqs: {name: [(label, kind, expr)]}; extra_eq / extra_ge: constraints
    expr == 0 and expr >= 0 (non-strict), strict_gt: expr > 0 (strict); all linear in vs"""

    def __init__(self, vs, eqs, extra_eq=(), extra_ge=(), strict_gt=(), bounds=None, optional=()):
        self.vs, self.eqs = list(vs), eqs
        self.optional = set(optional)       # equations allowed to have no power-law balance (flagged)
        self.extra_eq, self.extra_ge, self.strict_gt = list(extra_eq), list(extra_ge), list(strict_gt)
        self.bounds = bounds or {}

    def feasible(self, picks):
        """picks: {eqname: set of labels}. Returns (ok, point, margin)."""
        n = len(self.vs)
        A_eq, b_eq, A_ub, b_ub = [], [], [], []   # variables: vs + t (margin)
        for e in self.extra_eq:
            c, k = lin(e, self.vs)
            A_eq.append(np.append(c, 0)); b_eq.append(-k)
        for e in self.extra_ge:
            c, k = lin(e, self.vs)           # c.v + k >= 0
            A_ub.append(np.append(-c, 0)); b_ub.append(k)
        for e in self.strict_gt:
            c, k = lin(e, self.vs)           # c.v + k >= t
            A_ub.append(np.append(-c, 1)); b_ub.append(k)
        for name, S in picks.items():
            if S is None:
                continue
            terms = {l: ex for l, kd, ex in self.eqs[name]}
            S = list(S)
            ref = terms[S[0]]
            for l in S[1:]:
                c, k = lin(terms[l] - ref, self.vs)
                A_eq.append(np.append(c, 0)); b_eq.append(-k)
            for l, ex in terms.items():
                if l in S:
                    continue
                c, k = lin(ex - ref, self.vs)   # ex - ref >= t
                A_ub.append(np.append(-c, 1)); b_ub.append(k)
        cost = np.zeros(n + 1); cost[-1] = -1.0
        bnds = [self.bounds.get(v, (-BOUND, BOUND)) for v in self.vs] + [(0, 1)]
        res = linprog(cost, A_ub=np.array(A_ub) if A_ub else None, b_ub=np.array(b_ub) if b_ub else None,
                      A_eq=np.array(A_eq) if A_eq else None, b_eq=np.array(b_eq) if b_eq else None,
                      bounds=bnds, method="highs")
        if res.status != 0:
            return False, None, 0.0
        t = -res.fun
        return t >= MARGIN, res.x[:n], t

    def subsets(self, name):
        terms = self.eqs[name]
        labs = [l for l, kd, ex in terms]
        out = []
        for r in range(2, len(labs) + 1):
            out += [frozenset(c) for c in itertools.combinations(labs, r)]
        out += [frozenset([l]) for l, kd, ex in terms if kd == "d"]
        if name in self.optional:
            out.append(None)
        return out

    def enumerate(self, order=None):
        order = order or list(self.eqs)
        found = []

        def rec(i, picks):
            if i == len(order):
                found.append(dict(picks))
                return
            for S in self.subsets(order[i]):
                p2 = dict(picks); p2[order[i]] = S
                ok, _, _ = self.feasible(p2)
                if ok:
                    rec(i + 1, p2)
        rec(0, {})
        # a "no balance" pick stands only where the equation has no real balance with the same other picks
        keyf = lambda b, n: tuple(sorted((k, tuple(sorted(v)) if v else v) for k, v in b.items() if k != n))
        for n in self.optional:
            real = {keyf(b, n) for b in found if b.get(n) is not None}
            found = [b for b in found if b.get(n) is not None or keyf(b, n) not in real]
        return found

    def relations(self, picks, keep):
        """equalities of the balance, eliminated onto the variables in keep: list of sympy Eq rows"""
        eqs = [sp.sympify(e) for e in self.extra_eq]
        for name, S in picks.items():
            if S is None:
                continue
            terms = {l: ex for l, kd, ex in self.eqs[name]}
            S = list(S)
            for l in S[1:]:
                eqs.append(terms[S[0]] - terms[l])
        if not eqs:
            return []
        others = [v for v in self.vs if v not in keep]
        cols = others + list(keep)
        M = sp.Matrix([[sp.expand(e).coeff(v) for v in cols] + [-sp.expand(e).subs({v: 0 for v in self.vs})] for e in eqs])
        R, piv = M.rref()
        rel = []
        for r in range(R.rows):
            row = R.row(r)
            if all(row[j] == 0 for j in range(len(cols) + 1)):
                continue
            if all(row[j] == 0 for j in range(len(others))):
                rel.append(sp.Eq(sum(row[len(others) + j] * keep[j] for j in range(len(keep))), row[len(cols)]))
        return rel


# ---------------------------------------------------------------- toys
def toy_system(k, kc, alpha0, with_c):
    """T1 / T2: F^2 ~ eps^-2 alpha0 prescribed. exponent variables: beta (a ~ eps^-beta), gc (c ~ eps^gc)."""
    beta, gc = sp.symbols("beta gc")
    A1 = ("A1", "d", -beta)                              # 2 x a_x
    A2 = ("A2", "a", -beta - 2 * sp.Rational(alpha0).limit_denominator(1000))   # a F^2
    A3 = ("A3", "a", k - 3 * beta)                       # eps^k a^3
    eqs = {"a": [A1, A2, A3]}
    vs = [beta]
    if with_c:
        eqs["c"] = [("C1", "d", gc), ("C2", "a", kc + gc - 2 * beta)]   # x c_x ; eps^kc c (a^2 - 1)
        vs = [beta, gc]
    return System(vs, eqs, extra_ge=[beta], bounds={}, optional=["c"] if with_c else [])


# ---------------------------------------------------------------- real system
def real_systems():
    Ap, Am, Au, be, ka, ga, ze = sp.symbols("Ap Am Au beta kappa gamma zeta")
    vs = [Ap, Am, Au, be, ka, ga, ze]
    cases = []
    pm = {
        "p>m": dict(eq=[Au - Ap], strict=[Ap - Am], ge=[], dl=2 * Ap),
        "m>p": dict(eq=[Au - Am], strict=[Am - Ap], ge=[], dl=2 * Am),
        "p=m,u=max": dict(eq=[Ap - Am, Au - Ap], strict=[], ge=[], dl=2 * Ap),
        "p=m,u<max": dict(eq=[Ap - Am], strict=[Ap - Au], ge=[], dl=2 * Ap),
    }
    xc = {
        "kap<gam": dict(eq=[ze - ka], strict=[ga - ka], mn=ka),
        "kap>gam": dict(eq=[ze - ga], strict=[ka - ga], mn=ga),
        "kap=gam,zeta=kap": dict(eq=[ka - ga, ze - ka], strict=[], mn=ka),
        "kap=gam,zeta>kap": dict(eq=[ka - ga], strict=[ze - ka], mn=ka),
    }
    for pn, pd in pm.items():
        for xn, xd in xc.items():
            dl = pd["dl"]
            eqs = {
                "p": [("P1", "d", ze - Ap),                 # (x - c) x p_x
                      ("P2", "d", ka - Ap),                 # omega x p_th
                      ("P3", "a", 1 + ga - 2 * be - Ap),    # G p = eps c (a^2-1) p
                      ("P4", "a", ga - Ap),                 # c p
                      ("P5", "a", ga - Au)],                # (n/2) c u
                "m": [("M1", "d", xd["mn"] - Am),           # (x + c) x m_x
                      ("M2", "d", ka - Am),                 # omega x m_th
                      ("M3", "a", 1 + ga - 2 * be - Am),    # G m
                      ("M4", "a", ga - Am),                 # c m
                      ("M5", "a", ga - Au)],                # (n/2) c u
                "a": [("A1", "d", -be),                     # 2 x a_x
                      ("A2", "a", -be - dl),                # a e
                      ("A3", "a", 1 - 3 * be)],             # eps a (a^2-1)
                "c": [("C1", "d", ga),                      # x c_x
                      ("C2", "a", 1 + ga - 2 * be)],        # eps c (a^2-1)
            }
            sysm = System(vs, eqs, extra_eq=pd["eq"] + xd["eq"], strict_gt=pd["strict"] + xd["strict"],
                          extra_ge=[be, ka, ga, ze], optional=["c"])
            # zeta >= min(kappa, gamma) is built into the case equations; bounds on c and x: c <= 1, x <= 1
            cases.append(((pn, xn), sysm, dl))
    return vs, cases


def fmt_set(S):
    return "{" + ",".join(sorted(S)) + "}"


def run_toy(mut):
    out = []
    alpha0 = 0.30
    for with_c, label in ((False, "T1"), (True, "T2")):
        k = 2 if mut else 1
        kc = k + 1 if mut else k       # mutation changes one power: k (a-eq) in T1, k and kc in T2 as registered
        if with_c and mut:
            k, kc = 1, 2               # T2 mutation: only the c-equation's power changes
        S = toy_system(k, kc, alpha0, with_c)
        bal = S.enumerate()
        out.append("%s%s: k = %d%s, alpha0 = %.2f: %d consistent balance(s)" % (label, " (mutated)" if mut else "", k, ", kc = %d" % kc if with_c else "", alpha0, len(bal)))
        beta = S.vs[0]
        for b in bal:
            rel = S.relations(b, [beta])
            cs = "; c-eq " + ("NO power-law balance (ln c ~ eps^(kc-2beta))" if b["c"] is None else fmt_set(b["c"])) if "c" in b else ""
            out.append("   a-eq %s%s -> %s" % (fmt_set(b["a"]), cs, [str(r) for r in rel]))
    return out


def run_real(path="balances.json"):
    import json
    vs, cases = real_systems()
    Ap, Am, Au, be, ka, ga, ze = vs
    rows = []
    for (pn, xn), S, dl in cases:
        for b in S.enumerate(order=["a", "c", "p", "m"]):
            rel = S.relations(b, [Ap, Am, be])          # relations among the measured exponents only
            relx = S.relations(b, [Ap, Am, be, ka, ga])  # and with the position and c exponents
            ok, pt, t = S.feasible(b)
            # growing fields (as in #1204): the balance must also admit delta > 0 and beta > 0
            S.strict_gt.extend([dl, be])
            grows = S.feasible(b)[0]
            del S.strict_gt[-2:]
            rows.append(dict(case_pm=pn, case_xc=xn, a=sorted(b["a"]), c=None if b["c"] is None else sorted(b["c"]),
                             p=sorted(b["p"]), m=sorted(b["m"]), rel_meas=[str(r) for r in rel], rel_pos=[str(r) for r in relx],
                             grows=bool(grows), delta=str(dl), point=[round(float(v), 4) for v in pt], margin=round(float(t), 6)))
    json.dump(rows, open(path, "w"), indent=1)
    return rows


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "--toy"
    if mode in ("--toy", "--toy-mut"):
        print("\n".join(run_toy(mode == "--toy-mut")))
    if mode == "--real":
        rows = run_real()
        print(len(rows), "consistent (case, balance) rows -> balances.json")
