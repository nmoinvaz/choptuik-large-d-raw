#!/usr/bin/env python3
"""Real-axis scan of the D = infinity perturbation map S(lambda) of the M-harmonic inner model (GAMMA.md 6.1, #356).

S(lambda) is `first_order_hier.sch_lam`: the 2 x 2 Schur complement of the multiplier of the harmonic-1 profiles, on the
stored zero x of data/first_order_hier_M{M}_xi0.2.json (xi1 = 0.2, rtol 1e-12). The scan evaluates it on
lambda = 0.05 + 0.1 k (k = 0..119), keeps S, det S and rho = sigma_min / sigma_max, and reads zero candidates by the rule
written in GAMMA.md 6.1 before the run: a sign change of det S in a grid interval, or rho < 1e-3 at a grid point.

    python3 lam_scan.py pilot REPO [--mutate=xi1] [--tol5=1e-5]   reproduces the checks logs' singular values at lambda = 0.5 and 1
    python3 lam_scan.py eval REPO OUT.jsonl --part=i/n   one worker of the scan (M 5 tasks first, then M 3), resumable
    python3 lam_scan.py refine REPO OUT.jsonl REF.jsonl  secant on det S in each candidate interval, to |dlam| < 1e-6
    python3 lam_scan.py controls OUT.jsonl [--coarse] [--factor=poly]   planted zeros on the stored evaluations; --coarse must exit 1
    python3 lam_scan.py report OUT.jsonl [REF.jsonl]     the candidates per M, the CSV and the table

Exit codes: pilot 0 when every value reproduces; controls 0 when every planted zero is found as a new candidate and
nothing else is new; report 0.
"""
import argparse
import json
import math
import os
import sys
import time

import numpy as np

XI1 = 0.2
GRID = [round(0.05 + 0.1 * k, 12) for k in range(120)]
RHO_CUT = 1e-3
PLANTS = [3.10, 3.20, 7.77]
# values the checks logs print (solver/inner_pert/logs/first_order_hier_M{3,5}_checks.log): Sch singular values
LOGGED = {(5, 0.5): [9808.21976412, 378.30204437], (5, 1.0): [2.21447780e+04, 2.40886531e-02],
          (3, 0.5): [11026.98474816, 431.22182805], (3, 1.0): [2.47967705e+04, 2.13249978e-06]}


def setup(repo, M, xi1=XI1):
    sys.path.insert(0, os.path.join(repo, "solver", "inner_pert"))
    import first_order_hier as H
    H.R.RTOL = 1e-12
    x = np.array(json.load(open(os.path.join(repo, "solver", "inner_pert", "data", f"first_order_hier_M{M}_xi0.2.json")))["x"])
    return H, x


def evaluate(H, x, M, lam, xi1=XI1):
    t = time.time()
    Sch, _, _, resH = H.sch_lam(x, M, xi1, lam)
    sv = np.linalg.svd(Sch, compute_uv=False)
    return dict(M=M, lam=lam, S=Sch.tolist(), sv=sv.tolist(), det=float(np.linalg.det(Sch)), resH=float(resH),
                sec=round(time.time() - t, 1), pid=os.getpid())


def load(path):
    out = {}
    for line in open(path):
        r = json.loads(line)
        out.setdefault(r["M"], {})[round(r["lam"], 9)] = r
    return out


def pilot(a):
    ok = True
    for (M, lam), want in LOGGED.items():
        H, x = setup(a.repo, M)
        r = evaluate(H, x, M, lam, xi1=0.25 if a.mutate == "xi1" else XI1)
        rel = [abs(r["sv"][i] - want[i]) / want[i] for i in range(2)]
        # the small singular value at the exact mode lam = 1 is at the noise floor of the zero: not compared
        # M 5 is tiered at 1e-5: the first pilot at 1e-6 differed by 1.2e-6 at M 5 (5e-11 at M 3), bit-reproducibly on dh610
        # (1 and 4 threads), so the gap to the logs is from the machine that wrote them (logs/pilot.log, logs/repeat_check_t*.log)
        base = 1e-5 if (M == 5 and a.tol5 > 0) else 1e-6
        tol = [base, math.inf if lam == 1.0 else base]
        good = all(rel[i] <= tol[i] for i in range(2))
        ok &= good
        print(f"M {M} lam {lam}: sv {r['sv']} logged {want} rel {rel[0]:.1e} {rel[1]:.1e} {'ok' if good else 'DIFFERS'} [{r['sec']} s]", flush=True)
    sys.exit(0 if ok else 1)


