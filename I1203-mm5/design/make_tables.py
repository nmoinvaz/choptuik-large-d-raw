#!/usr/bin/env python
"""Markdown tables for README.md from design.json (run 2) and run1_design.json. From this folder:
python -B -I make_tables.py design.json run1_design.json > tables.md   (standard library only; reads the JSON, fits nothing)."""
import json
import sys

BAR = 0.5
ABBR = dict(ZERO="Z", POSITIVE="P", NEGATIVE="N", OPEN="O")
SETS = ["N9", "A1", "A2", "A3", "A4", "A5", "B1", "B2", "B3", "B4"]
TRUTHS = ["T0_c0", "T0_c-0.1", "T0_c-0.25", "T1_g0.03", "T1_g0.05", "T1_g0.1", "T2_g-0.03", "T2_g-0.05"]
LEVELS = ["N1", "N2", "N1s"]


def calls(c, sec=False):
    k = c["counts_sec" if sec else "counts"]
    return " ".join(f"{ABBR[a]}{n}" for a, n in k.items() if n)


def dlabel(added):
    return ", ".join(f"{3 + e:.3f}".rstrip("0") for e in added) if added else "none"


def cells_of(d):
    return {(c["set"], c["level"], c["name"]): c for c in d["cells"]}


def score(cs, name, level, sec=False):
    W, P = ("wrong_sec", "power_sec") if sec else ("wrong", "power")
    wrong = [(t, cs[(name, level, t)][W]) for t in TRUTHS if cs[(name, level, t)][W] > 0]
    quot = {}
    for t in TRUTHS:
        if t == "T0_c-0.25":
            continue
        c = cs[(name, level, t)]
        quot.setdefault(c["want"], []).append(c[P] >= BAR)
    q = {k: all(v) for k, v in quot.items()}
    p2 = len(q) == 3 and all(q.values())
    return dict(P1=not wrong, wrong=wrong, quot=q, P2=p2, PASS=(not wrong) and p2)


def main():
    d2 = json.load(open(sys.argv[1]))
    d1 = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    cs = cells_of(d2)
    names = [n for n in SETS if n in d2["sets"]]
    out = []
    out.append(f"draws {d2['draws']}, tau {d2['tau']}, mutate '{d2['mutate'] or '-'}'. Calls: Z ZERO, P POSITIVE, N NEGATIVE, O OPEN, with the number of draws.\n")
    for lv in LEVELS:
        out.append(f"### Calls at {lv}" + (" (scored)" if lv == "N1" else " (reported)") + "\n")
        out.append("| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |")
        out.append("|---|---|---|---|---|---|---|---|---|---|")
        for n in names:
            def g(ts):
                s = [calls(cs[(n, lv, t)]) for t in ts]
                return s[0] if len(set(s)) == 1 else " / ".join(s)
            sc = score(cs, n, lv)
            out.append(f"| {n} | {dlabel(cs[(n, lv, 'T0_c0')]['added'])} | {g(['T0_c0'])} | {g(['T0_c-0.1'])} | {g(['T0_c-0.25'])} | {g(['T1_g0.03', 'T1_g0.05', 'T1_g0.1'])} | "
                       f"{g(['T2_g-0.03', 'T2_g-0.05'])} | {'pass' if sc['P1'] else 'FAIL ' + ', '.join(t + ' ' + str(w) for t, w in sc['wrong'])} | "
                       f"{'pass' if sc['P2'] else 'FAIL: not quotable ' + ', '.join(k for k, v in sc['quot'].items() if not v)} | {'PASS' if sc['PASS'] else 'fail'} |")
        out.append("")
    out.append("### SEC (reported, not step 4's rule): the verdict from the 8 variants with eps_max 0.3 and 0.2 only, N1\n")
    out.append("| set | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | P1 | P2 | PASS |")
    out.append("|---|---|---|---|---|---|---|")
    for n in names:
        sc = score(cs, n, "N1", sec=True)
        out.append(f"| {n} | {calls(cs[(n, 'N1', 'T0_c0')], True)} | {calls(cs[(n, 'N1', 'T0_c-0.1')], True)} | {calls(cs[(n, 'N1', 'T0_c-0.25')], True)} | "
                   f"{'pass' if sc['P1'] else 'FAIL ' + ', '.join(t + ' ' + str(w) for t, w in sc['wrong'])} | "
                   f"{'pass' if sc['P2'] else 'FAIL: not quotable ' + ', '.join(k for k, v in sc['quot'].items() if not v)} | {'PASS' if sc['PASS'] else 'fail'} |")
    out.append("")
    out.append("### T0 c = -0.1 at N1: median OFF gamma0 over the draws, by window (least negative to most negative)\n")
    out.append("tau is 0.02: a ZERO call needs every window's range inside [-0.02, +0.02]. 'emax >= 0.5' are the 8 wide windows, 'emax <= 0.3' the 8 narrow ones (SEC).\n")
    out.append("| set | all 16 | emax >= 0.5 | emax <= 0.3 |")
    out.append("|---|---|---|---|")
    for n in names:
        c = cs[(n, "N1", "T0_c-0.1")]
        v = c["variants"]
        g = c["gamma0_variant_median"]
        wide = [x for x, vv in zip(g, v) if vv[1] >= 0.5 - 1e-12]
        nar = [x for x, vv in zip(g, v) if vv[1] <= 0.3 + 1e-12]
        f = lambda a: f"[{min(a):+.4f}, {max(a):+.4f}]"
        out.append(f"| {n} | {f(g)} | {f(wide)} | {f(nar)} |")
    out.append("")
    if d1 is not None:
        c1 = cells_of(d1)
        out.append("### Run 1 (not scored: failed its baseline control) against run 2, N1: calls that differ\n")
        diff = []
        for n in names:
            for t in TRUTHS:
                a, b = c1.get((n, "N1", t)), cs[(n, "N1", t)]
                if a is not None and a["counts"] != b["counts"]:
                    diff.append(f"{n} {t}: run 1 {calls(a)}, run 2 {calls(b)}")
        out.append("\n".join(f"* {x}" for x in diff) if diff else "None: every N1 cell has the same counts in both runs.")
        out.append("")
        out.append("| set | run 1 PASS | run 2 PASS |")
        out.append("|---|---|---|")
        for n in names:
            out.append(f"| {n} | {score(c1, n, 'N1')['PASS']} | {score(cs, n, 'N1')['PASS']} |")
        out.append("")
    print("\n".join(out))


main()
