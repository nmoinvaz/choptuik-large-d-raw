#!/usr/bin/env python3
"""#1222: the joint release of D 10000's harmonics 15-23 against the sequential record (criteria.md).

    check_1222.py --raw=RAW --hp=HP --site=SITE --joint=DIR_A --left=DIR_C [--mutate=none|shift|slow|same|dd]
    check_1222.py --raw=RAW --selftest

RAW is a checkout of the raw-data repository holding I1098-dh170/ladder/D10000/tail_a and I1098-mac-a/ladder_records/D10000.
DIR_A is the joint run's output folder (release_ls.jsonl, rls.log, nk.jsonl, release_ls_h15-23_D10000.0000.npz, wall.txt),
DIR_C the left-out run's (group {15}). HP and SITE go on sys.path to read a state's Delta (octo_corrector). --selftest runs
the rules on a synthetic joint run built from the sequential record and then each mutation, which must exit 1.

Exits 0 when P1, P2, C1, C2 and C3 all hold, 1 otherwise.
"""
import json
import os
import re
import sys

C1_TOL = 3e-31   # the sequential h17..h23 dDeltas (same state, one preconditioner refreshed) spread by 1.4e-31
C3_TOL = 6e-31


def seq_record(raw):
    t = os.path.join(raw, "I1098-dh170/ladder/D10000/tail_a")
    lad = json.loads(open(os.path.join(raw, "I1098-mac-a/ladder_records/D10000/direct_s.jsonl")).readline())
    log = open(os.path.join(t, "rls.log")).read().splitlines()
    start, secs = {}, {}
    for ln in log:
        m = re.match(r"\s+h(\d+) outer 0 \(.* Jacobian\) starts (\d\d):(\d\d):(\d\d) UTC", ln)
        if m:
            start[int(m[1])] = int(m[2]) * 3600 + int(m[3]) * 60 + int(m[4])
        m = re.match(r"\s+h(\d+) outer 0: target \|F\| \S+, harmonic-\d+ step \S+ \((\d+) s\)", ln)
        if m:
            secs[int(m[1])] = int(m[2])
    ks = [15, 17, 19, 21, 23]
    span = (start[23] + secs[23] - start[15]) % 86400
    prods, dd, tjac = {}, {}, 0.0
    for ln in open(os.path.join(t, "nk.jsonl")):
        r = json.loads(ln)
        m = re.match(r"h(\d+) outer 0 target$", r.get("tag", ""))
        if m and int(m[1]) in ks and r["event"] == "solve":
            prods[int(m[1])] = r["products"]
            dd[int(m[1])] = r["dDelta"]
        if m and int(m[1]) in ks and r["event"] == "pc_formed":
            tjac += r["t_jac"]
    return dict(Delta=lad["Delta"], err_sum=lad["err_sum"], span=span, step_secs=secs, products=prods, dDelta=dd,
                t_jac=tjac, F=lad["F_final"])


def read_run(d, hp, site, lab, k0):
    """A run's dDelta, wall time, products, forming time and Delta, from its folder."""
    recs = [json.loads(x) for x in open(os.path.join(d, "release_ls.jsonl"))]
    r0 = next(r for r in recs if r["harm"] == k0 and r["outer"] == 0)
    wall = float(open(os.path.join(d, "wall.txt")).read().split()[0])
    prods, tjac = 0, 0.0
    for ln in open(os.path.join(d, "nk.jsonl")):
        r = json.loads(ln)
        if r["event"] == "solve":
            prods += r["products"]
        if r["event"] == "pc_formed":
            tjac += r["t_jac"]
    sys.path[:0] = [site, hp]
    from octo_corrector import delta_digits, load_o
    z8, _ = load_o(os.path.join(d, f"release_ls_h{lab}_D10000.0000.npz"))
    return dict(dDelta=r0["dDelta_full"], F=r0["F"], wall=wall, products=prods, t_jac=tjac, Delta=delta_digits(z8, 40),
                outers=len([r for r in recs if r["harm"] == k0]), stepped=any("F_new" in r for r in recs))