def tasks():
    return [(M, lam) for M in (5, 3) for lam in GRID]


def eval_worker(a):
    i, n = (int(t) for t in a.part.split("/"))
    done = load(a.out) if os.path.exists(a.out) else {}
    cache = {}
    for k, (M, lam) in enumerate(tasks()):
        if k % n != i or round(lam, 9) in done.get(M, {}):
            continue
        if M not in cache:
            cache[M] = setup(a.repo, M)
        H, x = cache[M]
        r = evaluate(H, x, M, lam)
        with open(a.out, "a") as f:
            f.write(json.dumps(r) + "\n")
        print(f"M {M} lam {lam:.2f} det {r['det']:+.4e} rho {r['sv'][1] / r['sv'][0]:.2e} [{r['sec']} s]", flush=True)


def rho_of(S):
    sv = np.linalg.svd(np.array(S), compute_uv=False)
    return sv[1] / sv[0]


FACTOR = "bounded"


def plant(S, lam, ps):
    """a planted zero at p: row 1 of S times (lam - p) ('poly', the literal GAMMA.md 6.1 text) or (lam - p)/(1 + |lam - p|)
    ('bounded'). The first form scales row 1 by up to 74x at lam < 1, and rho is not invariant under row scaling: it put
    rho < 1e-3 flags at lam = 0.05 to 1.15 (logs/controls_poly_factor.log). The bounded form vanishes only at p."""
    S = np.array(S, float)
    for p in ps:
        S[0, :] *= (lam - p) if FACTOR == "poly" else (lam - p) / (1 + abs(lam - p))
    return S


def candidates(pts, ps=(), step_every=1, rho_test=True):
    """pts: {lam: record}. Returns [(lo, hi, kind)]: kind 'sign' (det changes sign in [lo, hi]), 'rho' (rho < RHO_CUT at lo)."""
    lams = sorted(pts)[::step_every]
    S = {l: plant(pts[l]["S"], l, ps) for l in lams}
    det = {l: float(np.linalg.det(S[l])) for l in lams}
    out = []
    for lo, hi in zip(lams, lams[1:]):
        if det[lo] * det[hi] < 0:
            out.append((lo, hi, "sign"))
    if rho_test:
        for l in lams:
            if rho_of(S[l]) < RHO_CUT and not any(c[0] - 1e-9 <= l <= c[1] + 1e-9 for c in out):
                out.append((l, l, "rho"))
    return sorted(out)


def poleish(pts, lo, hi):
    """a sign change with |det| larger at both ends than one step further out is a pole's Lambda shape, not a zero's V"""
    lams = sorted(pts)
    i = lams.index(lo)
    if i == 0 or i + 2 >= len(lams):
        return False
    d = lambda l: abs(np.linalg.det(np.array(pts[l]["S"])))
    return bool(d(lo) > d(lams[i - 1]) and d(hi) > d(lams[i + 2]))


def controls(a):
    global FACTOR
    FACTOR = a.factor
    ev = load(a.out)
    ok = True
    for M in sorted(ev):
        pts = ev[M]
        every, rho = (5, False) if a.coarse else (1, True)
        base = candidates(pts, step_every=every, rho_test=rho)
        planted = candidates(pts, ps=PLANTS, step_every=every, rho_test=rho)
        new = [c for c in planted if c not in base]
        hit = [any(c[0] <= p <= c[1] for c in new) for p in PLANTS]
        good = all(hit) and len(new) == len(PLANTS)
        ok &= good
        print(f"M {M}{' coarse' if a.coarse else ''}: base {len(base)} candidates, planted {len(planted)}, new {len(new)}, "
              f"planted found {hit}: {'pass' if good else 'FAIL'}")
    sys.exit(0 if ok else 1)


