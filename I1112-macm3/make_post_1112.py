#!/usr/bin/env python3
"""#1112 cases (i) and (ii) on macm3: builds post_1112.md from the chord logs, .map.json files and root records of this folder.
Usage: python3 make_post_1112.py DATA_COMMIT TIME_UTC [ROOTNAME ...] > post_1112.md   (default root_self07 root_chord05; add _wide runs after their base name)
       python3 make_post_1112.py --selftest [--mutate=swap]   (planted deltas through both readings; --mutate=swap exchanges the (i) thresholds and must fail)"""
import json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
REF_I, REF_II = 0.0455917, 0.09500769
D1110 = 9.766358e-3        # #1110's delta (chord035 on R2's map; post_1110.md)
LO_I, HI_I = (1e-3, 1e-5) if "--mutate=swap" in sys.argv else (1e-5, 1e-3)


def read_i(delta, lo=LO_I, hi=HI_I):
    a = abs(delta)
    if a <= lo:
        return "idempotent: chord steps on one map reproduce the root, so the scatter is the map change's"
    if a >= hi:
        return "the solver's strong-band convergence itself scatters the root"
    return "between 1e-5 and 1e-3: reported as is"


def selftest():
    cases = [(5e-6, "idempotent"), (-1e-5, "idempotent"), (3e-4, "between"), (-1e-3, "scatters"), (2e-2, "scatters")]
    ok = True
    for dl, want in cases:
        got = read_i(dl)
        good = got.startswith({"idempotent": "idempotent", "between": "between", "scatters": "the solver"}[want])
        print(f"delta {dl:+.1e}: expected {want}, read {got[:40]!r}: {'ok' if good else 'WRONG'}")
        ok &= good
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def rd(n):
    return [json.loads(l) for l in open(os.path.join(D, n)) if l.strip()]


