#!/usr/bin/env python3
"""#1222 Amendment 3: the true residual of the joint solves' steps, read from the run folders.

    check_1222c.py --raw=DIR [--gate | --c0]
    check_1222c.py --selftest

DIR is the I1222-dh170 folder (or a checkout of the raw-data repository that holds it). It holds R_A/ (A again, with
nk.jsonl and step_final.npz's meta in nk.jsonl's solve record), R_seq/ (the stored kfreeze-17 preconditioner, central
jvp; absent when the gate stopped the work), R_Ac/ (A's pc, central jvp, 5 products) and trueres.jsonl, whose records
are named A, Actl (A x 1.001), Seq, Ad (the product of A - Seq), Ac, Acctl (Ac x 1.001), AAc (A - Ac) and AcSeq (Ac - Seq).
--c0 checks only that R_A reproduces A (exit 0, or 12). --gate reads only R_A and the A and Actl records and exits 0 (A at the reported level: run R_seq), 10 (cause 1: run
R_Ac and stop) or 11 (a check failed, or between: stop for t5).

Checks, exit 1 when one fails: C0 (R_A reproduces A bit for bit in dDelta, |r|/|b| and the update), C1 (the control
Actl reads float(1.001) - 1 within 1.001 rho_A + 1 ulp, and at least 100 rho_A when rho_A <= 1e-5; Amendment 3b), C2 (rho of A by the central operator at
2^-130 within a factor 2 of the one at 2^-140), C3 (all records are at one state and one max|F|), C4 (when Seq and Ad
exist: |rho_A - rho_Seq| <= |J (s_A - s_Seq)|/|F| <= rho_A + rho_Seq, each side to a relative 1e-6), C5 and C6 (the same
identity for A ~ Ac and Ac ~ Seq), C7 (the control Acctl as C1). Not checks, printed:
each step's class ("at the reported level" rho <= 100 rr, "far above" rho >= 1e4 rr, else "between"), rho_f210 (or c210)
against rr (the recurrence's drift) and against rho (the operator's error), the verdict, and whether R_seq reproduces the
sequential record (dDelta within 1e-31 of -2.2358705327455252e-26, 18 +- 2 products), and R_Ac's reading: its dDelta after
product 5 within 1e-28 of the sequential reference (R_seq's own, else the record's) "the jvp type set the gap", within 1e-28
of A's "the pc did", else "anything else".
--selftest runs the rules on planted records; every failing mutation must exit 1.
"""
import json
import math
import os
import sys
from fractions import Fraction

A_REC = dict(dDelta=-4.958699869359814e-27, res=2.8713633582754983e-32, change=7.419686202181725e-15)
SEQ_REC = dict(dDelta=-2.2358705327455252e-26, res=1.1332235167181973e-32, products=18)
AT, FAR = 100.0, 1e4
NEAR = 1e-28    # Amendment 2's class width


def cls(rho, rr):
    return "at the reported level" if rho <= AT * rr else "far above" if rho >= FAR * rr else "between"


def read_solve(d):
    s = None
    for ln in open(os.path.join(d, "nk.jsonl")):
        r = json.loads(ln)
        if r.get("event") == "solve":
            s = r
    return s


def read_true(f):
    recs = {}
    for ln in open(f):
        r = json.loads(ln)
        recs[r["name"]] = r
    return recs


def ident(chk, name, ra, rb, j, what):
    lo, hi = abs(ra - rb), ra + rb
    chk(name, lo * (1 - 1e-6) <= j <= hi * (1 + 1e-6), f"{what} {j:.4e} within [{lo:.4e}, {hi:.4e}]")


def control(chk, name, rec, r0, what):
    """Amendment 3b: F + f J s = (f - 1) F + f e, so the reading is float(f) - 1 (exact, f the double 1.001) to
    f rho + 1 ulp; centred on the decimal 1e-3 it failed the first real run (1.1e-16 off) and a control reading 1e-3
    now fails"""
    f = rec.get("factor", 1.001)
    rc = rec["rho"]
    c = float(Fraction(f) - 1)
    tol = f * r0 + math.ulp(c)
    chk(name, abs(float(Fraction(rc) - Fraction(c))) <= tol and (r0 > 1e-5 or rc >= 100 * r0),
        f"control {what} x {f}: rho {rc!r} against float({f}) - 1 = {c!r} +- {tol:.2e} (1 ulp {math.ulp(c):.2e}), "
        f"and {rc / r0:.3g} x rho")


