#!/usr/bin/env python3
"""#1222 Amendment 2: the longer joint solve S and its 5-product control K against A and the sequential record.

    check_1222b.py --raw=RAW --settled=DIR_S --control=DIR_K --a=DIR_A [--mutate=none|...]
    check_1222b.py --raw=RAW --selftest

DIR_S, DIR_K and DIR_A hold release_ls.jsonl and nk.jsonl (S and K with one `product` record per product). RAW is a
checkout of the raw-data repository (check_1222.seq_record reads the sequential h23's pending dDelta from it).

Checks, exit 1 when one fails: R0 (S and K: products 1..n in order, the last product's dDelta equals the record's
dDelta_full, and n equals the solve record's products), R1 (S's product 5 equals A's solve in dDelta, |r|/|b| and the
update, bit for bit), R3 (K's product-5 dDelta has A's sign, lies within a factor 3 of A's, and differs from S's settled
value by more than 1e-28). Not checks, printed: whether S settled (five consecutive products with the pending dDelta
before the first and after each in a range under 1e-29), the settled and final values, their differences to A's and the
sequential's, and the class at 1e-28.
--selftest runs the rules on planted sequences; every failing mutation must exit 1, a jitter and a drift must not settle.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_1222 import seq_record  # noqa: E402

WINDOW = 5
RANGE = 1e-29    # t5's "less than 1e-29 over 5 consecutive products"
CLASS = 1e-28    # 170 times below the 1.74e-26 gap, above the 3.5e-29 history gap at C1
FACTOR = 3.0


def settle(vals):
    """(j, value) of the first window of WINDOW consecutive products j-WINDOW+1..j whose pending dDelta, together with the
    value before the first of them (0 before product 1), lies in a range under RANGE; None when there is none"""
    v = [0.0] + list(vals)
    for j in range(WINDOW, len(v)):
        w = v[j - WINDOW:j + 1]
        if all(math.isfinite(x) for x in w) and max(w) - min(w) < RANGE:
            return j, v[j]
    return None


def read_run(d, k0=15):
    prods, solve, rec = [], None, None
    for ln in open(os.path.join(d, "nk.jsonl")):
        r = json.loads(ln)
        if r["event"] == "product":
            prods.append(r)
        if r["event"] == "solve":
            solve = r
    for ln in open(os.path.join(d, "release_ls.jsonl")):
        r = json.loads(ln)
        if r["harm"] == k0 and r["outer"] == 0:
            rec = r
    return dict(products=prods, solve=solve, rec=rec)


def read_a(d):
    for ln in open(os.path.join(d, "nk.jsonl")):
        r = json.loads(ln)
        if r["event"] == "solve":
            return r


def r0(run):
    p = run["products"]
    same = bool(p) and (p[-1]["dDelta"] == run["rec"]["dDelta_full"] or (p[-1]["dDelta"] != p[-1]["dDelta"]
                                                                          and run["rec"]["dDelta_full"] != run["rec"]["dDelta_full"]))
    ok = bool(p) and [x["j"] for x in p] == list(range(1, len(p) + 1)) and same and run["solve"]["products"] == len(p)
    return ok, f"{len(p)} products, last dDelta {p[-1]['dDelta'] if p else float('nan'):.16e} against the record's " \
               f"{run['rec']['dDelta_full']:.16e}, solve record {run['solve']['products']} products"


def judge(S, K, A, seq, mutate="none"):
    S = json.loads(json.dumps(S))
    K = json.loads(json.dumps(K))
    if mutate == "last":
        S["rec"]["dDelta_full"] += 1e-30
    if mutate == "a5":
        S["products"][4]["dDelta"] *= 1 + 2.0 ** -52
    if mutate == "ctlsame":  # S settles at A's value from product 6 and K's product 5 is A's: only the third clause fires
        for x in S["products"][5:]:
            x["dDelta"] = A["dDelta"] + 1e-31 * (x["j"] % 2)
        S["rec"]["dDelta_full"] = S["solve"]["dDelta"] = S["products"][-1]["dDelta"]
        K["products"][-1]["dDelta"] = K["rec"]["dDelta_full"] = A["dDelta"]
    if mutate == "ctlsign":
        K["products"][-1]["dDelta"] = -K["products"][-1]["dDelta"]
        K["rec"]["dDelta_full"] = K["products"][-1]["dDelta"]
    if mutate == "nan":  # a blown-up solve: no window may contain a non-finite value
        for x in S["products"][11:]:
            x["dDelta"] = float("nan")
        S["rec"]["dDelta_full"] = S["solve"]["dDelta"] = float("nan")
    if mutate == "blow":  # the plateau of the plain run, then a blow-up from product 21: the window closed first
        for x in S["products"][20:]:
            x["dDelta"] = seq["dDelta"][23] * 10.0 ** (x["j"] - 20)
        S["rec"]["dDelta_full"] = S["solve"]["dDelta"] = S["products"][-1]["dDelta"]
    if mutate == "jitter":
        for x in S["products"][11:]:
            x["dDelta"] = seq["dDelta"][23] + (3e-29 if x["j"] % 2 else -3e-29)
        S["rec"]["dDelta_full"] = S["products"][-1]["dDelta"]
        S["solve"]["dDelta"] = S["products"][-1]["dDelta"]
    if mutate == "drift":
        for x in S["products"][11:]:
            x["dDelta"] = seq["dDelta"][23] + 4e-30 * x["j"]
        S["rec"]["dDelta_full"] = S["products"][-1]["dDelta"]
        S["solve"]["dDelta"] = S["products"][-1]["dDelta"]
    vals = [x["dDelta"] for x in S["products"]]
    st = settle(vals)
    ref = st[1] if st else vals[-1]
    a5 = A["dDelta"]
    k5 = K["products"][4]["dDelta"] if len(K["products"]) >= 5 else float("nan")
    p5 = S["products"][4]
    ok_s, msg_s = r0(S)
    ok_k, msg_k = r0(K)
    rows = [
        ("R0 S  log complete, last product = the record", ok_s, msg_s),
        ("R0 K  log complete, last product = the record", ok_k and len(K["products"]) == 5, msg_k),
        ("R1 S product 5 = A's solve, bit for bit",
         p5["dDelta"] == a5 and p5["res"] == A["res"] and p5["change"] == A["change"],
         f"dDelta {p5['dDelta']:.16e} against {a5:.16e}, |r|/|b| {p5['res']:.16e} against {A['res']:.16e}, update "
         f"{p5['change']:.16e} against {A['change']:.16e}"),
        ("R3 K fires: sign and factor 3 of A's, not S's settled value",
         k5 * a5 > 0 and 1 / FACTOR <= abs(k5 / a5) <= FACTOR and (abs(k5 - ref) > CLASS or not math.isfinite(ref)),
         f"K product 5 {k5:.6e}, A's {a5:.6e}, ratio {abs(k5 / a5):.3f}, against S's {'settled' if st else 'last'} "
         f"{ref:.6e}: diff {k5 - ref:+.2e}"),
    ]
    for name, ok, msg in rows:
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {msg}")
    s23 = seq["dDelta"][23]
    if st:
        j, v = st
        moved = max(abs(x - v) for x in vals[j:]) if j < len(vals) else 0.0
        turn = next((i + 1 for i, x in enumerate(vals) if i >= j and not abs(x - v) < RANGE), None)  # NaN counts as out
        print(f"info  S SETTLED at product {j}: dDelta {v:.16e}; final (product {len(vals)}) {vals[-1]:.16e}; the final "
              f"value is {'out of the window by %.2e (settled, then moved; first out at product %d, the window closed at %d)' % (moved, turn, j) if turn else 'in the window'}")
    else:
        print(f"info  S NEVER SETTLED in {len(vals)} products; last five {[f'{x:.6e}' for x in vals[-5:]]}")
    print(f"info  S stop: {'stalled' if S['solve'].get('stalled') else 'capped' if S['solve'].get('capped') else 'product limit' if len(vals) >= 60 else 'converged' if S['solve'].get('converged') else 'other'}; "
          f"{ref:.6e} {'settled' if st else 'last'}: minus A's {ref - a5:+.3e}, minus the sequential h23's {ref - s23:+.3e}")
    cls = "the 5-product class" if abs(ref - a5) <= CLASS else "the sequential class" if abs(ref - s23) <= CLASS else "neither"
    print(f"info  class at {CLASS:g}: {cls}")
    if st and (abs(ref - a5) <= CLASS or abs(ref - k5) <= CLASS):
        print("info  S's settled value equals a 5-product one: the gap to the sequential is not GCR truncation")
    return all(ok for _, ok, _ in rows), st


def planted(seq):
    """a synthetic S, K, A: five products to A's, six to the sequential's value, a plateau from product 12"""
    a5, s23 = -4.958699869359814e-27, seq["dDelta"][23]
    v = [-1e-27, -2e-27, -3e-27, -4e-27, a5] + [s23 + (a5 - s23) * 0.5 ** (j - 5) for j in range(6, 12)]
    v += [s23 + 1e-31 * (j % 2) for j in range(12, 26)]
    S = dict(products=[dict(j=j + 1, dDelta=x, res=1e-32 / (j + 1), change=1e-14 / (j + 1), t=190.0 * (j + 1))
                       for j, x in enumerate(v)], solve=dict(products=len(v), converged=False, capped=True),
             rec=dict(dDelta_full=v[-1]))
    A = dict(dDelta=a5, res=S["products"][4]["res"], change=S["products"][4]["change"])
    k = [-2e-27, -4e-27, -6e-27, -8e-27, -1e-26]
    K = dict(products=[dict(j=j + 1, dDelta=x, res=1e-3, change=1e-3, t=1.0) for j, x in enumerate(k)],
             solve=dict(products=5, converged=False), rec=dict(dDelta_full=k[-1]))
    return S, K, A


def main():
    opt = dict(a.lstrip("-").split("=", 1) if "=" in a else (a.lstrip("-"), "1") for a in sys.argv[1:])
    seq = seq_record(os.path.expanduser(opt["raw"]))
    if "selftest" in opt:
        S, K, A = planted(seq)
        want = {"none": (True, 17), "jitter": (True, None), "nan": (True, None), "blow": (True, 17), "drift": (True, None), "last": (False, 17), "a5": (False, 17),
                "ctlsame": (False, 10), "ctlsign": (False, 17)}
        bad = 0
        for m, (ok_w, j_w) in want.items():
            ok, st = judge(S, K, A, seq, m)
            j = st[0] if st else None
            good = ok == ok_w and j == j_w
            print(f"-- mutate {m}: exit {0 if ok else 1}, settled {j}: {'as planned' if good else 'WRONG'}")
            bad += not good
        print("selftest:", "OK (none passes and settles at the planted window, every mutation fires)" if not bad
              else f"{bad} wrong")
        sys.exit(1 if bad else 0)
    S, K, A = read_run(opt["settled"]), read_run(opt["control"]), read_a(opt["a"])
    ok, _ = judge(S, K, A, seq, opt.get("mutate", "none"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