def main():
    commit, when = sys.argv[1], sys.argv[2]
    names = sys.argv[3:] or ["root_self07", "root_chord05"]
    cases = []
    for key, st, ctl, tgt, ref in (("self07", "sol_self07", "sol_self069", 4179, REF_I), ("chord05", "sol_chord05", "sol_chord049", 5847, REF_II)):
        m = json.load(open(os.path.join(D, st + "_D23.0000.map.json")))
        mc = json.load(open(os.path.join(D, ctl + "_D23.0000.map.json")))
        runs = [n for n in names if n.startswith("root_" + key)]
        recs = {}
        for n in runs:
            rs = rd(n + ".jsonl")
            recs[n] = (rs, [r for r in rs if r.get("kind") == "root"][-1], int(open(os.path.join(D, n + ".exit")).read()))
        cases.append(dict(key=key, m=m, mc=mc, tgt=tgt, ref=ref, runs=runs, recs=recs))
    print(f"#1112 cases (i) and (ii) on macm3: R0 re-solved by chord steps on its own map and on R1's map (k_c 127, D 23.0), runner t5-macm3 (MacBook Air M3), {when}. Raw: `I1112-macm3/`, raw-data commit {commit}.\n")
    out = []
    for c in cases:
        n = c["runs"][-1]
        f = c["recs"][n][1]
        c["f"], c["delta"] = f, f["lam_lin"] - c["ref"]
    ci, cii = cases
    print(f"**(i) self-control: delta = {ci['delta']:+.4e}, {read_i(ci['delta'])}. (ii) R1's map: delta = {cii['delta']:+.4e} against #1110's {D1110:+.4e}.** "
          f"(i)'s root is {ci['f']['lam_lin']!r} (robust bracket [{ci['f']['bracket'][0]!r}, {ci['f']['bracket'][1]!r}], width {ci['f']['width']:.2e}, {ci['f']['status']}); "
          f"(ii)'s is {cii['f']['lam_lin']!r} (bracket [{cii['f']['bracket'][0]!r}, {cii['f']['bracket'][1]!r}], width {cii['f']['width']:.2e}, {cii['f']['status']}).\n")
    print("### Bars 1 and 2 (chord steps, `i1101_weakdir.py chord svd_r0.npz ... kappa=K`, 10 s each)\n")
    print("| case | map | steps (target) | |F| | control map | control steps | verdict |\n|---|---|---|---|---|---|---|")
    for c in cases:
        ok1 = c["m"]["steps"] == c["tgt"] and c["m"]["F"] <= 5e-10
        ok2 = c["mc"]["steps"] != c["tgt"]
        print(f"| {c['key']} | {c['m']['map']} | {c['m']['steps']} ({c['tgt']}) | {c['m']['F']:.4e} | {c['mc']['map']} | {c['mc']['steps']} | bar 1 **{'PASS' if ok1 else 'FAIL'}**, bar 2 **{'PASS (fired)' if ok2 else 'FAIL'}** |")
    print("\n### Roots (`i1101_weakdir.py root ... --tol=1e-6 --b12=rust --b12_threads=2`, RAYON_NUM_THREADS=2; bracket as given)\n")
    print("| run | bracket given | evaluations | exit | status | final robust bracket (width) | det-linear root | delta | seconds |\n|---|---|---|---|---|---|---|---|---|")
    for c in cases:
        for n in c["runs"]:
            rs, f, rc = c["recs"][n]
            lams = [e["lam"] for e in rs if e.get("kind") != "root" and e.get("role") in ("lo", "hi")]
            print(f"| {n} | ({min(lams)!r}, {max(lams)!r}) | {f['n_eval']} | {rc} | {f['status']} | [{f['bracket'][0]!r}, {f['bracket'][1]!r}] ({f['width']:.3e}) | {f['lam_lin']!r} | {f['lam_lin'] - c['ref']:+.6e} | {f['sec']} |")
    print("\nEvaluations (lambda, hybrid sign, float64 sign, dln, robust, seconds):\n")
    for c in cases:
        for n in c["runs"]:
            ev = [r for r in c["recs"][n][0] if r.get("kind") != "root"]
            print(f"- {n}: " + "; ".join(f"{e['lam']!r} {int(e['sign']):+d} {int(e['f64_sign']):+d} {e['dln']:.2e} {'R' if e['robust'] else 'NOT robust'} {e['sec']}" for e in sorted(ev, key=lambda e: e['lam'])))
    cl = {}
    for l in open(os.path.join(D, "coords_r0.log")):
        m = re.match(r"(\S+): \|dz\| (\S+), dDelta (\S+); fraction null (\S+) weak (\S+) strong (\S+);", l)
        if m:
            cl[m.group(1)] = [float(x) for x in m.groups()[1:]]
    print("\n### State difference from R0 (extra command `coords svd_r0.npz R0 NAME=STATE ...`, `run_coords.sh`; R0's SVD bands)\n")
    print("| state | |dz| | dDelta | null | weak | strong |\n|---|---|---|---|---|---|")
    for n in ("self07", "self069", "chord05", "chord049"):
        v = cl[n]
        print(f"| {n} | {v[0]:.4e} | {v[1]:+.3e} | {v[2]:.2e} | {v[3]:.2e} | {v[4]:.3f} |")
    print("\n### Reading\n\n| item | value |\n|---|---|")
    for c in cases:
        b = c["f"]["bracket"]
        print(f"| ({'i' if c['key'] == 'self07' else 'ii'}) delta = root - {c['ref']} | {c['delta']:+.6e}; robust bracket gives {b[0] - c['ref']:+.4e} to {b[1] - c['ref']:+.4e} |")
    print(f"| (i) rule: <= 1e-5 idempotent, >= 1e-3 solver scatter | {read_i(ci['delta'])}; |delta| is {abs(ci['delta']) / 1e-5:.0f} times the idempotence bar and {abs(ci['delta']) / 1e-3:.2f} of the scatter bar |")
    print(f"| (i) root shift per state change | the chord step moved the state by |dz| {cl['self07'][0]:.3e} (all strong band); delta / |dz| = {ci['delta'] / cl['self07'][0]:.3e} |")
    print(f"| (ii) root shift per state change | |dz| {cl['chord05'][0]:.3e} from R0; delta is measured against R1's own root, not R0's |")
    print(f"| (ii) against #1110's delta {D1110:+.4e} | ratio {cii['delta'] / D1110:.3f}; same sign: {cii['delta'] * D1110 > 0}; |delta| {'>=' if abs(cii['delta']) >= 7e-3 else '<'} 7e-3 (#1110's bar for \"hides the order\") |")
    print(f"\nFor reading: (i)'s delta is {abs(ci['delta']) / abs(cii['delta']):.2f} of (ii)'s; the deltas so far, with #1110's: {ci['delta']:+.3e} (own map), {cii['delta']:+.3e} (R1's map), {D1110:+.3e} (R2's map); (iii) and (iv) are the laptop's.")
    print("\n### Notes\n")
    for c in cases:
        f = c["f"]
        bad = [e for e in c["recs"][c["runs"][-1]][0] if e.get("kind") != "root" and not e["robust"]]
        print(f"- {c['key']}: exit {c['recs'][c['runs'][-1]][2]} (status {f['status']}): the last evaluation, lambda {bad[0]['lam']!r}, has dln {bad[0]['dln']:.2e} and is not robust; the det-linear root is that point, inside the robust bracket {f['width']:.2e} wide. Both brackets held, nothing was widened.")
    print("- Extra command, not in the order: `coords` of the four chord states against R0 (`run_coords.sh`, `coords_r0.log`), as #1110 did for chord035.")
    print(f"- The deltas use the order's references 0.0455917 and 0.09500769; the r0 control of #1109 gave 0.04559171900836614, {abs(0.04559171900836614 - REF_I):.1e} from the first.")
    print("\n### What ran\n")
    print("`~/Source/choptuik-ell1fast` at 0ee1d95d (from 693a4d79 only `detparts` differs), venv `venv-macm3-1058b`, `D18_DIR` set to that worktree. R0 `I1101-dh170/in/sol_l1kc127k070w2_D23.0000.npy` (90d3e655, record d1a3a641) and `~/Source/I1110-macm3-local/svd_r0.npz` (#1110's SVD, local). "
          "Chords with OPENBLAS_NUM_THREADS=2; the two roots at once with RAYON_NUM_THREADS=2, nice 10, caffeinate. Nothing was pushed or posted from this Mac.")


if __name__ == "__main__":
    sys.exit(selftest()) if "--selftest" in sys.argv else main()