def ac_reading(d, ref):
    return ("the jvp type set the gap" if abs(d - ref) <= NEAR else
            "the pc did" if abs(d - A_REC["dDelta"]) <= NEAR else "anything else")


def judge(solve_a, solve_s, t, solve_c=None):
    """(rows printed, list of failed checks, verdict) from the A solve record, the R_seq and R_Ac solve records (or None)
    and the trueres records by name"""
    out, bad = [], []

    def chk(name, ok, text):
        out.append(f"  {name} {'PASS' if ok else 'FAIL'}: {text}")
        if not ok:
            bad.append(name)
    a = t["A"]
    ra = a["rho"]
    chk("C0", all(solve_a.get(k) == v for k, v in A_REC.items()),
        "R_A equals A bit for bit: " + ", ".join(f"{k} {solve_a.get(k)!r}" for k in A_REC))
    ctl = t.get("Actl")
    if ctl is None:
        chk("C1", False, "no control record Actl")
    else:
        control(chk, "C1", ctl, ra, "s_A")
    r130 = a.get("rho_c130")
    chk("C2", r130 is not None and 0.5 <= r130 / ra <= 2, f"rho at 2^-130 {r130} against 2^-140 {ra:.3e}")
    recs = [x for x in t.values()]
    chk("C3", len({x["state"] for x in recs}) == 1 and len({x["maxF"] for x in recs}) == 1,
        f"{len(recs)} records, {len({x['state'] for x in recs})} state(s), {len({x['maxF'] for x in recs})} max|F|")
    verdict_cls = {"A": cls(ra, solve_a["res"])}
    out.append(f"  A: rho {ra:.3e}, rr {solve_a['res']:.3e}, {verdict_cls['A']}; rho_f210 {a.get('rho_f210', float('nan')):.3e} "
               f"(drift x{a.get('rho_f210', float('nan')) / solve_a['res']:.3g} of rr; operator x"
               f"{ra / a.get('rho_f210', float('nan')):.3g} of rho_f210)")
    if solve_s is not None and "Seq" in t:
        s = t["Seq"]
        rs = s["rho"]
        verdict_cls["Seq"] = cls(rs, solve_s["res"])
        out.append(f"  Seq: rho {rs:.3e}, rr {solve_s['res']:.3e}, {verdict_cls['Seq']}; rho_c210 "
                   f"{s.get('rho_c210', float('nan')):.3e} (drift x{s.get('rho_c210', float('nan')) / solve_s['res']:.3g} of rr; "
                   f"operator x{rs / s.get('rho_c210', float('nan')):.3g} of rho_c210)")
        ad = t.get("Ad")
        if ad is None:
            chk("C4", False, "no difference record Ad")
        else:
            ident(chk, "C4", ra, rs, ad["jf"], "|J (s_A - s_Seq)|/|F|")
        rep = (abs(solve_s["dDelta"] - SEQ_REC["dDelta"]) <= 1e-31 and abs(solve_s["products"] - SEQ_REC["products"]) <= 2)
        out.append(f"  R_seq {'reproduces' if rep else 'does not reproduce'} the sequential record: dDelta {solve_s['dDelta']!r} "
                   f"at {solve_s['products']} products, res {solve_s['res']!r}")
    if solve_c is not None and "Ac" in t:
        c = t["Ac"]
        rcc = c["rho"]
        verdict_cls["Ac"] = cls(rcc, solve_c["res"])
        out.append(f"  Ac: rho {rcc:.3e}, rr {solve_c['res']:.3e}, {verdict_cls['Ac']}; rho_c210 {c.get('rho_c210', float('nan')):.3e} "
                   f"(drift x{c.get('rho_c210', float('nan')) / solve_c['res']:.3g} of rr; operator x"
                   f"{rcc / c.get('rho_c210', float('nan')):.3g} of rho_c210)"
                   + ("" if solve_c["res"] <= 1e-26 else "; rr at product 5 is above 1e-26 (not at the floor)"))
        for nm, ck, ra_, rb_, what in (("AAc", "C5", ra, rcc, "|J (s_A - s_Ac)|/|F|"),
                                      ("AcSeq", "C6", rcc, t["Seq"]["rho"] if "Seq" in t else None, "|J (s_Ac - s_Seq)|/|F|")):
            if nm in t and rb_ is not None:
                ident(chk, ck, ra_, rb_, t[nm]["jf"], what)
        if "Acctl" in t:
            control(chk, "C7", t["Acctl"], rcc, "s_Ac")
        ref = solve_s["dDelta"] if solve_s is not None else SEQ_REC["dDelta"]
        out.append(f"  R_Ac dDelta {solve_c['dDelta']!r}: {ac_reading(solve_c['dDelta'], ref)} (to the reference {solve_c['dDelta'] - ref:+.3e}, "
                   f"to A's {solve_c['dDelta'] - A_REC['dDelta']:+.3e})")
    if "far above" in verdict_cls.values():
        verdict = "cause 1 (a step far above its reported residual): report and stop, (b) not needed"
    elif set(verdict_cls.values()) == {"at the reported level"} and "Seq" in verdict_cls:
        verdict = "cause 2 (all steps at the reported level)"
    elif "Seq" not in verdict_cls and verdict_cls["A"] == "at the reported level":
        verdict = "A at the reported level; R_seq still to run"
    else:
        verdict = "neither (between): report the numbers and stop for t5"
    return out, bad, verdict