def refine(a):
    ev = load(a.out)
    out = open(a.ref, "a")
    for M in sorted(ev):
        if a.Ms and M not in a.Ms:
            continue
        pts = ev[M]
        H, x = setup(a.repo, M)
        for lo, hi, kind in candidates(pts):
            if kind == "rho":
                lo, hi = lo - 0.1, lo + 0.1
            a0, a1 = lo, hi
            d0 = float(np.linalg.det(np.array(pts[round(a0, 9)]["S"]))) if round(a0, 9) in pts else evaluate(H, x, M, a0)["det"]
            d1 = float(np.linalg.det(np.array(pts[round(a1, 9)]["S"]))) if round(a1, 9) in pts else evaluate(H, x, M, a1)["det"]
            hist = []
            for it in range(14):
                lam = a1 - d1 * (a1 - a0) / (d1 - d0) if d1 != d0 else 0.5 * (a0 + a1)
                if not (min(a0, a1) <= lam <= max(a0, a1)):
                    lam = 0.5 * (a0 + a1)               # secant left the bracket: bisect
                r = evaluate(H, x, M, lam)
                hist.append((lam, r["det"], r["sv"][1] / r["sv"][0]))
                print(f"M {M} [{lo:.2f},{hi:.2f}] it {it}: lam {lam:.9f} det {r['det']:+.4e} rho {hist[-1][2]:.2e}", flush=True)
                if d0 * r["det"] < 0:
                    a1, d1 = lam, r["det"]
                else:
                    a0, d0 = lam, r["det"]
                if abs(a1 - a0) < 1e-6:
                    break
            lam, dt, rho = min(hist, key=lambda h: abs(h[1]))
            out.write(json.dumps(dict(M=M, lo=lo, hi=hi, kind=kind, lam=lam, det=dt, rho=rho, bracket=abs(a1 - a0),
                                      pole=poleish(pts, lo, hi) if kind == "sign" else False, its=len(hist))) + "\n")
            out.flush()


def report(a):
    ev = load(a.out)
    ref = [json.loads(l) for l in open(a.ref)] if a.ref and os.path.exists(a.ref) else []
    csv = os.path.join(os.path.dirname(os.path.abspath(a.out)), "lam_scan.csv")
    with open(csv, "w") as f:
        f.write("M,lam,det,sigma_max,sigma_min,rho,resH,seconds\n")
        for M in sorted(ev):
            for lam in sorted(ev[M]):
                r = ev[M][lam]
                f.write(f"{M},{lam:.2f},{r['det']:.6e},{r['sv'][0]:.6e},{r['sv'][1]:.6e},{r['sv'][1] / r['sv'][0]:.4e},{r['resH']:.2e},{r['sec']}\n")
    print("wrote", csv)
    print("| M | points | candidates (interval, kind) | refined λ (|det|, ρ) | poles |")
    print("|---|---|---|---|---|")
    for M in sorted(ev):
        c = candidates(ev[M])
        rf = [r for r in ref if r["M"] == M]
        txt = "; ".join(f"[{lo:.2f}, {hi:.2f}] {k}" for lo, hi, k in c)
        rtxt = "; ".join(f"{r['lam']:.6f} ({abs(r['det']):.1e}, {r['rho']:.1e})" for r in rf)
        print(f"| {M} | {len(ev[M])} | {len(c)}: {txt} | {rtxt} | {sum(poleish(ev[M], lo, hi) for lo, hi, k in c if k == 'sign')} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["pilot", "eval", "refine", "controls", "report"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--mutate", default="")
    ap.add_argument("--part", default="0/1")
    ap.add_argument("--coarse", action="store_true")
    ap.add_argument("--tol5", type=float, default=0.0)
    ap.add_argument("--Ms", default="")
    ap.add_argument("--factor", default="bounded", choices=["bounded", "poly"])
    a = ap.parse_args()
    a.Ms = [int(t) for t in a.Ms.split(",") if t]
    if a.cmd == "pilot":
        a.repo = a.args[0]
        pilot(a)
    elif a.cmd == "eval":
        a.repo, a.out = a.args[:2]
        eval_worker(a)
    elif a.cmd == "refine":
        a.repo, a.out, a.ref = a.args[:3]
        refine(a)
    elif a.cmd == "controls":
        a.out = a.args[0]
        controls(a)
    else:
        a.out, a.ref = a.args[0], (a.args[1] if len(a.args) > 1 else None)
        report(a)


if __name__ == "__main__":
    main()
