"""#1111 stage 2 on dh170 (k_c 127, D 23.0, R0): reads the records and the log of `ell_orth.py root` against t5's bars.

usage: results_s2.py read ROOT.jsonl ROOT.log [--det=0.0455917]
           the table of every root record (floor x lambda_ref), the interpolation check of the log (bar 1: <= 1e-12 at every block),
           the roots at floor 3e-5 for lambda_ref lo and hi beside the floor-0 root and the refined det M root (bar 2), rho_at_cut
           and rho_next at floor 3e-5 and their ratio (bar 3, t5's correction of 18:09 UTC: a clean gap is rho_next / rho_at_cut >= 100 with the floor
           between them; k_c 55: ratio 710), the floors giving nosign (bar 4).
           exit 0 bars 1 to 3 met; 3 the interpolation misses its bar or the job refused; 4 a root at floor 3e-5 did not reach tol;
           5 the root is read but floor 3e-5 does not sit in a clean gap (reported as a finding, not fixed); 2 no records
       results_s2.py selftest [--mutate=gap|interp|floor]     planted cases; exit 0 only if each reads as written"""
import json
import math
import re
import sys

DET_REF = 0.0455917             # R0's refined det M root (t5, #1101 comment 7233671407)
FLOOR = 3e-5                    # the default floor
BAR_INTERP, GAP_RATIO = 1e-12, 100.0
MUTATE = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")


def parse_log(txt):
    """-> dict(refused, interp (list of floats per block or None), nodes)"""
    m = re.search(r"all blocks interpolated from (\d+) nodes .*?per block: ([0-9.e+\- ]+?) \(bar", txt)
    return dict(refused="refused" in txt, interp=[float(v) for v in m.group(2).split()] if m else None, nodes=int(m.group(1)) if m else None)


def table(recs):
    roots = [r for r in recs if r.get("kind") == "root"]
    return sorted(roots, key=lambda r: (str(r["lref"]), -r["floor"]))


def judge(recs, log, det=DET_REF):
    """-> dict(rows, bars (list of (bar, ok, text)), code)"""
    L = parse_log(log)
    rows = table(recs)
    bi = BAR_INTERP * (1e3 if MUTATE == "interp" else 1.0)
    fl = 1e-5 if MUTATE == "floor" else FLOOR
    gr = 1.0 if MUTATE == "gap" else GAP_RATIO
    bars = []
    ok1 = L["interp"] is not None and not L["refused"] and max(L["interp"]) <= bi
    bars.append(("bar 1: the interpolation check <= 1e-12 at every block", ok1,
                 "no check line" if L["interp"] is None else f"{L['nodes']} nodes, max {max(L['interp']):.2e}" + (", the job refused" if L["refused"] else "")))
    code = 0
    if not rows:
        return dict(rows=rows, bars=bars, code=3 if not ok1 else 2, L=L)
    lrefs = sorted({r["lref"] for r in rows})
    at = {r["lref"]: r for r in rows if r["floor"] == fl}
    for lr in lrefs:
        r = at.get(lr)
        if r is None:
            bars.append((f"bar 2: root at floor {fl:g}, lambda_ref {lr!r}", False, "no record"))
            code = max(code, 4)
        elif r["status"] != "tol":
            bars.append((f"bar 2: root at floor {fl:g}, lambda_ref {lr!r}", False, f"status {r['status']}"))
            code = max(code, 4)
        else:
            bars.append((f"bar 2: root at floor {fl:g}, lambda_ref {lr!r}", True, f"{r['root']:.10f} ({r['root'] - det:+.3e} from {det})"))
    both = [at[lr] for lr in lrefs if lr in at and at[lr]["status"] == "tol"]
    if len(both) == 2:
        bars.append(("bar 2: lambda_ref spread at the floor", True, f"{abs(both[0]['root'] - both[1]['root']):.2e}"))
    z = [r for r in rows if r["floor"] == 0]
    for r in z:
        bars.append((f"bar 2: floor 0 (det M's route), lambda_ref {r['lref']!r}", r["status"] == "tol",
                     f"{r['root']:.10f} ({r['root'] - det:+.3e} from {det})" if r["status"] == "tol" else f"status {r['status']} (nosign: reported)"))
    gap_ok = True
    for lr in lrefs:
        r = at.get(lr)
        if r is None or r["rho_at_cut"] is None or r["rho_next"] is None:
            gap_ok = False
            bars.append((f"bar 3: gap at floor {fl:g}, lambda_ref {lr!r}", False, "no cut or no next value"))
            continue
        a, n = r["rho_at_cut"], r["rho_next"]
        ratio = math.inf if a <= 0 else n / a
        c = a < fl < n and ratio >= gr
        gap_ok &= c
        bars.append((f"bar 3: gap at floor {fl:g}, lambda_ref {lr!r}", c,
                     f"rho_at_cut {a:.3e}, rho_next {n:.3e}, ratio {ratio:.3g} (clean: >= {gr:g} with the floor between), {r['n_dropped']} dropped of {r['n_d']} decaying"))
    ns = [r for r in rows if r["status"] == "nosign"]
    bars.append(("bar 4: floors giving nosign", True, ", ".join(f"floor {r['floor']:g} lambda_ref {r['lref']!r}" for r in ns) or "none"))
    if not ok1:
        code = 3
    elif code == 0 and not gap_ok:
        code = 5
    return dict(rows=rows, bars=bars, code=code, L=L)


