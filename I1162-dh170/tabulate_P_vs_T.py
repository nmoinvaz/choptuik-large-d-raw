"""P's h13 stage against T's (#1162 task 1): outers, NK products and dDelta per outer, and checks C1-C3.

    python3 -I tabulate_P_vs_T.py --T <tail_nk dir> --P <tailP dir> [--rc N] [--out FILE]
    python3 -I tabulate_P_vs_T.py --T <tail_nk dir> --selftest

NK products are the "h13 nk totals" figure: each solve's products plus those of a solve that reached max_products
and was redone after a refresh (kept in the refresh record's reason, "GCR at 25 products"). The final solves' products
alone (the "jvp residuals" of that line) are also given.

A run's folder holds release_ls.jsonl (one record per outer), nk.jsonl (one per NK solve and preconditioner) and
rls.log. Only harmonic 13 counts. Outers are counted as the records up to and including the one that releases
(T: 3, outer 2 releases), so "outers at most 2" means P releases at outer 1 or earlier; steps taken are given too.
The control: the parser must reproduce T's own "h13 nk totals" line (solves, products) from nk.jsonl.
"""
import argparse
import json
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
DELTA_TOL = Decimal("1e-25")  # C2
PRODUCT_FRAC = 0.54  # C3
MAX_OUTERS = 2  # C3


def jl(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line.replace("NaN", "null")))
    return out


def totals_line(path):
    m = None
    with open(path) as f:
        for line in f:
            g = re.match(r"\s*h13 nk totals: (\d+) solves, (\d+) products, (\d+) jvp residuals \((\d+) s\), "
                         r"preconditioner solves (\d+) s, (\d+) preconditioners? formed \((\d+) s\)", line)
            if g:
                m = [int(x) for x in g.groups()]
    return m


def first_products(pcs):
    """products of the solves that hit max_products before a refresh: only the refresh's reason text keeps them"""
    n = 0
    for r in pcs:
        g = re.match(r"GCR at (\d+) products", str(r.get("why") or ""))
        n += int(g.group(1)) if g else 0
    return n


def read_run(d):
    outers = [r for r in jl(os.path.join(d, "release_ls.jsonl")) if r.get("harm") == 13]
    nk = [r for r in jl(os.path.join(d, "nk.jsonl")) if str(r.get("tag") or "").startswith("h13 ")
          or r.get("event") == "pc_loaded"]
    solves = [r for r in nk if r["event"] == "solve"]
    pcs = [r for r in nk if r["event"] == "pc_formed"]
    loaded = [r for r in nk if r["event"] == "pc_loaded"]
    rel = [i for i, r in enumerate(outers) if r.get("done")]
    stepped = [r for r in outers if not r.get("done")]
    last = stepped[-1] if stepped else None
    return dict(dir=d, outers=outers, solves=solves, pcs=pcs, loaded=loaded,
                released=bool(rel), n_outers=len(outers), n_steps=len(stepped),
                products=sum(int(r["products"]) for r in solves) + first_products(pcs), n_solves=len(solves),
                products_final=sum(int(r["products"]) for r in solves),
                t_pc=sum(float(r["t_jac"]) + float(r["t_lu"]) for r in pcs),
                delta=Decimal(last["Delta"]) if last and last.get("Delta") else None,
                totals=totals_line(os.path.join(d, "rls.log")))


def fmt(x, p=3):
    return "-" if x is None else f"{x:.{p}e}"


def table(name, run):
    rows = [f"**{name}**", "", "| outer | start \\|F\\| | h13 step | dDelta | \\|F\\| after | fall | inner steps | seconds | note |",
            "|---|---|---|---|---|---|---|---|---|"]
    for r in run["outers"]:
        t = (r.get("trials") or [{}])[-1]
        fa = r.get("F_new")
        fall = (r["F"] / fa) if fa else None
        note = f"released ({r.get('released_by')})" if r.get("done") else ("" if r.get("accepted") else "not accepted")
        rows.append(f"| {r['outer']} | {fmt(r['F'])} | {fmt(r['dh'])} | {fmt(r['dDelta_full'])} | {fmt(fa)} | {fmt(fall, 1)} | "
                    f"{t.get('inner_steps', '-')} | {r.get('s', '-')} | {note} |")
    return "\n".join(rows)


