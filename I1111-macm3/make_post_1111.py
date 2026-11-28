#!/usr/bin/env python3
"""#1111 stage 1 at k_c 127 on macm3: builds post_1111.md from ddet_*.jsonl/.out and hyb_*.jsonl/.out (every number from the files).
Usage: python3 make_post_1111.py DATA_COMMIT TIME_UTC > post_1111.md
       python3 make_post_1111.py --selftest [--mutate=tol]   (planted cases of the bars and of the reading; --mutate=tol widens the 'near' band 10x and must fail)"""
import json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
NEAR = 0.1 * (10 if "--mutate=tol" in sys.argv else 1)    # 'near' = within 10% (README, written before the hybrid results)


def bar1(steps, signs):
    return steps == 8351 and len(set(signs)) == 1


def bar2(ln_hi, spread_hi, ln_r2):
    return abs(ln_hi - ln_r2) > spread_hi


def reading(dd_r2, dd_ch, hy_r2, hy_ch):
    """each (sign, ln): the dd difference against the hybrid's; the order's two readings"""
    ddd, hyd = dd_ch[1] - dd_r2[1], hy_ch[1] - hy_r2[1]
    near = abs(hyd - ddd) <= NEAR * abs(ddd)
    dd_equal, hy_equal = dd_r2[0] == dd_ch[0], hy_r2[0] == hy_ch[0]
    if dd_equal and not hy_equal:
        return "float64 blocks 0-11 cause part of it (dd signs equal, hybrid's differ)"
    if near and (hy_r2[0], hy_ch[0]) == (dd_r2[0], dd_ch[0]):
        return "the hybrid's difference is near the dd one with the same signs: the operator's sensitivity, as at k_c 55"
    return "neither reading as written; reported as is"


def selftest():
    cases = [(((-1, -4223.67), (1, -4225.49), (-1, -4223.67), (1, -4225.45)), "operator"),
             (((-1, -4223.67), (-1, -4225.49), (-1, -4223.67), (1, -4225.45)), "float64"),
             (((-1, -4223.67), (1, -4225.49), (-1, -4223.67), (1, -4226.80)), "neither"),
             (((-1, -4223.67), (1, -4225.49), (1, -4223.67), (1, -4225.45)), "neither")]
    ok = True
    for args, want in cases:
        got = reading(*args)
        good = got.startswith({"operator": "the hybrid's difference is near", "float64": "float64 blocks", "neither": "neither"}[want])
        print(f"{args}: expected {want}, read {got[:60]!r}: {'ok' if good else 'WRONG'}")
        ok &= good
    b = [(bar1(8351, [-1] * 5), True), (bar1(8350, [-1] * 5), False), (bar1(8351, [-1, -1, -1, -1, 1]), False),
         (bar2(-4218.87, 0.44, -4223.67), True), (bar2(-4223.5, 0.44, -4223.67), False)]
    for got, want in b:
        ok &= got == want
    print("bars planted:", [g == w for g, w in b])
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def rd(name):
    return [json.loads(l) for l in open(os.path.join(D, name)) if l.strip()]


def log(name):
    return open(os.path.join(D, name)).read()


