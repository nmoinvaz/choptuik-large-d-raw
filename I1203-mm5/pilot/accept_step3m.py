#!/usr/bin/env python3
"""#1203 pilot: acceptance of the roots of the matched mode determinant D_m, read from the run's records, not from its log.
The amended accept_step3 (t5, 2026-12-05): #1072's three checks plus a pivot-ratio gate on every determinant and the
matched-against-outward comparison.

    python3 -I accept_step3m.py check FILES.jsonl [...] [--mutate=NAME] [--control=I1083-dh370/four_out.jsonl]
    python3 -I accept_step3m.py selftest [--mutate=NAME]

FILES hold the records of `mode_matched.py det` (kind det, which m or out), `mode_matched_bracket.py root` (kind
bracket_det and verdict) and `mode_matched.py root --both` (kind root, which m or out), for any number of states. They are
grouped by (state, M). A group passes when, in its records:
  1. the signs of every D_m evaluation, sorted by lam, change exactly once;
  2. every D_m evaluation has a double-double LU pivot ratio (smallest pivot over the largest, pmin / pmax) above 1e-20;
  3. the root (the verdict's lam) lies in the one interval between consecutive evaluations of opposite sign, ends included;
  4. |F| on the state's outward plan (F_out of every row) is below 1e-27;
  5. where D_out passes the gate of check 2 (it has evaluations, all above 1e-20) and has a root record, its gamma is within
     1e-8 of D_m's; where it does not pass, it is not used and the report says so;
  6. gamma = 1/lam in the verdict and in every root record, to 1e-15.
Logged, not a rule: F_m (|F| on the matched plan), the number of evaluations, the smallest D_m and D_out pivot ratios, and
the change of gamma between the M of the groups of one D (a resolution change from one method, not a bound).

Controls (each must make `check` or `selftest` exit 1; `check` applies them to the real records):
  --mutate=d1072     the first record of --control (#1072's D 3.0444 outward determinant, pivot ratio 3.2e-37) is added to the
                     group as a D_m evaluation: check 2 must fail
  --mutate=secondflip  flips the sign of the D_m evaluation farthest below the root: check 1 must fail
  --mutate=rootout   moves the root 1 above its interval: check 3 must fail
  --mutate=gamma     adds 1e-9 to the verdict's gamma: check 6 must fail
  --mutate=fout      sets F_out to 2e-27: check 4 must fail
  --mutate=dout      (selftest only: needs a resolved D_out) shifts D_out's gamma by 1e-7 (lam consistent): check 5 must fail
Exit 0 when every group passes, 1 otherwise."""
import json
import math
import sys

PIVOT_BAR = 1e-20
F_BAR = 1e-27
GAMMA_BAR = 1e-8
INV_BAR = 1e-15


def load(paths):
    rows = []
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            rows += [json.loads(x) for x in fh if x.strip()]
    return rows


def group(rows):
    g = {}
    for r in rows:
        if "state" in r and "M" in r:
            g.setdefault((r["state"], r["M"]), []).append(r)
    return g


def ratio(r):
    return r["pmin"] / r["pmax"] if "pmin" in r else r["ratio"]


def sign_changes(sg):
    sg = [s for s in sg if s != 0]
    return sum(1 for a, b in zip(sg, sg[1:]) if a != b)


def accept(rows, mut=None, control=None):
    """-> (list of (check, ok, text), summary dict) for one group of records"""
    rows = [dict(r) for r in rows]
    dets = [r for r in rows if r.get("kind") in ("det", "bracket_det")]
    dm = {}
    for r in dets:
        if r["which"] == "m":
            dm[r["lam"]] = r                                  # a seeded duplicate is the same evaluation
    dout = {}
    for r in dets:
        if r["which"] == "out":
            dout[r["lam"]] = r
    verd = [r for r in rows if r.get("kind") == "verdict" and r.get("test") == "bracket_root" and r.get("lam") is not None]
    roots = [r for r in rows if r.get("kind") == "root"]
    if not dm or len(verd) != 1:
        return [("records", False, f"{len(dm)} D_m evaluations and {len(verd)} bracket verdicts (one is needed)")], {}
    v = verd[0]
    # controls first: they change the records the checks read
    if mut == "d1072":
        c = dict(control)
        c.update(which="m", lam=v["lam"] + 0.123456, sign=-1.0, ln=0.0)
        dm[c["lam"]] = c
    lams = sorted(dm)
    if mut == "secondflip":
        dm[lams[0]] = dict(dm[lams[0]], sign=-dm[lams[0]]["sign"])
    if mut == "rootout":
        v = dict(v, lam=v["lam"] + 1.0, gamma=1 / (v["lam"] + 1.0))
    if mut == "gamma":
        v = dict(v, gamma=v["gamma"] + 1e-9)
    if mut == "fout":
        rows = [dict(r, F_out=2e-27) if "F_out" in r else r for r in rows]
    sg = [dm[l]["sign"] for l in lams]
    out = []
    n = sign_changes(sg)
    out.append(("1 one sign change", n == 1, f"{n} change(s) over {len(lams)} D_m evaluations, lam {lams[0]!r} to {lams[-1]!r}"))
    rm = min(ratio(dm[l]) for l in lams)
    out.append(("2 pivot ratio", rm > PIVOT_BAR, f"smallest D_m ratio {rm:.2e} (bar {PIVOT_BAR:.0e}), {len(lams)} evaluations"))
    pair = [(a, b) for a, b in zip(lams, lams[1:]) if dm[a]["sign"] != dm[b]["sign"]]
    inside = len(pair) == 1 and pair[0][0] <= v["lam"] <= pair[0][1]
    out.append(("3 root in its interval", inside, f"root {v['lam']!r}, interval {pair[0] if len(pair) == 1 else pair}"))
    fo = [r["F_out"] for r in rows if "F_out" in r]
    out.append(("4 |F| outward plan", bool(fo) and max(fo) < F_BAR, f"largest F_out {max(fo):.2e} (bar {F_BAR:.0e})" if fo else "no F_out"))
    # check 5: D_out is used only where it passes the gate
    dr = min((ratio(r) for r in dout.values()), default=None)
    ro = [r for r in roots if r.get("which") == "out" and r.get("lam") is not None]
    if mut == "dout":
        ro = [dict(r, lam=1 / (r["gamma"] + 1e-7), gamma=r["gamma"] + 1e-7) for r in ro]   # a consistent root: only check 5 sees it
    if dr is None:
        out.append(("5 D_out against D_m", True, "not run: no D_out evaluation in the records"))
    elif dr <= PIVOT_BAR:
        out.append(("5 D_out against D_m", True, f"not used: D_out's smallest ratio {dr:.2e} fails the gate {PIVOT_BAR:.0e}"))
    elif not ro:
        out.append(("5 D_out against D_m", True, f"not run: D_out passes the gate ({dr:.2e}) but has no root record"))
    else:
        d = abs(ro[0]["gamma"] - v["gamma"])
        out.append(("5 D_out against D_m", d <= GAMMA_BAR, f"D_out passes the gate (ratio {dr:.2e}); |gamma_out - gamma_m| {d:.2e} (bar {GAMMA_BAR:.0e})"))
    inv = [abs(v["gamma"] - 1 / v["lam"])] + [abs(r["gamma"] - 1 / r["lam"]) for r in roots if r.get("lam")]   # the file's records, not the controls'
    out.append(("6 gamma = 1/lam", max(inv) <= INV_BAR, f"largest |gamma - 1/lam| {max(inv):.1e} (bar {INV_BAR:.0e}) over {len(inv)} record(s)"))
    fm = [r["F_m"] for r in rows if "F_m" in r]
    info = dict(lam=v["lam"], gamma=v["gamma"], n_det=len(lams), F_m=max(fm) if fm else None, ratio_m=rm, ratio_out=dr,
                D=rows[0].get("D"), M=rows[0].get("M"))
    return out, info


