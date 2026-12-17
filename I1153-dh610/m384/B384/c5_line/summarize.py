#!/usr/bin/env python3
"""c5_line: tables of c5_full.jsonl (probe_full.py's output). python3 summarize.py [c5_full.jsonl]"""
import json
import math
import sys

rs = [json.loads(x) for x in open(sys.argv[1] if len(sys.argv) > 1 else "c5_full.jsonl")]
by = {}
for r in rs:
    by.setdefault(r["what"], []).append(r)
one = {k: v[0] for k, v in by.items()}
st, F0 = one["steps"], one["steps"]["F_state4"]
print("| step | max\\|dz\\| | \\|dz\\|_2 | Delta component |\n|---|---|---|---|")
for n in ("full", "kept", "removed"):
    print(f"| {n} | {st[n]['max']:.4e} | {st[n]['two']:.4e} | {st[n]['Delta']:.3e} |")
print(f"\nstate 4: \\|F\\|_2 {F0['two']:.6e}, max\\|F\\| {F0['max']:.6e}\n")
print("| step | \\|F + J dz\\|_2 | max | ratio_2 | ratio_max |\n|---|---|---|---|---|")
for n in ("kept", "full"):
    m = one["linear_model_" + n]
    print(f"| {n} | {m['F_plus_Jdz_2']:.4e} | {m['F_plus_Jdz_max']:.4e} | {m['ratio_2']:.10g} | {m['ratio_max']:.10g} |")
print(f"\nJ times the removed part: \\|.\\|_2 {one['J_of_removed_part']['two']:.4e}; share of F in the image of the 10 "
      f"directions {one['F_in_image_of_removed']['frac']:.10f}\n")
print("t = 0 twice: " + ", ".join(f"{r['F2']:.16e} / {r['Fmax']:.16e}" for r in (one["t0_a"], one["t0_b"])) + "\n")
print("| k | t | kept \\|F\\|_2 | ratio | kept max\\|F\\| | Armijo | full \\|F\\|_2 | ratio | full max\\|F\\| | Armijo |\n|---|---|---|---|---|---|---|---|---|---|")
tr = {(r["step"], r["k"]): r for r in by["trial"]}
for k in sorted({r["k"] for r in by["trial"]}):
    a, b = tr[("kept", k)], tr[("full", k)]
    print(f"| {k} | 2^-{k} | {a['F2']:.6e} | {a['F2_over_F2_0']:.10f} | {a['Fmax']:.6e} | {'pass' if a['armijo'] else 'fail'} "
          f"| {b['F2']:.6e} | {b['F2_over_F2_0']:.10f} | {b['Fmax']:.6e} | {'pass' if b['armijo'] else 'fail'} |")
d = one["directions"]
print("\n| i | sigma | coefficient in dz_full | Delta row | Delta part | max\\|part\\| | \\|J v\\| |\n|---|---|---|---|---|---|---|")
jv = {r["i"]: r for r in by.get("Jv", [])}
for i, s in enumerate(d["sigma"]):
    print(f"| {i} | {s:.4e} | {d['coef'][i]:+.4e} | {d['delta_row'][i]:+.2e} | {d['delta_part'][i]:+.2e} | {d['max_part'][i]:.2e} | "
          f"{jv[i]['norm_Jv']:.4e} |")
print(f"\nDelta part of the 10 together {sum(d['delta_part']):+.4e}")
for r in by["jvp_vs_difference"]:
    print(f"jvp against the residual's own difference, {r['step']}: own {r['rel_diff_own_product']:.2e}, other step's "
          f"{r['rel_diff_other_steps_product']:.2e}, control fires {r['control_fires']}")
# first-order slope of |F|_2 along the kept step against the Armijo constant 1e-4, from the smallest t
a = tr[("kept", 12)]
print(f"\nkept step, first-order slope of \\|F\\|_2 / \\|F\\|_2(0) at t = 2^-12: {(1 - a['F2_over_F2_0']) / a['t']:.3e} per unit t "
      f"(Armijo needs 1e-4)")
print(f"step built after {one['step_built']['s']} s (t_jac {one['step_built']['info']['t_jac']:.0f} s); end {one['end']['wall_s']} s")
