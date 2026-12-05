"""#1214 extension E1 (REPORT.md): the dominant-balance enumeration with derivative scales eps^-rp, eps^-ra, eps^-rc, eps^-sg.
python balance_ext.py   -> balances_ext.json (about a few minutes); list_balances_ext.py -> balances_ext.txt"""
import json
import sys

import sympy as sp

from balance import System, fmt_set


def ext_systems():
    Ap, Am, Au, be, ka, ga, ze, rp, ra, rc, sg = sp.symbols("Ap Am Au beta kappa gamma zeta rp ra rc sg")
    vs = [Ap, Am, Au, be, ka, ga, ze, rp, ra, rc, sg]
    pm = {
        "p>m": dict(eq=[Au - Ap], strict=[Ap - Am], dl=2 * Ap),
        "m>p": dict(eq=[Au - Am], strict=[Am - Ap], dl=2 * Am),
        "p=m,u=max": dict(eq=[Ap - Am, Au - Ap], strict=[], dl=2 * Ap),
        "p=m,u<max": dict(eq=[Ap - Am], strict=[Ap - Au], dl=2 * Ap),
    }
    xc = {
        "kap<gam": dict(eq=[ze - ka], strict=[ga - ka], mn=ka),
        "kap>gam": dict(eq=[ze - ga], strict=[ka - ga], mn=ga),
        "kap=gam,zeta=kap": dict(eq=[ka - ga, ze - ka], strict=[], mn=ka),
        "kap=gam,zeta>kap": dict(eq=[ka - ga], strict=[ze - ka], mn=ka),
    }
    cases = []
    for pn, pd in pm.items():
        for xn, xd in xc.items():
            dl = pd["dl"]
            eqs = {
                "p": [("P1", "d", ze - Ap - rp), ("P2", "d", ka - Ap - sg), ("P3", "a", 1 + ga - 2 * be - Ap),
                      ("P4", "a", ga - Ap), ("P5", "a", ga - Au)],
                "m": [("M1", "d", xd["mn"] - Am - rp), ("M2", "d", ka - Am - sg), ("M3", "a", 1 + ga - 2 * be - Am),
                      ("M4", "a", ga - Am), ("M5", "a", ga - Au)],
                "a": [("A1", "d", -be - ra), ("A2", "a", -be - dl), ("A3", "a", 1 - 3 * be)],
                "c": [("C1", "d", ga - rc), ("C2", "a", 1 + ga - 2 * be)],
            }
            # growth (delta > 0, beta > 0, Ap > 0, Am > 0) is imposed from the first LP: it only prunes, the growing rows are the same
            S = System(vs, eqs, extra_eq=pd["eq"] + xd["eq"], strict_gt=pd["strict"] + xd["strict"] + [dl, be, Ap, Am],
                       extra_ge=[be, ka, ga, ze, rp, ra, rc, sg], optional=["c"])
            cases.append(((pn, xn), S, dl))
    return vs, cases


def run(path="balances_ext.json"):
    vs, cases = ext_systems()
    Ap, Am, Au, be, ka, ga, ze, rp, ra, rc, sg = vs
    rows = []
    for (pn, xn), S, dl in cases:
        for b in S.enumerate(order=["a", "c", "p", "m"]):
            keep = [Ap, Am, be, rp, ra, sg]
            rel = S.relations(b, keep)
            relx = S.relations(b, keep + [ka, ga, rc])
            ok, pt, t = S.feasible(b)
            grows = True
            rows.append(dict(case_pm=pn, case_xc=xn, a=sorted(b["a"]), c=None if b["c"] is None else sorted(b["c"]),
                             p=sorted(b["p"]), m=sorted(b["m"]), rel_meas=[str(r) for r in rel], rel_pos=[str(r) for r in relx],
                             grows=bool(grows), delta=str(dl), point=[round(float(v), 4) for v in pt], margin=round(float(t), 6)))
    json.dump(rows, open(path, "w"), indent=1)
    return rows


if __name__ == "__main__":
    rows = run()
    print(len(rows), "consistent (case, balance) rows;", sum(r["grows"] for r in rows), "admit growing fields")
