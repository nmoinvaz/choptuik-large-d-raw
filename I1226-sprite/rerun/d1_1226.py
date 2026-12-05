#!/usr/bin/env python3
"""#1226 step 4: is err_xcheck_M the first pending dDelta of the tail's h13 re-converge (#1221 D1)?

    ~/venv/bin/python -I d1_1226.py OUT.json RECORD_DIR [RECORD_DIR ...]

Rule (REPORT.md 0.6): D1 holds iff |err_xcheck_M - |first|| <= 5e-5 |first|, first = dDelta_full of the first harm-13 line of
tail/release_ls.jsonl. Controls: the same test against T_M must fail; err_xcheck_M x 1.001 must fail.
"""
import json
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 120


def fr(s):
    return Fraction(Decimal(s))


def L(p):
    with open(p) as fh:
        return [json.loads(x) for x in fh if x.strip()]


def holds(x, first, tol=5e-5):
    return abs(x - abs(first)) <= tol * abs(first)


out = {}
for d in sys.argv[2:]:
    rec = L(f"{d}/record.jsonl")[-1]
    m32 = [r for r in L(f"{d}/rls13/release_ls.jsonl") if r.get("accepted") is True and r.get("harm") == 13 and r.get("Delta")][-1]
    tl = L(f"{d}/tail/release_ls.jsonl")
    h13 = [r for r in tl if r["harm"] == 13]
    first = h13[0]["dDelta_full"]
    acc13 = [r for r in h13 if r.get("accepted") is True and r.get("Delta")]
    D32 = fr(m32["Delta"])
    TM = float(fr(acc13[-1]["Delta"]) - D32)
    move1 = float(fr(acc13[0]["Delta"]) - D32)  # Delta moved by the first accepted h13 step of the tail
    T = float(fr(rec["Delta"]) - D32)
    xm, es = rec["err_xcheck_M"], rec["err_sum"]
    row = dict(D=rec["D_str"], err_xcheck_M=xm, first_pending=first, first_outer=h13[0]["outer"], h13_accepted_steps=len(acc13),
               first_step_move=move1, T_M=TM, T=T, err_sum=es,
               holds=holds(xm, first), rel_dev=abs(xm - abs(first)) / abs(first),
               ctrl_vs_TM_holds=holds(xm, TM), ctrl_x1001_holds=holds(xm * 1.001, first),
               xM_over_TM=xm / TM, xM_over_absT=xm / abs(T), xM_over_err_sum=xm / es, xM_over_move1=xm / abs(move1),
               pending_over_TM=abs(first) / abs(TM), pending_over_move1=abs(first) / abs(move1))
    out[d] = row
json.dump(out, open(sys.argv[1], "w"), indent=1)
print(f"{'D':>10} {'err_xcheck_M':>12} {'first pend':>12} {'rel dev':>8} {'holds':>5} {'ctl TM':>6} {'ctl x1.001':>10} {'T_M':>10} {'move1':>10} {'xM/T_M':>9} {'xM/|T|':>9} {'xM/err_sum':>10} {'xM/move1':>9}")
for d, r in out.items():
    print(f"{r['D']:>10} {r['err_xcheck_M']:12.5e} {r['first_pending']:+12.5e} {r['rel_dev']:8.1e} {str(r['holds']):>5} {str(r['ctrl_vs_TM_holds']):>6} {str(r['ctrl_x1001_holds']):>10} "
          f"{r['T_M']:+10.3e} {r['first_step_move']:+10.3e} {r['xM_over_TM']:9.3g} {r['xM_over_absT']:9.3g} {r['xM_over_err_sum']:10.4f} {r['xM_over_move1']:9.3g}")
bad = [r for r in out.values() if not r["holds"] or r["ctrl_vs_TM_holds"] or r["ctrl_x1001_holds"]]
sys.exit(1 if bad else 0)
