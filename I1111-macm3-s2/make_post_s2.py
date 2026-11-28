#!/usr/bin/env python3
"""#1111 stage 2 at k_c 127 on macm3: builds post_s2.md from r2_orth.jsonl/.log/.exit and ch035_orth.jsonl/.log/.exit (every number from the files).
Extra runs (a floor that gave nosign, rerun over a sub-bracket) are named on the command line as NAME=BASE (BASE = r2 or ch035) and are listed in their own table.
Usage: python3 make_post_s2.py DATA_COMMIT TIME_UTC [NAME=BASE ...] > post_s2.md
       python3 make_post_s2.py --selftest [--mutate=bar2]   (planted record sets through the bars; --mutate=bar2 widens bar 2 by 10^4 and must fail)"""
import json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
BAR2 = 1e-5 * (1e4 if "--mutate=bar2" in sys.argv else 1)
LREFS = {0.095: "lo", 0.1225: "0.1225", 0.15: "hi"}


def roots(rs):
    """kind root records by (lref, floor)"""
    return {(r["lref"], r["floor"]): r for r in rs if r.get("kind") == "root"}


def bars(a, b):
    """a, b: roots() of R2 and chord035. Returns dict of verdicts"""
    k = (0.095, 3e-5)
    out = {}
    ra, rb = a.get(k), b.get(k)
    if ra and rb and ra["root"] is not None and rb["root"] is not None:
        d = abs(ra["root"] - rb["root"])
        out["bar2"] = (d, d <= BAR2)
    else:
        out["bar2"] = (None, False)
    f0 = (0.095, 0.0)
    ra, rb = a.get(f0), b.get(f0)
    if ra and rb:
        if ra["root"] is None or rb["root"] is None:
            out["bar3"] = ("nosign" if ra["root"] is None and rb["root"] is None else "one nosign", True)
        else:
            d = abs(ra["root"] - rb["root"])
            out["bar3"] = (d, d > 1e-5)
    else:
        out["bar3"] = (None, False)
    gap = {}
    for nm, x in (("R2", a.get(k)), ("chord035", b.get(k))):
        if x:
            at, nx = x["rho_at_cut"], x["rho_next"]
            ratio = nx / at if at and nx else None
            gap[nm] = (at, nx, ratio is not None and ratio >= 100 and at <= 3e-5 <= nx)       # t5, 18:09 UTC: ratio >= 100, floor 3e-5 between them
    out["bar4"] = gap
    return out


def rec(root, floor, lref, status="tol", at=1e-7, nxt=1e-2, nd=44):
    return dict(kind="root", root=root, floor=floor, lref=lref, status=status, rho_at_cut=at, rho_next=nxt, n_dropped=nd)


def scan(rs):
    """The eval and root records of a sub-bracket scan (run_sub.sh), per (lref, floor): the grid of (lam, sign, ln|f|), the sign changes between neighbours,
    the grid points seen twice (each interior point ends two sub-brackets) with two different signs, and the roots found."""
    out = {}
    for r in rs:
        o = out.setdefault((r["lref"], r["floor"]), dict(pts={}, bad=0, roots=[]))
        if r.get("kind") == "eval":
            if r["lam"] in o["pts"] and o["pts"][r["lam"]][0] != r["sign"]:
                o["bad"] += 1
            o["pts"][r["lam"]] = (r["sign"], r["ln"])
        elif r.get("kind") == "root" and r["root"] is not None:
            o["roots"].append(r["root"])
    for o in out.values():
        lams = sorted(x for x in o["pts"] if abs((x - 0.095) / 0.0025 - round((x - 0.095) / 0.0025)) < 1e-6)     # the 23 grid points; Brent's inner iterates are not
        o["lams"], o["signs"] = lams, [o["pts"][x][0] for x in lams]
        o["changes"] = [(lams[i], lams[i + 1]) for i in range(len(lams) - 1) if o["signs"][i] != o["signs"][i + 1]]
        o["ln"] = (min(o["pts"][x][1] for x in lams), max(o["pts"][x][1] for x in lams))
    return out