def judge(seq, A, C, mutate="none"):
    from decimal import Decimal as Dec, getcontext
    getcontext().prec = 60
    A, C = dict(A), dict(C)
    if mutate == "shift":
        A["Delta"] = str(Dec(A["Delta"]) + Dec("5e-26"))
    if mutate == "slow":
        A["wall"] = 2 * seq["span"]
    if mutate == "same":
        C = dict(A)
    if mutate == "dd":
        A["dDelta"] += 5e-30
    dD = Dec(A["Delta"]) - Dec(seq["Delta"])
    rec_a, rec_c = seq["dDelta"][23], seq["dDelta"][15]
    rows = [
        ("P1  |Delta_joint - Delta_seq| <= err_sum", abs(dD) <= Dec(seq["err_sum"]),
         f"{float(dD):.4e} against err_sum {seq['err_sum']:.4e}"),
        ("P2  joint wall < sequential span", A["wall"] < seq["span"], f"{A['wall']:.0f} s against {seq['span']} s"),
        ("C1  left-out dDelta = recorded h15's", abs(C["dDelta"] - rec_c) <= C1_TOL,
         f"{C['dDelta']:.6e} against {rec_c:.6e}, diff {C['dDelta'] - rec_c:+.2e} (tol {C1_TOL:g})"),
        ("C2  joint dDelta = recorded h23's", abs(A["dDelta"] - rec_a) <= C1_TOL,
         f"{A['dDelta']:.6e} against {rec_a:.6e}, diff {A['dDelta'] - rec_a:+.2e} (tol {C1_TOL:g})"),
        ("C3  joint minus left-out = recorded shift", abs((A["dDelta"] - C["dDelta"]) - (rec_a - rec_c)) <= C3_TOL,
         f"{A['dDelta'] - C['dDelta']:+.6e} against {rec_a - rec_c:+.6e}, diff "
         f"{(A['dDelta'] - C['dDelta']) - (rec_a - rec_c):+.2e} (tol {C3_TOL:g})"),
    ]
    for name, ok, msg in rows:
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {msg}")
    print(f"info  joint forming {A['t_jac']:.0f} s against sequential {seq['t_jac']:.0f} s; joint products {A['products']} "
          f"against sequential {sum(seq['products'].values())} ({seq['products']}); joint F {A['F']:.6e} against "
          f"{seq['F']:.6e}")
    return all(ok for _, ok, _ in rows)


def main():
    opt = dict(a.lstrip("-").split("=", 1) if "=" in a else (a.lstrip("-"), "1") for a in sys.argv[1:])
    seq = seq_record(opt["raw"])
    if "selftest" in opt:
        # a joint run as the sequential record predicts it: the same Delta, the pending dDelta of h23, a fifth of the time
        A = dict(Delta=seq["Delta"], dDelta=seq["dDelta"][23], wall=0.2 * seq["span"], products=8, t_jac=6500.0, F=seq["F"])
        C = dict(A, dDelta=seq["dDelta"][15])
        bad = 0
        for m in ("none", "shift", "slow", "same", "dd"):
            ok = judge(seq, A, C, m)
            print(f"-- mutate {m}: {'exit 0' if ok else 'exit 1'}")
            bad += ok != (m == "none")
        print("selftest:", "OK (none passes, every mutation fires)" if not bad else f"{bad} wrong")
        sys.exit(1 if bad else 0)
    hp, site = os.path.expanduser(opt["hp"]), os.path.expanduser(opt["site"])
    A = read_run(opt["joint"], hp, site, "15-23", 15)
    C = read_run(opt["left"], hp, site, "15", 15)
    print(f"joint run: {A['outers']} outer step(s), stepped {A['stepped']}; left-out run: {C['outers']} outer step(s)")
    sys.exit(0 if judge(seq, A, C, opt.get("mutate", "none")) else 1)


if __name__ == "__main__":
    main()