def judge(T, P, rc):
    res = {}
    res["C1"] = (rc == 0 and P["released"], f"rc {rc}, released {P['released']}")
    if P["delta"] is None or T["delta"] is None:
        res["C2"] = (False, "no Delta")
        dd = None
    else:
        dd = abs(P["delta"] - T["delta"])
        res["C2"] = (dd <= DELTA_TOL, f"|Delta_P - Delta_T| = {dd:.3E} (bar {DELTA_TOL:.0E})")
    ratio = P["products"] / T["products"]
    ok_o = P["released"] and P["n_outers"] <= MAX_OUTERS
    ok_p = ratio <= PRODUCT_FRAC
    res["C3"] = (ok_o and ok_p, f"outers {P['n_outers']} (bar {MAX_OUTERS}; steps taken {P['n_steps']}), products {P['products']} of "
                                f"T's {T['products']} = {ratio:.3f} (bar {PRODUCT_FRAC})")
    res["C3 outers"] = (ok_o, f"{P['n_outers']} <= {MAX_OUTERS}")
    res["C3 products"] = (ok_p, f"{ratio:.3f} <= {PRODUCT_FRAC}")
    return res


def check_control(T):
    """the parser reproduces T's printed totals"""
    tl = T["totals"]
    ok = tl is not None and tl[0] == T["n_solves"] and tl[1] == T["products"] and tl[2] == T["products_final"]
    return ok, (f"parsed {T['n_solves']} solves, {T['products']} products, {T['products_final']} in final solves; "
                f"rls.log prints {tl[:3] if tl else None}")


def selftest(Tdir):
    T = read_run(Tdir)
    ok, msg = check_control(T)
    print("control (T's totals):", "ok" if ok else "FAIL", msg)
    bad = 0 if ok else 1
    # T against T: C1 and C2 hold, C3 must fail (3 outers, ratio 1)
    r = judge(T, T, 0)
    for k, want in (("C1", True), ("C2", True), ("C3", False)):
        got = r[k][0]
        print(f"T vs T {k}: {'pass' if got else 'fail'} (want {'pass' if want else 'fail'})", r[k][1])
        bad += got != want
    # a Delta off by 1e-24 must fail C2; a run with 0.5 of T's products and 2 outers must pass C3
    M = dict(T, delta=T["delta"] + Decimal("1e-24"))
    r = judge(T, M, 0)
    print("Delta + 1e-24 C2:", "pass" if r["C2"][0] else "fail", "(want fail)")
    bad += r["C2"][0]
    Q = dict(T, products=int(T["products"] * 0.5), n_outers=2)
    r = judge(T, Q, 0)
    print("half products, 2 outers C3:", "pass" if r["C3"][0] else "fail", "(want pass)")
    bad += not r["C3"][0]
    Q = dict(T, products=int(T["products"] * 0.6), n_outers=2)
    r = judge(T, Q, 0)
    print("0.6 products, 2 outers C3:", "pass" if r["C3"][0] else "fail", "(want fail)")
    bad += r["C3"][0]
    Q = dict(T, products=int(T["products"] * 0.5), n_outers=3)
    r = judge(T, Q, 0)
    print("half products, 3 outers C3:", "pass" if r["C3"][0] else "fail", "(want fail)")
    bad += r["C3"][0]
    print("selftest:", "FAIL" if bad else "ok", f"({bad} wrong)")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--T", required=True)
    ap.add_argument("--P")
    ap.add_argument("--rc", type=int, default=None)
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest(a.T)
    T, P = read_run(a.T), read_run(a.P)
    ok, msg = check_control(T)
    lines = [f"control, T's printed totals reproduced: {'ok' if ok else 'FAIL'} ({msg})", ""]
    lines += [table("T (stored tail_nk, h13)", T), "", table("P (this run, h13)", P), ""]
    lines += ["| | T | P |", "|---|---|---|",
              f"| outer records (to release) | {T['n_outers']} | {P['n_outers']} |",
              f"| outers that took a step | {T['n_steps']} | {P['n_steps']} |",
              f"| NK solves | {T['n_solves']} | {P['n_solves']} |",
              f"| NK products (printed total) | {T['products']} | {P['products']} |",
              f"| NK products, final solves only | {T['products_final']} | {P['products_final']} |",
              f"| preconditioners formed | {len(T['pcs'])} ({T['t_pc']:.0f} s) | {len(P['pcs'])} ({P['t_pc']:.0f} s) |",
              f"| preconditioner loaded | {len(T['loaded'])} | {len(P['loaded'])} |",
              f"| outer seconds (sum) | {sum(r.get('s', 0) for r in T['outers']):.0f} | {sum(r.get('s', 0) for r in P['outers']):.0f} |",
              f"| released Delta | {T['delta']} | {P['delta']} |", ""]
    res = judge(T, P, a.rc if a.rc is not None else 0)
    lines += ["| check | verdict | numbers |", "|---|---|---|"]
    for k, (v, m) in res.items():
        lines.append(f"| {k} | {'pass' if v else 'FAIL'} | {m} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        with open(a.out, "w") as f:
            f.write(text + "\n")
    return 0 if ok and all(v for k, (v, m) in res.items() if k in ("C1", "C2", "C3")) else 1


if __name__ == "__main__":
    sys.exit(main())
