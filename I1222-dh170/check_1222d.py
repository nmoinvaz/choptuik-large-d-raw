#!/usr/bin/env python3
"""#1222 Amendment 4: the GCR's stop on the true residual at D 10000, read from the run folders.

    check_1222d.py --raw=DIR [--at]
    check_1222d.py --selftest

DIR is the I1222-dh170 folder (or a checkout of the raw-data repository that holds it). It holds R_At/ (A's pc, forward
2^-210, the judge on) and R_seqt/ (the stored 17-pc, central 2^-210, the judge on), each with nk.jsonl (product, judge
and solve records) and the steps, and trueres.jsonl, whose records are named At, Atctl (At x 1.001), Seqt, Seqtctl, AtA
(s_At - s_A, A's step stored in R_A/), AtSeqt (s_At - s_seqt), and Atj, Seqtj (the last judged iterate, only when the
solve ended on the product cap, so that its iterate is not the saved step). --at checks R_At alone (R1, its reads, its
control): exit 0, or 1 when a check fails.

Checks, exit 1 when one fails: R1 (R_At's products 1 to 5 equal A's bit for bit in rr, the fifth's dDelta and update, and its first
judge, at product 5, reads rho 1.75210337344705e-22 to 1e-9 relative), R3 (per run, the last judged rho equals trueres'
rho_c140 of the saved step, or of the last judged iterate when the solve ended on the cap, to 1e-6 relative; rho_c130 within 2x
of rho_c140 when that is <= 1e-40; the solve's dDelta equals the step's), C (the control s x 1.001 reads float(1.001) - 1
within 1.001 rho + 1 ulp, Amendment 3b), C3 (all trueres records at one state and one max|F|), I1 (|rho_At - rho_seqt| <=
|J (s_At - s_seqt)|/|F| <= rho_At + rho_seqt, each side to a relative 1e-6) and I2 (the same against the stored s_A, whose
rho_c140 is 1.75210337344705e-22).
Not checks, printed: R2 (R_seqt's product 18 against the sequential record: rr 1.1332235167181973e-32, dDelta
-2.2358705327455252e-26), each run's judges (rr, rho, rr after the replacement, update), the floor, and the outcome per
Amendment 4's table: "reaches" = rho_c140 of the saved step <= 1e-30 and R3 holds.
--selftest runs the rules on planted records; every failing mutation must exit 1 and every shifted dDelta must change the
outcome as written.
"""
import json
import math
import os
import sys
from fractions import Fraction

A_RES = [1.5193463358669716e-4, 1.5056485765498118e-7, 2.7430495499512492e-18, 4.37615157638365e-26, 2.8713633582754983e-32]
A_DD, A_CHANGE, A_RHO = -4.958699869359814e-27, 7.419686202181725e-15, 1.75210337344705e-22
SEQ_DD, SEQ_RES, SEQ_J = -2.2358705327455252e-26, 1.1332235167181973e-32, 18
TARGET = 1e-30
AGREE, SPLIT = 1e-28, 1e-27    # Amendment 4's outcome table


def read_run(d):
    """the product, judge and solve records of nk.jsonl in d (the last solve)"""
    out = dict(product=[], judge=[], solve=None)
    for ln in open(os.path.join(d, "nk.jsonl")):
        r = json.loads(ln)
        if r.get("event") in ("product", "judge"):
            out[r["event"]].append(r)
        elif r.get("event") == "solve":
            out["solve"] = r
    return out


def read_true(f):
    return {r["name"]: r for r in map(json.loads, open(f))}


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(abs(a), abs(b)) + 1e-60


def control(chk, name, rec, r0, what):
    """Amendment 3b: F + f J s = (f - 1) F + f e, so the reading is float(f) - 1 (exact, f the double 1.001) to f rho + 1 ulp"""
    f = rec.get("factor", 1.001)
    rc = rec["rho"]
    c = float(Fraction(f) - 1)
    tol = f * r0 + math.ulp(c)
    chk(name, abs(float(Fraction(rc) - Fraction(c))) <= tol and (r0 > 1e-5 or rc >= 100 * r0),
        f"control {what} x {f}: rho {rc!r} against float({f}) - 1 = {c!r} +- {tol:.2e}, and {rc / r0:.3g} x rho")