def report(rows, mut=None, control=None):
    ok = True
    infos = []
    for (state, M), g in sorted(group(rows).items(), key=lambda kv: kv[0][1]):
        res, info = accept(g, mut, control)
        print(f"{state}  M' {M}")
        for name, k, text in res:
            print(f"  {'ok  ' if k else 'FAIL'} {name}: {text}")
            ok &= k
        if info:
            fm = info["F_m"]
            print(f"  logged: lam {info['lam']!r}, gamma {info['gamma']!r}, {info['n_det']} D_m evaluations, F_m "
                  f"{('%.2e (%.1f x 1e-27)' % (fm, fm / 1e-27)) if fm is not None else 'none'}")
            infos.append(info)
    byD = {}
    for i in infos:
        byD.setdefault(i["D"], []).append(i)
    for D, l in byD.items():
        l.sort(key=lambda i: i["M"])
        for a, b in zip(l, l[1:]):
            print(f"  gamma(M' {b['M']}) - gamma(M' {a['M']}) at D {D}: {b['gamma'] - a['gamma']:+.3e} (a resolution change from one method, not a bound)")
    return ok


def planted(mut):
    """records of a planted case with D_out resolved: root 6.1, D_m negative below it and positive above"""
    base = dict(state="planted.npz", D=3.05, M=96, F_out=1e-29, F_m=1e-28, hmax=0.05)
    lams = [5.8, 5.9, 6.0, 6.1 - 1e-12, 6.1 + 1e-12, 6.2, 6.3, 6.4]
    rows = []
    for l in lams:
        s = -1.0 if l < 6.1 else 1.0
        for w in ("m", "out"):
            rows.append(dict(base, kind="det", which=w, lam=l, sign=s, ln=100 + 160 * l, pmin=1e-9, pmax=1e2))
    lam = 6.1 + 1e-12
    rows.append(dict(base, kind="verdict", test="bracket_root", lam=lam, gamma=1 / lam, n_signchanges=1))
    rows.append(dict(base, kind="root", which="m", lam=lam, gamma=1 / lam))
    g_out = 1 / lam + 3e-12                                                    # D_out's root, 3e-12 from D_m's in gamma
    rows.append(dict(base, kind="root", which="out", lam=1 / g_out, gamma=g_out))
    return rows


def main():
    a = sys.argv[1:]
    mut = next((x[9:] for x in a if x.startswith("--mutate=")), None)
    ctl = next((x[10:] for x in a if x.startswith("--control=")), None)
    args = [x for x in a if not x.startswith("--")]
    if not args or args[0] not in ("check", "selftest"):
        print(__doc__)
        return 2
    control = None
    if mut == "d1072" and args[0] == "check":
        if not ctl:
            raise SystemExit("--mutate=d1072 needs --control=<I1083-dh370/four_out.jsonl>")
        control = next(r for r in load([ctl]) if r.get("kind") == "four")
    if args[0] == "selftest":
        if mut == "d1072":
            control = dict(planted(None)[0], pmin=3.2e-37 * 1e2, pmax=1e2)         # the ratio of #1072's record
        ok = report(planted(mut), mut, control)
        print(f"selftest{' --mutate=' + mut if mut else ''}: {'PASS' if ok else 'FAIL'}")
        return 0 if ok else 1
    ok = report(load(args[1:]), mut, control)
    print(f"check{' --mutate=' + mut if mut else ''}: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