def run(d, gate=False):
    sa = read_solve(os.path.join(d, "R_A"))
    sub = lambda n: read_solve(os.path.join(d, n)) if not gate and os.path.isdir(os.path.join(d, n)) else None
    ss, sc = sub("R_seq"), sub("R_Ac")
    t = read_true(os.path.join(d, "trueres.jsonl"))
    out, bad, verdict = judge(sa, ss, t, sc)
    print("\n".join(out))
    print(f"verdict: {verdict}")
    print(f"check {'FAIL ' + ' '.join(bad) if bad else 'PASS'}")
    if gate:
        code = 11 if bad else 10 if verdict.startswith("cause 1") else 0 if verdict.startswith("A at the reported level") else 11
        print(f"GATE {code}")
        return code
    return 1 if bad else 0


CTL_C = float(Fraction(1.001) - 1)


def planted(kind, mut="none"):
    """records of a planted run: kind cause1 (rho 3e-25), cause2 (1e-31), between (5e-29); R_Ac's dDelta near the
    sequential reference unless mut is acpc (near A's) or acelse"""
    rho = dict(cause1=3e-25, cause2=1e-31, between=5e-29)[kind]
    sa = dict(A_REC, products=5)
    ss = dict(SEQ_REC, products=18)
    sc = dict(res=1.0e-32, products=5, dDelta=SEQ_REC["dDelta"] + 3e-30)
    if mut == "acpc":
        sc["dDelta"] = A_REC["dDelta"] - 2e-30
    if mut == "acelse":
        sc["dDelta"] = -1.0e-26
    if mut == "rr":
        sa["res"] = math.nextafter(sa["res"], 1.0)
    base = dict(state="abc", maxF=7.6e-56)
    t = dict(A=dict(base, rho=rho, rho_c130=rho * 1.1, rho_f210=rho * 3, jf=1.0),
             Actl=dict(base, rho=CTL_C + rho),
             Seq=dict(base, rho=rho, rho_c210=rho, jf=1.0),
             Ad=dict(base, jf=rho * 1.5),
             Ac=dict(base, rho=rho, rho_c210=rho),
             AAc=dict(base, jf=rho * 1.2), AcSeq=dict(base, jf=rho * 1.5),
             Acctl=dict(base, rho=CTL_C - rho * 0.5))
    if mut == "ctl":
        t["Actl"]["rho"] = 2.0
    if mut == "ctl1e3":  # the first real run's failure: a control that reads the decimal 1e-3
        t["Actl"]["rho"] = 1e-3
    if mut == "ctl3ulp":
        t["Actl"]["rho"] = CTL_C + 3 * math.ulp(CTL_C)
    if mut == "ctlAc1e3":
        t["Acctl"]["rho"] = 1e-3
    if mut == "ident":
        t["Ad"]["jf"] = rho * 10
    if mut == "state":
        t["Seq"]["state"] = "def"
    if mut == "op":
        t["A"]["rho_c130"] = rho * 5
    if mut == "identAc":
        t["AAc"]["jf"] = rho * 10
    if mut == "ctlAc":
        t["Acctl"]["rho"] = 1.0e-1
    return sa, ss, t, sc