def ident(chk, name, ra, rb, j, what):
    lo, hi = abs(ra - rb), ra + rb
    chk(name, lo * (1 - 1e-6) <= j <= hi * (1 + 1e-6), f"{what} {j:.4e} within [{lo:.4e}, {hi:.4e}]")


def run_checks(chk, out, name, key, run, t):
    """R3 and the readings of one run (name R_At or R_seqt, key At or Seqt in the trueres records); returns (reaches, dDelta)"""
    sv, js = run["solve"], run["judge"]
    ended = sv.get("true_converged") or sv.get("true_stalled")
    rec = t.get(key if ended else key + "j")
    if not js or rec is None:
        chk(f"R3 {name}", False, f"no judge records ({len(js)}) or no trueres record for the judged iterate")
        return False, sv["dDelta"]
    last = js[-1]["rho"]
    ok = close(rec["rho"], last)
    r130 = t[key].get("rho_c130")
    if rec["rho"] <= 1e-40:
        ok = ok and r130 is not None and 0.5 <= r130 / rec["rho"] <= 2
    if ended:
        ok = ok and rec["dDelta"] == sv["dDelta"]
    chk(f"R3 {name}", ok, f"last judged rho {last:.6e}, trueres rho_c140 {rec['rho']:.6e} of "
        f"{'the saved step' if ended else 'the last judged iterate (the solve ended on the cap)'}, rho_c130 {r130}, "
        f"dDelta solve {sv['dDelta']!r} step {rec['dDelta']!r}")
    out.append(f"  {name}: {sv['products']} products, {len(js)} judges, true_converged {bool(sv.get('true_converged'))}, "
               f"true_stalled {bool(sv.get('true_stalled'))}, capped {bool(sv.get('products', 0) >= 25 and not ended)}; "
               f"rr {sv['res']!r}, dDelta {sv['dDelta']!r}")
    for k, r in enumerate(js):
        out.append(f"      judge {k}: product {r['j']}, rr {r['rr']:.3e}, rho {r['rho']:.3e}, dDelta {r['dDelta']!r}"
                   + (f"; after the replacement rr {r['rr_after']:.3e}, update {r['dx']:.3e}, dDelta {r['dDelta_after']!r}"
                      if "rr_after" in r else "; no replacement") + f", {r['t']} s")
    reach = bool(t[key]["rho"] <= TARGET and ok)
    return reach, sv["dDelta"]


def outcome(rt, rs, dt, ds):
    """Amendment 4's table: (reading, next)"""
    if rt and rs:
        d = abs(dt - ds)
        if d <= AGREE:
            return f"both reach, |dDelta_At - dDelta_seqt| {d:.3e} <= 1e-28: the converged pending dDelta", "report"
        if d >= SPLIT:
            return f"both reach, difference {d:.3e} >= 1e-27: the released block is near-singular (cause 2)", "report"
        return f"both reach, difference {d:.3e} in (1e-28, 1e-27): not decided", "report, stop for t5"
    if not rt and not rs:
        return "neither reaches: the floor and why", "report"
    return f"one reaches ({'At' if rt else 'seqt'}): the numbers for each, no agreement claim", "report, stop for t5"