def show(j, det=DET_REF):
    print("| lambda_ref | floor | status | root | bracket width | evaluations | n_reg | n_d | dropped | rho_at_cut | rho_next | seconds |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    f = lambda v: "-" if v is None else f"{v:.3e}"
    for r in j["rows"]:
        print(f"| {r['lref']!r} | {r['floor']:g} | {r['status']} | {'-' if r['root'] is None else format(r['root'], '.10f')} | {r['width']:.1e} | {r['n_eval']} | "
              f"{r['n_reg']} | {r['n_d']} | {r['n_dropped']} | {f(r['rho_at_cut'])} | {f(r['rho_next'])} | {r['sec_total']} |")
    print()
    for n, ok, t in j["bars"]:
        print(f"- {'PASS' if ok else 'NOTE'}: {n}: {t}")
    print(f"- exit code {j['code']} (0 bars 1 to 3 met, 2 no records, 3 interpolation/refused, 4 a root at the floor not tol, 5 no clean gap)")


def rec(lref, floor, root, status="tol", at=1e-7, nxt=5e-3, dropped=44):
    return dict(kind="root", lref=lref, floor=floor, root=root, status=status, width=1e-10, n_eval=9, n_reg=12, n_d=54, n_dropped=dropped, rho_at_cut=at if dropped else None,
                rho_next=nxt, sec_total=1.0, bracket=None if root is None else [root - 1e-10, root + 1e-10])


def selftest():
    bad = []

    def chk(name, cond):
        print(("pass " if cond else "FAIL ") + name)
        if not cond:
            bad.append(name)
    ok_log = "all blocks interpolated from 11 nodes on [0.019, 0.081] (block 12 rust): at lam 0.04 max |interpolated - direct| / max |direct| per block: 1.0e-15 3.0e-14 2.0e-13 (bar 1e-12)\n"
    lo, hi = 0.019, 0.081
    good = [rec(lo, 3e-5, 0.045), rec(hi, 3e-5, 0.045 + 1e-9), rec(lo, 0, 0.0456), rec(hi, 0, 0.0457), rec(lo, 1e-5, 0.045), rec(lo, 1e-6, 0.044, at=1e-6, nxt=1e-5)]
    j = judge(good, ok_log)
    chk("clean gap, both roots tol, interpolation ok: exit 0", j["code"] == 0)
    nogap = [rec(lo, 3e-5, 0.045, at=1e-5, nxt=5e-4), rec(hi, 3e-5, 0.045, at=1e-5, nxt=5e-4)]
    chk("rho_at_cut 1e-5, rho_next 5e-4 (ratio 50 < 100): exit 5, the root is still read", judge(nogap, ok_log)["code"] == 5)
    nogap2 = [rec(lo, 3e-5, 0.045, at=1e-5, nxt=9.9e-4), rec(hi, 3e-5, 0.045, at=1e-5, nxt=9.9e-4)]
    chk("ratio 99 (< 100): exit 5", judge(nogap2, ok_log)["code"] == 5)
    k55 = [rec(lo, 3e-5, 0.045, at=1.09e-6, nxt=7.73e-4), rec(hi, 3e-5, 0.045, at=1.09e-6, nxt=7.73e-4)]
    chk("the k_c 55 numbers (rho_at_cut 1.09e-6, rho_next 7.73e-4, ratio 710) are a clean gap: exit 0", judge(k55, ok_log)["code"] == 0)
    nobtw = [rec(lo, 3e-5, 0.045, at=4e-5, nxt=0.1), rec(hi, 3e-5, 0.045, at=4e-5, nxt=0.1)]
    chk("ratio 2500 but the floor 3e-5 below rho_at_cut 4e-5 (not between): exit 5", judge(nobtw, ok_log)["code"] == 5)
    nobtw2 = [rec(lo, 3e-5, 0.045, at=1e-7, nxt=2e-5), rec(hi, 3e-5, 0.045, at=1e-7, nxt=2e-5)]
    chk("ratio 200 but rho_next 2e-5 below the floor (not between): exit 5", judge(nobtw2, ok_log)["code"] == 5)
    chk("a root at floor 3e-5 that is nosign: exit 4", judge([rec(lo, 3e-5, None, status="nosign"), rec(hi, 3e-5, 0.045)], ok_log)["code"] == 4)
    bad_log = ok_log.replace("2.0e-13", "5.0e-11")
    chk("interpolation 5e-11 (> 1e-12): exit 3", judge(good, bad_log)["code"] == 3)
    chk("the job refused: exit 3", judge([], "the interpolation misses its bar: refused\n")["code"] == 3)
    chk("no records, no refusal: exit 2 or 3 (no check line)", judge([], "")["code"] in (2, 3))
    j = judge([rec(lo, 3e-5, 0.045), rec(hi, 3e-5, 0.045 + 1e-9), rec(lo, 0, None, status="nosign")], ok_log)
    chk("floor 0 nosign is listed and does not fail the bars", j["code"] == 0 and any("nosign" in t for _, _, t in j["bars"]))
    chk("the spread of the two lambda_ref is reported", any(n.endswith("lambda_ref spread at the floor") and "1.00e-09" in t for n, _, t in judge(good, ok_log)["bars"]))
    print("selftest:", "FAIL " + "; ".join(bad) if bad else "all cases read as written")
    return 1 if bad else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    if args[0] == "selftest":
        sys.exit(selftest())
    if args[0] == "read":
        det = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--det=")), DET_REF)
        recs = [json.loads(l) for l in open(args[1]) if l.strip()] if args[1] != "-" else []
        j = judge(recs, open(args[2]).read(), det)
        show(j, det)
        sys.exit(j["code"])
    sys.exit(__doc__)