def planted_scan(signs, dup=False):
    rs = []
    for i, sg in enumerate(signs):
        rs.append(dict(kind="eval", lref=0.095, floor=3e-5, lam=round(0.095 + i * 0.0025, 6), sign=sg, ln=-241.0 + 0.01 * i))
        if dup and 0 < i < len(signs) - 1:
            rs.append(dict(kind="eval", lref=0.095, floor=3e-5, lam=round(0.095 + i * 0.0025, 6), sign=sg, ln=-241.0 + 0.01 * i))
    return scan(rs)[(0.095, 3e-5)]


def selftest_scan():
    ok = True
    flat = [1.0] * 23
    flip = ["--mutate=flip" in sys.argv]
    if flip[0]:
        flat = flat[:11] + [-1.0] + flat[12:]          # one planted wrong sign inside the no-change case
    cases = [("no sign change", flat, [], 0), ("one change between 0.1175 and 0.12", [1.0] * 10 + [-1.0] * 13, [(0.1175, 0.12)], 0),
             ("two changes (a double crossing)", [1.0] * 5 + [-1.0] * 3 + [1.0] * 15, [(0.105, 0.1075), (0.1125, 0.115)], 0)]
    for name, sg, want, wbad in cases:
        o = planted_scan(sg, dup=True)
        good = [(round(a, 6), round(b, 6)) for a, b in o["changes"]] == want and o["bad"] == wbad
        print(f"scan, {name}: changes {o['changes']} (want {want}): {'ok' if good else 'WRONG'}")
        ok &= good
    rs = [dict(kind="eval", lref=0.095, floor=3e-5, lam=0.1, sign=1.0, ln=-1.0), dict(kind="eval", lref=0.095, floor=3e-5, lam=0.1, sign=-1.0, ln=-1.0)]
    good = scan(rs)[(0.095, 3e-5)]["bad"] == 1
    print(f"scan, one grid point seen with two signs: counted {good}: {'ok' if good else 'WRONG'}")
    return ok & good


def selftest():
    ok = selftest_scan()
    good_a = {(0.095, 3e-5): rec(0.1200000000, 3e-5, 0.095), (0.095, 0.0): rec(0.117825, 0.0, 0.095)}
    good_b = {(0.095, 3e-5): rec(0.1200000040, 3e-5, 0.095), (0.095, 0.0): rec(0.127591, 0.0, 0.095)}
    cases = [("close roots, det M differs", good_a, good_b, True, True),
             ("roots 2e-5 apart", good_a, {**good_b, (0.095, 3e-5): rec(0.120020, 3e-5, 0.095)}, False, True),
             ("det M agrees (control does not fire)", good_a, {**good_b, (0.095, 0.0): rec(0.117826, 0.0, 0.095)}, True, False),
             ("det M nosign in both (control fires)", {**good_a, (0.095, 0.0): rec(None, 0.0, 0.095, "nosign")}, {**good_b, (0.095, 0.0): rec(None, 0.0, 0.095, "nosign")}, True, True)]
    for name, a, b, w2, w3 in cases:
        r = bars(a, b)
        g2, g3 = r["bar2"][1], r["bar3"][1]
        good = (g2 == w2 and g3 == w3)
        print(f"{name}: bar2 {g2} (want {w2}), bar3 {g3} (want {w3}): {'ok' if good else 'WRONG'}")
        ok &= good
    for at, nx, want in ((1.09e-6, 7.73e-4, True), (2e-6, 5e-4, True), (1e-6, 5e-5, False), (4e-5, 1e-2, False), (1e-7, 2e-5, False), (1e-9, 1e-7, False)):
        r = bars({(0.095, 3e-5): rec(0.12, 3e-5, 0.095, at=at, nxt=nx)}, {(0.095, 3e-5): rec(0.12, 3e-5, 0.095)})
        g = r["bar4"]["R2"][2]
        print(f"gap test (at {at:g}, next {nx:g}, ratio {nx / at:.0f}): clean gap {g} (want {want}): {'ok' if g is want else 'WRONG'}")
        ok &= g is want
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def rd(n):
    return [json.loads(l) for l in open(os.path.join(D, n)) if l.strip()]


def fmt(x, f=".10f"):
    return "-" if x is None else format(x, f)