def judge(runs, t, only_at=False):
    """(rows printed, failed checks, outcome) from the run records ({'At': ..., 'Seqt': ...}) and trueres records"""
    out, bad = [], []

    def chk(name, ok, text):
        out.append(f"  {name} {'PASS' if ok else 'FAIL'}: {text}")
        if not ok:
            bad.append(name)
    at = runs["At"]
    pr = at["product"][:5]
    chk("R1", [p["res"] for p in pr] == A_RES and len(pr) == 5 and pr[4]["dDelta"] == A_DD and pr[4]["change"] == A_CHANGE
        and bool(at["judge"]) and at["judge"][0]["j"] == 5 and close(at["judge"][0]["rho"], A_RHO, 1e-9),
        f"products 1-5 rr {[p['res'] for p in pr]!r}, dDelta {pr[4]['dDelta'] if len(pr) == 5 else None!r}, first judge at product "
        f"{at['judge'][0]['j'] if at['judge'] else None} reads {at['judge'][0]['rho'] if at['judge'] else None!r} (A: {A_RHO!r})")
    recs = list(t.values())
    chk("C3", len({x["state"] for x in recs}) == 1 and len({x["maxF"] for x in recs}) == 1,
        f"{len(recs)} records, {len({x['state'] for x in recs})} state(s), {len({x['maxF'] for x in recs})} max|F|")
    rt, dt = run_checks(chk, out, "R_At", "At", at, t)
    if "Atctl" in t and "At" in t:
        control(chk, "C1", t["Atctl"], t["At"]["rho"], "s_At")
    else:
        chk("C1", False, "no control record Atctl")
    if only_at:
        return out, bad, None
    sq = runs["Seqt"]
    rs, ds = run_checks(chk, out, "R_seqt", "Seqt", sq, t)
    if "Seqtctl" in t and "Seqt" in t:
        control(chk, "C2", t["Seqtctl"], t["Seqt"]["rho"], "s_seqt")
    else:
        chk("C2", False, "no control record Seqtctl")
    for nm, ck, ra, rb, what in (("AtSeqt", "I1", t["At"]["rho"], t["Seqt"]["rho"], "|J (s_At - s_seqt)|/|F|"),
                                 ("AtA", "I2", t["At"]["rho"], A_RHO, "|J (s_At - s_A)|/|F|")):
        if nm in t:
            ident(chk, ck, ra, rb, t[nm]["jf"], what)
        else:
            chk(ck, False, f"no record {nm}")
    s18 = [p for p in sq["product"] if p["j"] == SEQ_J]
    out.append(f"  R2 (not a check): R_seqt product {SEQ_J} " + (f"rr {s18[0]['res']!r} (record {SEQ_RES!r}), dDelta {s18[0]['dDelta']!r} "
               f"(record {SEQ_DD!r}), difference {s18[0]['dDelta'] - SEQ_DD:+.3e}" if s18 else "not reached"))
    return out, bad, outcome(rt, rs, dt, ds) + (dt, ds)


def run(d, only_at=False):
    runs = {"At": read_run(os.path.join(d, "R_At"))}
    if not only_at:
        runs["Seqt"] = read_run(os.path.join(d, "R_seqt"))
    out, bad, oc = judge(runs, read_true(os.path.join(d, "trueres.jsonl")), only_at)
    print("\n".join(out))
    if oc:
        print(f"outcome: {oc[0]}; next: {oc[1]}; dDelta At {oc[2]!r}, seqt {oc[3]!r}")
    print(f"check {'FAIL ' + ' '.join(bad) if bad else 'PASS'}")
    return 1 if bad else 0


CTL = float(Fraction(1.001) - 1)