def selftest():
    ok = True

    def expect(name, kind, mut, want_fail, want_text=None, want_ac=None):
        nonlocal ok
        sa, ss, t, sc = planted(kind, mut)
        out, bad, verdict = judge(sa, ss, t, sc)
        good = (bool(bad) == want_fail) and (want_text is None or want_text in verdict)
        good = good and (want_ac is None or any(want_ac in x for x in out))
        ok = ok and good
        print(f"  {name}: failed {bad}, verdict '{verdict}' {'OK' if good else 'WRONG'}")
    expect("cause1", "cause1", "none", False, "cause 1", "the jvp type set the gap")
    expect("cause2", "cause2", "none", False, "cause 2", "the jvp type set the gap")
    expect("between", "between", "none", False, "neither")
    expect("R_Ac near A's value", "cause2", "acpc", False, None, "the pc did")
    expect("R_Ac a third value", "cause2", "acelse", False, None, "anything else")
    expect("mut rr (R_A differs from A)", "cause2", "rr", True)
    expect("mut ctl (control reads 2)", "cause2", "ctl", True)
    expect("mut ctl1e3 (the control reads the decimal 1e-3)", "cause2", "ctl1e3", True)
    expect("mut ctl3ulp (3 ulps off the centre)", "cause2", "ctl3ulp", True)
    expect("mut ctlAc1e3 (Ac control reads 1e-3)", "cause2", "ctlAc1e3", True)
    expect("mut ident (|J(sA-sS)| above rho_A + rho_S)", "cause2", "ident", True)
    expect("mut state (a record at another state)", "cause2", "state", True)
    expect("mut op (c130 not within 2 of c140)", "cause2", "op", True)
    expect("mut identAc (|J(sA-sAc)| above the bound)", "cause2", "identAc", True)
    expect("mut ctlAc (Ac control off)", "cause2", "ctlAc", True)
    # the first real gate (21:06 UTC 8 Dec): the recorded numbers fail with the control at 1e-3, pass at the double's value
    for ctl, want in ((0.0009999999999998899, False), (1e-3, True)):
        sa, ss, t, sc = planted("cause1")
        t["A"].update(rho=1.75210337344705e-22, rho_c130=1.7521033734470497e-22, rho_f210=2.878623123185233e-22)
        t["Actl"]["rho"] = ctl
        sa["res"] = 2.8713633582754983e-32
        _, bad, verdict = judge(sa, None, {k: t[k] for k in ("A", "Actl")}, None)
        good = (bool(bad) == want) and (want or verdict.startswith("cause 1"))
        ok = ok and good
        print(f"  recorded gate numbers, control {ctl!r}: failed {bad}, verdict '{verdict}' {'OK' if good else 'WRONG'}")
    # the gate: A only
    for kind, want in (("cause2", 0), ("cause1", 10), ("between", 11)):
        sa, ss, t, sc = planted(kind)
        for k in ("Seq", "Ad", "Ac", "AAc", "AcSeq", "Acctl"):
            t.pop(k)
        _, bad, verdict = judge(sa, None, t, None)
        code = 11 if bad else 10 if verdict.startswith("cause 1") else 0 if verdict.startswith("A at the reported level") else 11
        good = code == want
        ok = ok and good
        print(f"  gate {kind}: code {code} (want {want}) {'OK' if good else 'WRONG'}")
    sa, ss, t, sc = planted("cause2", "ctl")
    for k in ("Seq", "Ad", "Ac", "AAc", "AcSeq", "Acctl"):
        t.pop(k)
    _, bad, verdict = judge(sa, None, t, None)
    good = bool(bad)
    ok = ok and good
    print(f"  gate with a failed control: failed {bad} {'OK' if good else 'WRONG'}")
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
    d = sub if os.path.isdir(sub) else raw
    if "--c0" in a:
        sa = read_solve(os.path.join(d, "R_A"))
        same = all(sa.get(k) == v for k, v in A_REC.items())
        print("C0 " + ("PASS" if same else "FAIL") + ": R_A " + ", ".join(f"{k} {sa.get(k)!r}" for k in A_REC))
        sys.exit(0 if same else 12)
    sys.exit(run(d, gate="--gate" in a))