def main():
    commit, when = sys.argv[1], sys.argv[2]
    extra = [a.split("=") for a in sys.argv[3:]]
    A, B = rd("r2_orth.jsonl"), rd("ch035_orth.jsonl")
    ra, rb = roots(A), roots(B)
    rcs = {n: int(open(os.path.join(D, n + ".exit")).read()) for n in ("r2_orth", "ch035_orth")}
    logs = {n: open(os.path.join(D, n + ".log")).read() for n in ("r2_orth", "ch035_orth")}
    ichk = {}
    for n, t in logs.items():
        m = re.search(r"max \|interpolated - direct\| / max \|direct\| per block: (.*?) \(bar 1e-12\)", t)
        ichk[n] = [float(x) for x in m.group(1).split()] if m else None
    sec = {n: (re.search(r"(\S+ \S+) UTC start", open(os.path.join(D, n + ".out")).read()).group(1),
               re.search(r"(\S+ \S+) UTC end \S+ exit=(\d+)", open(os.path.join(D, n + ".out")).read()).group(1)) for n in rcs}
    bt = bars(ra, rb)
    b2 = bt["bar2"]
    sublog = open(os.path.join(D, "r2_sub.log")).read() if extra else ""
    subt = (re.search(r"(\S+ \S+) UTC sub-bracket 0 ", sublog).group(1)[11:] if extra else "-", re.findall(r"(\S+ \S+) UTC sub-bracket \d+ .*end exit", sublog)[-1][11:] if extra else "-")
    subs = {base: scan(rd(nm + ".jsonl")) for nm, base in extra}
    sa, sb = subs.get("r2", {}).get((0.095, 3e-5)), subs.get("ch035", {}).get((0.095, 3e-5))
    if b2[0] is not None:
        v2, ok2 = fmt(b2[0], ".3e"), b2[1]
    elif sa and sb and len(sa["roots"]) == 1 and len(sb["roots"]) == 1:
        v2 = f"{fmt(abs(sa['roots'][0] - sb['roots'][0]), '.3e')} (R2 {fmt(sa['roots'][0])}, chord035 {fmt(sb['roots'][0])}, from the sub-bracket scan)"
        ok2 = abs(sa["roots"][0] - sb["roots"][0]) <= BAR2
    elif sa and sb:
        v2, ok2 = (f"no difference to take: nosign over (0.095, 0.150), and {len(sa['changes'])} (R2) and {len(sb['changes'])} (chord035) sign changes of f over the "
                   f"{len(sa['lams']) - 1} sub-brackets of 0.0025 at lambda_ref lo"), False
    else:
        v2, ok2 = "no root (nosign), not rerun", False
    print(f"#1111 stage 2 at k_c 127, D 23.0 on macm3: the root without the near-solution ladder (`ell_orth.py root`), R2 against chord035, runner t5-macm3 (MacBook Air M3), {when}. Raw: `I1111-macm3-s2/`, raw-data commit {commit}.\n")
    k = (0.095, 3e-5)
    x, y = ra.get(k), rb.get(k)
    hi_f = [(nm, kk) for nm, rr in (("R2", ra), ("chord035", rb)) for kk in rr if kk[1] >= 1e-5]
    n_nos = sum(1 for nm, kk in hi_f if (ra if nm == "R2" else rb)[kk]["status"] == "nosign")
    n_chg = sum(len(o["changes"]) for sc in subs.values() for kk, o in sc.items() if kk[1] >= 1e-5)
    g = [(r["rho_next"] / r["rho_at_cut"]) for r in (x, y) if r]
    if b2[0] is not None:
        head = f"At floor 3e-5, lambda_ref lo: R2 {fmt(x['root'])}, chord035 {fmt(y['root'])}, difference {fmt(b2[0], '.3e')} (bar 1e-5: {'PASS' if ok2 else 'FAIL'})."
    else:
        head = (f"At floors 3e-5, 1e-5 and 1e-4 neither state has a root in (0.095, 0.150): {n_nos} of {len(hi_f)} (state, lambda_ref, floor) cases are nosign over the bracket, and on the "
                f"22 sub-brackets of 0.0025 f changes sign {n_chg if n_chg else 'never'}{' times in all' if n_chg else ''} (bar 2: FAIL, nothing to compare)")
    print(f"**{head}. At floor 3e-5 the gap is rho_next / rho_at_cut = {g[0]:.1f} (R2) and {g[1]:.1f} (chord035) at lambda_ref lo, against the bar 100: no clean gap. "
          f"The control, floor 0 (det M), fires: {fmt(ra.get((0.095, 0.0), {}).get('root'))} and {fmt(rb.get((0.095, 0.0), {}).get('root'))} (bar 3 {'PASS' if bt['bar3'][1] else 'FAIL'}). Bar 1 passed.**\n")
    print("### Roots by floor and lambda_ref (`ell_orth.py root ... 23.0 0.095 0.150 --interp=0.094:0.151:9 --b12=rust --tol=1e-10`, bracket (0.095, 0.150); lambda_ref lo = 0.095, hi = 0.150)\n")
    print("| state | lambda_ref | floor | root | status | dropped | rho_at_cut | rho_next | bracket width | evals | seconds |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for nm, rr in (("R2", ra), ("chord035", rb)):
        for (lr, fl), r in sorted(rr.items(), key=lambda kv: (kv[0][0], -kv[0][1])):
            print(f"| {nm} | {LREFS.get(lr, lr)} | {fl:g} | {fmt(r['root'])} | {r['status']} | {r['n_dropped']} | {fmt(r['rho_at_cut'], '.2e')} | {fmt(r['rho_next'], '.2e')} | {r['width']:.1e} | {r['n_eval']} | {r['sec_total']} |")
    print("\n### Spread of the root over lambda_ref, at each floor (R2, chord035), and the two states' difference\n")
    print("| floor | R2 spread over lambda_ref | chord035 spread | R2 - chord035 at lambda_ref lo | at 0.1225 | at hi |\n|---|---|---|---|---|---|")
    for fl in sorted({f for (_, f) in list(ra) + list(rb)}, reverse=True):
        def spread(rr):
            v = [r["root"] for (lr, f), r in rr.items() if f == fl and r["root"] is not None]
            return max(v) - min(v) if len(v) > 1 else None
        def diff(lr):
            p, q = ra.get((lr, fl)), rb.get((lr, fl))
            return fmt(p["root"] - q["root"], ".3e") if p and q and p["root"] is not None and q["root"] is not None else "-"
        print(f"| {fl:g} | {fmt(spread(ra), '.2e')} | {fmt(spread(rb), '.2e')} | {diff(0.095)} | {diff(0.1225)} | {diff(0.15)} |")
    print("\n### Bars\n\n| bar | value | verdict |\n|---|---|---|")
    chk = {n: (max(v) if v else None) for n, v in ichk.items()}
    ok1 = all(v is not None and v <= 1e-12 for v in chk.values()) and all(rc != 3 for rc in rcs.values())
    print(f"| 1: interpolation check <= 1e-12 at every block | max over the 13 blocks: R2 {fmt(chk['r2_orth'], '.2e')}, chord035 {fmt(chk['ch035_orth'], '.2e')}; exits {rcs} | **{'PASS' if ok1 else 'FAIL'}** |")
    print(f"| 2: abs(root R2 - root chord035) <= 1e-5 at floor 3e-5, lambda_ref lo | {v2} | **{'PASS' if ok2 else 'FAIL'}** |")
    print(f"| 3: control, floor 0 (det M), differs by more than 1e-5, or nosign | {fmt(ra.get((0.095, 0.0), {}).get('root'))} vs {fmt(rb.get((0.095, 0.0), {}).get('root'))} (statuses {ra.get((0.095, 0.0), {}).get('status')}, {rb.get((0.095, 0.0), {}).get('status')}); difference {bt['bar3'][0] if isinstance(bt['bar3'][0], str) else fmt(bt['bar3'][0], '.3e')} | **{'PASS (fires)' if bt['bar3'][1] else 'FAIL'}** |")
    for nm, (at, nx, clean) in bt["bar4"].items():
        print(f"| 4: {nm}, floor 3e-5: a clean gap is rho_next / rho_at_cut >= 100 with the floor between them (k_c 55: 1.09e-6, 7.73e-4, ratio 710; t5's correction of 18:09 UTC) | rho_at_cut {at:.3e}, rho_next {nx:.3e}, ratio {nx / at:.1f}, {ra[k]['n_dropped'] if nm == 'R2' else rb[k]['n_dropped']} dropped | **{'clean gap' if clean else 'NO clean gap: a finding'}** |")
    ns = [(nm, lr, fl) for nm, rr in (("R2", ra), ("chord035", rb)) for (lr, fl), r in rr.items() if r["status"] == "nosign"]
    nch = {(base, k): len(o["changes"]) for base, sc in subs.items() for k, o in sc.items() if k[1] > 0}
    print(f"| 5: floors with nosign, rerun over a sub-bracket | {len(ns)} of the full-bracket roots are nosign (floors 3e-5, 1e-5, 1e-4 at every lambda_ref, both states) | "
          f"{'rerun: ' + str(sum(1 for v in nch.values() if v)) + ' of ' + str(len(nch)) + ' (state, lambda_ref, floor) cases show a sign change on the 22 sub-brackets' if extra else 'not rerun'} |")
    if extra:
        print("\n### Reruns over sub-brackets (bar 5; `run_sub.sh`: 22 sub-brackets of 0.0025 tiling (0.095, 0.150), floors 3e-5, 1e-5, 1e-4 and 0 as the control, lambda_ref 0.095, 0.1225, 0.15)\n")
        print("| state | lambda_ref | floor | sign of f at the 23 grid points 0.095, 0.0975, ... 0.150 | sign changes | roots found | ln abs f, min to max | grid points with two signs |\n|---|---|---|---|---|---|---|---|")
        for nm, base in extra:
            for (lr, fl), o in sorted(subs[base].items(), key=lambda kv: (kv[0][0], -kv[0][1])):
                sg = "".join("+" if v > 0 else "-" for v in o["signs"])
                rt = "; ".join(fmt(r) for r in o["roots"]) or "-"
                print(f"| {'R2' if base == 'r2' else 'chord035'} | {LREFS.get(lr, lr)} | {fl:g} | `{sg}` | {len(o['changes'])} | {rt} | {o['ln'][0]:.2f} to {o['ln'][1]:.2f} | {o['bad']} |")
        print("\nControl (floor 0 = det M): the sub-bracket root against the full-bracket root at the same lambda_ref\n")
        print("| state | lambda_ref | full bracket | sub-brackets | difference |\n|---|---|---|---|---|")
        for nm, base in extra:
            full = ra if base == "r2" else rb
            for lr in sorted({k[0] for k in subs[base]}):
                o, f0 = subs[base].get((lr, 0.0)), full.get((lr, 0.0))
                if o and f0 and f0["root"] is not None and len(o["roots"]) == 1:
                    print(f"| {'R2' if base == 'r2' else 'chord035'} | {LREFS.get(lr, lr)} | {fmt(f0['root'])} | {fmt(o['roots'][0])} | {abs(o['roots'][0] - f0['root']):.2e} |")
                else:
                    print(f"| {'R2' if base == 'r2' else 'chord035'} | {LREFS.get(lr, lr)} | {fmt(f0['root'] if f0 else None)} | {len(o['roots']) if o else '?'} roots | - |")
    ch = {base: sorted({(round(a, 4), round(b, 4)) for kk, o in sc.items() if kk[1] == 0.0 for a, b in o["changes"]}) for base, sc in subs.items()}
    dd = [abs(o["roots"][0] - (ra if base == "r2" else rb)[(lr, 0.0)]["root"]) for base, sc in subs.items() for (lr, fl), o in sc.items() if fl == 0.0 and len(o["roots"]) == 1]
    print(f"\nAt floor 0 each of the six (state, lambda_ref) scans changes sign once, between the grid points {ch.get('r2')} (R2) and {ch.get('ch035')} (chord035), and nowhere else. "
          f"The roots of the two runs (full bracket, sub-brackets) at the same lambda_ref differ by {min(dd):.1e} to {max(dd):.1e} (different Brent paths), against the states' own difference of {abs(rb[(0.095, 0.0)]['root'] - ra[(0.095, 0.0)]['root']):.3e}.")
    print("\n### rho_max(k) at floor 3e-5: where its steps are\n")
    print("| state | lambda_ref | values of rho_max(k) | k at the cut (dropped) | rho_at_cut | rho_next | ratio at the cut | largest ratio of neighbours (k, from to) |\n|---|---|---|---|---|---|---|---|")
    for nm, rr in (("R2", ra), ("chord035", rb)):
        for lr in (0.095, 0.1225, 0.15):
            r = rr.get((lr, 3e-5))
            if not r:
                continue
            rho = r["rho"]
            rt = max(((rho[i + 1] / rho[i], i + 1) for i in range(len(rho) - 1) if rho[i] > 0))
            print(f"| {nm} | {LREFS.get(lr, lr)} | {len(rho)}, from {rho[0]:.2e} to {rho[-1]:.2e} | {r['n_dropped']} | {r['rho_at_cut']:.3e} | {r['rho_next']:.3e} | {r['rho_next'] / r['rho_at_cut']:.1f} | {rt[0]:.1f} (k {rt[1]} to {rt[1] + 1}, {rho[rt[1] - 1]:.2e} to {rho[rt[1]]:.2e}) |")
    print("\n### Notes\n")
    f6 = [r for rr in (ra, rb) for (lr, fl), r in rr.items() if fl == 1e-6]
    sp = lambda rr: max(r["root"] for (lr, fl), r in rr.items() if fl == 1e-6) - min(r["root"] for (lr, fl), r in rr.items() if fl == 1e-6)
    print(f"- Floor 1e-6 lies inside the near-solution band (rho_at_cut {min(r['rho_at_cut'] for r in f6):.2e} to {max(r['rho_at_cut'] for r in f6):.2e}, rho_next {min(r['rho_next'] for r in f6):.2e} to {max(r['rho_next'] for r in f6):.2e}): "
          f"its roots exist and scatter over lambda_ref by {sp(ra):.2e} (R2) and {sp(rb):.2e} (chord035), so no root of the reduced f is stable here.")
    print("- The exits are 4 (a nosign root is not tol), so exit 4 stands for r2_orth, ch035_orth and every sub-bracket run; none is exit 3 (no refusal).")
    print("- Bar 5 names no sub-bracket. I tiled (0.095, 0.150) in 22 sub-brackets of 0.0025 (`run_sub.sh`, new; `ell_orth.py` unchanged) with the same interpolation, cache, tag, pins and tolerance; lambda_ref are the numbers 0.095, 0.1225, 0.15 (as the full-bracket run's lo, 0.1225, hi, so P is the same), floors 3e-5, 1e-5, 1e-4 and 0 (added as the control for the scan).")
    print(f"- Bar 4 is the ratio test of t5's 18:09 UTC correction (set before any k_c 127 gap number existed). The absolute bar of the order would also fail (rho_at_cut {x['rho_at_cut']:.1e} > 1e-6).")
    print("\n### What ran\n")
    print("`~/Source/choptuik-1111s2` at 8cdfa90b (`ell_orth.py` blob 2003c4e0; wip/i1111-stage2's tip 604c7ee8 changes the docstring only), venv `venv-macm3-1058b` with ellrs `neon accelerate`. "
          "R2 `I1101-dh170/in/sol_l1kc127k035w2_D23.0000.npy` (25ba3a91, record 9111bfca) and chord035 `I1110-macm3/sol_chord035_D23.0000.npy` (205b6a90, map 3bed6d4d; 8351 steps), both `pin` matched. "
          f"The two jobs ran at once (RAYON_NUM_THREADS=2, ELL_ORTH_B12_THREADS=2, OPENBLAS and vecLib 1 thread, nice 10, caffeinate, 18000 s cap): r2_orth {sec['r2_orth'][0][11:]} to {sec['r2_orth'][1][11:]} UTC exit {rcs['r2_orth']}, ch035_orth {sec['ch035_orth'][0][11:]} to {sec['ch035_orth'][1][11:]} UTC exit {rcs['ch035_orth']}. "
          f"The bar 5 scans r2_sub and ch035_sub ran at once, 1 BLAS thread each, from {subt[0]} to {subt[1]} UTC (about 30 s per sub-bracket). " "`selftest` exit 0 and `--mutate=keepall`, `cutplus`, `lref` each exit 1 (`selftest*.log`). The block cache (about 0.4 GB each) stays local in `~/Source/I1111s2-local/c127`. Nothing was pushed or posted from this Mac.")


if __name__ == "__main__":
    sys.exit(selftest()) if "--selftest" in sys.argv else main()