def planted(rho_t=3e-31, rho_s=5e-31, dd_t=-2.0e-26, dd_s=-2.0e-26 + 3e-29, mut="none"):
    """records of a planted pair that both reach the target; mut changes one thing"""
    def mk(res, dd, rho):
        pr = [dict(event="product", j=i + 1, res=r, dDelta=dd, change=A_CHANGE) for i, r in enumerate(res)]
        return dict(product=pr, judge=[dict(j=len(res), rr=res[-1], rho=rho, dDelta=dd, rr_after=1e-33, dx=1e-9, dDelta_after=dd,
                                            t=1.0)], solve=dict(products=len(res), res=res[-1], dDelta=dd, true_converged=True))
    at = mk(list(A_RES), dd_t, rho_t)
    at["product"][4].update(dDelta=A_DD)
    at["judge"][0]["rho"] = A_RHO
    at["product"] += [dict(event="product", j=6, res=1e-33, dDelta=dd_t, change=1e-14)]
    at["judge"].append(dict(j=6, rr=1e-33, rho=rho_t, dDelta=dd_t, t=1.0))
    at["solve"].update(products=6, dDelta=dd_t)
    sq = mk([1e-3] * 17 + [SEQ_RES, 1e-33], dd_s, rho_s)
    sq["product"][17].update(dDelta=SEQ_DD)
    base = dict(state="abc", maxF=7.6e-56)
    t = dict(At=dict(base, rho=rho_t, rho_c130=rho_t * 1.1, dDelta=dd_t), Atctl=dict(base, rho=CTL + rho_t),
             Seqt=dict(base, rho=rho_s, rho_c130=rho_s * 1.1, dDelta=dd_s), Seqtctl=dict(base, rho=CTL - rho_s),
             AtSeqt=dict(base, jf=rho_t + rho_s * 0.4), AtA=dict(base, jf=A_RHO * (1 - 1e-9)))
    if mut == "rr":
        at["product"][2]["res"] = math.nextafter(at["product"][2]["res"], 1.0)
    if mut == "r1rho":
        at["judge"][0]["rho"] = A_RHO * 1.001
    if mut == "judgerho":
        at["judge"][-1]["rho"] = rho_t * 1.001
    if mut == "ctl1e3":
        t["Atctl"]["rho"] = 1e-3
    if mut == "ctl":
        t["Seqtctl"]["rho"] = 2.0
    if mut == "state":
        t["Seqt"]["state"] = "def"
    if mut == "ident":
        t["AtSeqt"]["jf"] = (rho_t + rho_s) * 10
    if mut == "identA":
        t["AtA"]["jf"] = 1e-30
    if mut == "dd":
        t["At"]["dDelta"] = dd_t * (1 + 1e-9)
    if mut == "c130":
        t["Seqt"]["rho_c130"] = rho_s * 5
        t["Seqt"]["rho"] = 1e-45
        sq["judge"][-1]["rho"] = 1e-45
    return dict(At=at, Seqt=sq), t


def selftest():
    ok = True

    def expect(name, want_fail, want_text=None, **kw):
        nonlocal ok
        runs, t = planted(**kw)
        out, bad, oc = judge(runs, t)
        good = (bool(bad) == want_fail) and (want_text is None or (oc is not None and want_text in oc[0]))
        ok = ok and good
        print(f"  {name}: failed {bad}, outcome '{oc[0] if oc else None}' {'OK' if good else 'WRONG'}")
    expect("agree (difference 3e-29)", False, "converged pending dDelta")
    expect("mut rr (a product's rr differs from A's)", True, mut="rr")
    expect("mut r1rho (first judge off by 1e-3)", True, mut="r1rho")
    expect("mut judgerho (a judged rho off by 1e-3)", True, mut="judgerho")
    expect("mut ctl1e3 (the control reads the decimal 1e-3)", True, mut="ctl1e3")
    expect("mut ctl (control reads 2)", True, mut="ctl")
    expect("mut state (a record at another state)", True, mut="state")
    expect("mut ident (|J(sAt-sSeqt)| above rho_At + rho_seqt)", True, mut="ident")
    expect("mut identA (|J(sAt-sA)| below |rho_At - rho_A|)", True, mut="identA")
    expect("mut dd (solve dDelta != step dDelta)", True, mut="dd")
    expect("mut c130 (rho_c130 not within 2x of rho_c140)", True, mut="c130")
    expect("dDelta shifted by 5e-28", False, "not decided", dd_s=-2.0e-26 + 5e-28)
    expect("dDelta shifted by 5e-27", False, "near-singular", dd_s=-2.0e-26 + 5e-27)
    expect("neither reaches", False, "neither reaches", rho_t=3e-25, rho_s=5e-25)
    expect("only seqt reaches", False, "one reaches", rho_t=3e-25)
    print(f"selftest {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    raw = next((x.split("=", 1)[1] for x in a if x.startswith("--raw=")), None)
    if raw is None:
        sys.exit(__doc__)
    sub = os.path.join(raw, "I1222-dh170")
    sys.exit(run(sub if os.path.isdir(sub) else raw, only_at="--at" in a))