def main():
    commit, when = sys.argv[1], sys.argv[2]
    runs = {}
    for n in ("ddet_r2", "ddet_chord", "ddet_r2_hionly"):
        r = rd(n + ".jsonl")[-1]
        t = log(n + ".out")
        runs[n] = dict(r=r, steps=int(re.search(r"kappa 0.35: (\d+) RK4 steps", t).group(1)), build=int(re.search(r"dd M built in (\d+) s", t).group(1)),
                       lu=[v["sec"] for v in r["dd"]], signs=[v["sign"] for v in r["dd"]], lns=[v["ln"] for v in r["dd"]],
                       t0=re.search(r"(\S+ \S+) UTC start", t).group(1), t1=re.search(r"(\S+ \S+) UTC end \S+ exit=(\d+)", t).groups())
        runs[n]["spread"] = max(runs[n]["lns"]) - min(runs[n]["lns"])
        runs[n]["ln"] = runs[n]["lns"][0]
    hy = {}
    for n in ("hyb_r2", "hyb_chord"):
        r = [x for x in rd(n + ".jsonl")][-1]
        hy[n] = dict(r=r, sign=r["sign"], ln=r["ln"], t1=re.search(r"(\S+ \S+) UTC end \S+ exit=(\d+)", log(n + ".out")).groups())
    a, c, h = runs["ddet_r2"], runs["ddet_chord"], runs["ddet_r2_hionly"]
    b1 = all(bar1(x["steps"], x["signs"]) for x in runs.values())
    b2 = bar2(h["ln"], h["spread"], a["ln"])
    dd_r2, dd_ch = (a["signs"][0], a["ln"]), (c["signs"][0], c["ln"])
    hy_r2, hy_ch = (hy["hyb_r2"]["sign"], hy["hyb_r2"]["ln"]), (hy["hyb_chord"]["sign"], hy["hyb_chord"]["ln"])
    rdg = reading(dd_r2, dd_ch, hy_r2, hy_ch)
    ddd, hyd = dd_ch[1] - dd_r2[1], hy_ch[1] - hy_r2[1]
    cm = re.search(r"\|dz\| (\S+), dDelta (\S+); fraction null (\S+) weak (\S+) strong (\S+);", open(os.path.join(D, "..", "I1110-macm3", "coords_r2.log")).read())
    dz, fnull, fweak, fstrong = float(cm.group(1)), float(cm.group(3)), float(cm.group(4)), float(cm.group(5))
    f_r2, f_ch = a["r"]["f64_ln"], c["r"]["f64_ln"]
    print(f"#1111 stage 1 at k_c 127, D 23.0 on macm3: the mode determinant in double-double for R2 and for chord035 (R0 re-solved on R2's 8351-step map), runner t5-macm3 (MacBook Air M3), {when}. Raw: `I1111-macm3/`, raw-data commit {commit}.\n")
    print(f"**At lambda 0.122 the double-double determinant is {int(dd_r2[0]):+d} for R2 and {int(dd_ch[0]):+d} for chord035, ln|det| {dd_r2[1]:.6f} and {dd_ch[1]:.6f}: {ddd:+.6f} apart, "
          f"for states {dz:.3e} apart in |dz| (`I1110-macm3/coords_r2.log`). The hybrid (float64 blocks 0-11, Rust double-double block 12) reads {int(hy_r2[0]):+d} and {int(hy_ch[0]):+d}, ln|det| {hy_r2[1]:.6f} and {hy_ch[1]:.6f}, {hyd:+.6f} apart. "
          f"Reading by the rule written before the hybrid results (README): {rdg}.** Bars 1 and 2: {'PASS' if b1 else 'FAIL'}, {'PASS (the control fires)' if b2 else 'FAIL (the control does not fire)'}.\n")
    print("### Double-double determinants (`ell_ddm.py det ... 23.0 127 0.122 --kappa 0.35`, 2 threads each, nice 10; all three at once)\n")
    print("| run | steps | LU signs (5) | dd ln\\|det\\| | spread (5 variants) | float64 sign, ln\\|det\\| | dd M build s | LU s (5) | run |\n|---|---|---|---|---|---|---|---|---|")
    for n, x in runs.items():
        print(f"| `{n}` | {x['steps']} | {' '.join('+' if s > 0 else '-' for s in x['signs'])} | {x['ln']:.10f} | {x['spread']:.2e} | {'+' if x['r']['f64_sign'] > 0 else '-'}, {x['r']['f64_ln']:.10f} | {x['build']} | {' '.join(f'{s:g}' for s in x['lu'])} | {x['t0'][11:]} to {x['t1'][0][11:]} UTC, exit {x['t1'][1]} |")
    print("\n### Hybrid evaluations at lambda 0.122 (`d18_secant.py scan ... --b12=rust --b12_threads=2`, float64 blocks 0-11 by `mode_matrix_fast`, noise test 1e-15)\n")
    print("| state | hybrid sign | hybrid ln\\|det\\| | dln | robust | float64 sign, ln\\|det\\| | seconds [parts] | run |\n|---|---|---|---|---|---|---|---|")
    for n, nm in (("hyb_r2", "R2 (its stub, pinned)"), ("hyb_chord", "chord035 (R2's stub, pinned)")):
        r = hy[n]["r"]
        print(f"| {nm} | {int(r['sign']):+d} | {r['ln']:.10f} | {r['dln']:.2e} | {r['robust']} | {'+' if r['f64_sign'] > 0 else '-'}, {r['f64_ln']:.10f} | {r['sec']} {r.get('sec_parts')} | exit {hy[n]['t1'][1]}, ended {hy[n]['t1'][0][11:]} UTC |")
    print("\n### Bars and reading\n")
    print("| item | value | verdict |\n|---|---|---|")
    print(f"| 1: each run prints 8351 RK4 steps; five LU variants agree in sign | steps {[x['steps'] for x in runs.values()]}; signs agree {[len(set(x['signs'])) == 1 for x in runs.values()]} | **{'PASS' if b1 else 'FAIL'}** |")
    print(f"| 2: hionly differs from ddet_r2 by more than its own spread | |{h['ln']:.6f} - ({a['ln']:.6f})| = {abs(h['ln'] - a['ln']):.6f}; hionly spread {h['spread']:.3e}, ddet_r2 spread {a['spread']:.1e}; hionly sign {int(h['signs'][0]):+d} (ddet_r2 {int(a['signs'][0]):+d}) | **{'PASS (fires)' if b2 else 'FAIL'}** |")
    print(f"| 3: dd difference chord035 - R2 | {ddd:+.6f} (signs {int(dd_ch[0]):+d}, {int(dd_r2[0]):+d}) | reported |")
    print(f"| 3: hybrid difference chord035 - R2 | {hyd:+.6f} (signs {int(hy_ch[0]):+d}, {int(hy_r2[0]):+d}); hybrid - dd per state: R2 {hy_r2[1] - dd_r2[1]:+.3e}, chord035 {hy_ch[1] - dd_ch[1]:+.3e}; the difference of the two differences {hyd - ddd:+.3e} ({abs(hyd - ddd) / abs(ddd) * 100:.3f}% of the dd one; rule: near = within {NEAR * 100:.0f}%) | reading: {rdg} |")
    print(f"| float64 (`DSSEll.mode_matrix`, slogdet) | R2 {f_r2:.6f} ({'+' if a['r']['f64_sign'] > 0 else '-'}), chord035 {f_ch:.6f} ({'+' if c['r']['f64_sign'] > 0 else '-'}); difference {f_ch - f_r2:+.6f}; against dd: R2 {f_r2 - a['ln']:+.4f}, chord035 {f_ch - c['ln']:+.4f}; DSSEll.mode_matrix's float64 sign {'matches' if (a['r']['f64_sign'] == a['signs'][0] and c['r']['f64_sign'] == c['signs'][0]) else 'differs from'} dd's for both states | reported |")
    print("\n### What ran and differs\n")
    print("`~/Source/choptuik-ell1fast` at 693a4d79 (`ell_ddm.py` unchanged since the issue's 49664990), venv `venv-macm3-1058b`. The `det` command rebuilds each system from its state alone (`DSSEll`, Delta_ref = z[-1], `freeze_from(z, 0.35)`) and printed 8351 RK4 steps for all three. "
          "The two dd states: R2 `I1101-dh170/in/sol_l1kc127k035w2_D23.0000.npy` (25ba3a91) and chord035 `I1110-macm3/sol_chord035_D23.0000.npy` (205b6a90). The dd M build took about 4 h per run (14380 to 14669 s), against 756 s at k_c 55 on mm5; RSS 2.2 to 2.5 GiB at the LU stage.")
    print("- The hybrid evaluation of chord035 uses R2's stub (`l1kc127k035w2.jsonl`, 9111bfca) as the order allows: same map, |F| 3.1190e-10 against the stub's 3.1242e-10 (within 1e-2); both states printed \"the record system\" with 8351 steps.")
    print("- Reading rule: \"near\" was not defined in the order; I fixed it before reading the hybrid results as within 10% of the dd difference (the k_c 55 stage 1's bar 4 used 10%).")
    fs = {n: hy[n]["r"]["f64_sign"] for n in hy}
    print(f"- The scan's own float64 matrix (`mode_matrix_fast`) reads {int(fs['hyb_r2']):+d} for R2 and {int(fs['hyb_chord']):+d} for chord035 (ln|det| {hy['hyb_r2']['r']['f64_ln']:.4f} and {hy['hyb_chord']['r']['f64_ln']:.4f}), against the hybrid's {int(hy_r2[0]):+d} and {int(hy_ch[0]):+d}: {'it agrees with the hybrid for both' if (fs['hyb_r2'], fs['hyb_chord']) == (hy_r2[0], hy_ch[0]) else 'it has the wrong sign for ' + ', '.join(nm for nm, k, hs in (('R2', 'hyb_r2', hy_r2[0]), ('chord035', 'hyb_chord', hy_ch[0])) if fs[k] != hs)}.")
    print(f"- For reading only: the two states differ by |z_chord - z_R2| = {dz:.3e}, of which the null band is {fnull * dz:.2e}, the weak band {fweak * dz:.2e} and the strong band {fstrong * dz:.2e} (R0's SVD bands, `I1110-macm3/coords_r2.log`). The issue's k_c 55 pair differed by 1.95e-10, of which 6.8e-12 in the strong band.")
    print("- Nothing was pushed or posted from this Mac.")


if __name__ == "__main__":
    sys.exit(selftest()) if "--selftest" in sys.argv else main()
