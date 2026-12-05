"""#1209: writes result.md from real1209.json (every number in its tables and prose is computed here or quoted from a named file)."""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib1209 as L  # noqa: E402

RAW = os.path.expanduser("~/Source/choptuik-large-d-raw-push")
r = json.load(open(os.path.join(HERE, "real1209.json")))
rows = r["rows"]
conv = [x for x in rows if x["role"] != "nonconverged"]
nonc = [x for x in rows if x["role"] == "nonconverged"]
P, S = r["primary"], r["secondary"]


def chain(M, D):
    return [x for x in rows if x["role"] == "chain" and x["M"] == M and abs(x["D"] - D) < 1e-9][0]


def table(head, body):
    w = [max(len(h), *(len(b[i]) for b in body)) for i, h in enumerate(head)]
    out = ["| " + " | ".join(h.ljust(w[i]) for i, h in enumerate(head)) + " |", "|" + "|".join("-" * (w[i] + 2) for i in range(len(head))) + "|"]
    out += ["| " + " | ".join(c.ljust(w[i]) for i, c in enumerate(b)) + " |" for b in body]
    return "\n".join(out)


def series_table(M, Ds):
    body = []
    for D in Ds:
        x = chain(M, D)
        body.append([f"{D:g}", f"{x['m']:.6e}", f"{x['tau_min']:.5f}", f"{x['R']:.3e} ({x['R_range']:.1e})", f"{x['RC']:.3e} ({x['RC_range']:.1e})", f"{x['R'] / x['m']:.4f}"])
    return table(["D", "min c0", "tau_min", "R (p, m) (window range)", "R_C (window range)", "R / m"], body)


def fit_table(V, ref):
    body = []
    for f in ("lin", "sqrt", "quad"):
        v = [q for q in V["variants"] if q["family"] == f]
        body.append([f, str(len(v)), f"[{min(q['D0'] for q in v):.5f}, {max(q['D0'] for q in v):.5f}]", f"[{min(q['m30'] for q in v):.6e}, {max(q['m30'] for q in v):.6e}]"])
    v = V["variants"]
    body.append(["all", str(len(v)), f"[{min(q['D0'] for q in v):.5f}, {max(q['D0'] for q in v):.5f}]", f"[{min(q['m30'] for q in v):.6e}, {max(q['m30'] for q in v):.6e}]"])
    return table(["family", "variants", "zero D0 (fit-choice spread)", "extrapolant at D 3.030 (fit-choice spread)"], body)


m, D = np.array(P["m"]), np.array(P["D"])
slopes = np.diff(m) / np.diff(D)
mlo = m[0]
allm30 = [q["m30"] for q in P["variants"]]
allD0 = [q["D0"] for q in P["variants"]]
sD0 = [q["D0"] for q in S["variants"]]
sm30 = [q["m30"] for q in S["variants"]]
rm = [chain(320, d)["R"] / chain(320, d)["m"] for d in P["D"]]
dMt = table(["D", "|m(M 320) - m(M 384)| / m"], [[k, f"{v:.3e}"] for k, v in r["dM"].items()])

mix = []
for d in (3.0425, 3.045, 3.05):
    a, b = chain(320, d), chain(384, d)
    mix.append([f"{d:g}", f"{a['R']:.3e}", f"{b['R']:.3e}", f"{a['R'] / b['R']:.3f}", f"{a['RC']:.4e}", f"{b['RC']:.4e}", f"{a['RC'] / b['RC']:.3f}"])
mixt = table(["D", "R (M 320)", "R (M 384)", "ratio", "R_C (M 320)", "R_C (M 384)", "ratio"], mix)
tr = r["trend"]
trt = table(["estimator", "primary R(3.031) / R(3.0425)", "secondary R(3.033) / R(3.0425)"], [["p, m", f"{tr['R'][0]:.3f}", f"{tr['R'][1]:.3f}"], ["C", f"{tr['RC'][0]:.3f}", f"{tr['RC'][1]:.3f}"]])

groups = {}
for x in nonc:
    groups.setdefault(round(x["m"], 9), []).append(x)
ng = table(["min c0", "files", "layout check"], [[f"{k:.7e}", ", ".join(q["file"].replace(".npz", "") for q in v), ", ".join("ok" if q["lay_ok"] else f"fails {q['lay_d']:.1e}" for q in v)] for k, v in sorted(groups.items())])
lf = [x["lay_d"] for x in nonc if not x["lay_ok"]]
cm = chain(320, 3.0425)["m"]
carried = sorted(set(x["file"] for x in nonc if abs(x["m"] - cm) / cm < 1e-6))
x031, x033 = L.read_state(os.path.expanduser(chain(320, 3.031)["path"].replace("$RAW", RAW))), L.read_state(os.path.expanduser(chain(384, 3.033)["path"].replace("$RAW", RAW)))
clock = subprocess.run(["date", "-u", "+%H:%M UTC %-d %b %Y"], capture_output=True, text=True).stdout.strip()

txt = f"""# #1209 result ({clock})

Status: numerical evidence. Pass rules, plants and two amendments: `criteria.md` (each written before the run it governs). Reader: `scripts/lib1209.py`, `plant1209.py`, `real1209.py`. The real read is `real1209.out` (= `scripts/real1209_run2.out`) and `scripts/real1209.json`. This file is written by `scripts/make_result1209.py` from that JSON.

## Verdict

Class by the rule written before the run: **{r['cls']}**. min c0 does not head to 0 near D 3.030. It is {mlo:.4e} at the lowest converged state, D 3.031, and all 21 fit variants extrapolate it to between {min(min(allm30), min(sm30)):.4e} and {max(max(allm30), max(sm30)):.4e} at D 3.030. min c0 stays at or above ~0.0098 down to D 3.030 (the wall is the chart's, not a sonic band reaching the centre).

| quantity | value |
|---|---|
| min c0 at D 3.031 (M 320), at tau {chain(320, 3.031)['tau_min']:.5f} | {mlo:.6e} |
| min c0 at D 3.05 (M 320), at tau {chain(320, 3.05)['tau_min']:.5f} | {m[-1]:.6e} |
| extrapolant at D 3.030, primary (12 variants), fit-choice spread | [{min(allm30):.6e}, {max(allm30):.6e}] |
| extrapolant at D 3.030, secondary (9 variants), fit-choice spread | [{min(sm30):.6e}, {max(sm30):.6e}] |
| zero of the extrapolant, primary, fit-choice spread | D0 in [{min(allD0):.5f}, {max(allD0):.5f}]; none in the window [3.020, 3.031) |
| zero of the extrapolant, secondary, fit-choice spread | D0 in [{min(sD0):.5f}, {max(sD0):.5f}]; none in the window |

Primary series (M 320, D 3.031 to 3.05, 8 states):

{fit_table(P, 0)}

Secondary series (M 384, D 3.033 to 3.05, 6 states):

{fit_table(S, 0)}

A spread over fit choices (3 families x windows of the lowest 4, 5, 6, 8 points) is not an error bar: all families can be wrong together. The slope dm/dD between neighbors falls from {slopes[0]:.4f} (D 3.031 to 3.0325) to {slopes[-1]:.4f} (D 3.045 to 3.05), so m is concave and falls as D falls. Its zero, if the trend continued, lies {3.031 - max(allD0):.3f} to {3.031 - min(sD0):.3f} below the lowest state. I make no claim there.

Resolution (a pair at the same D, M 320 and M 384; the cap is 1e-3):

{dMt}

**No M pair exists below D 3.0425**, so resolution at D 3.031 to 3.040 is untested. The M 384 series (D 3.033 to 3.05) has its own extrapolant and spread (above), which overlap the M 320 one.

## Primary series, M 320

{series_table(320, P['D'])}

## Secondary series, M 384

{series_table(384, S['D'])}

R (p, m) and R_C are radii of the centre series in x (n_k = max(sup|p_k|, sup|m_k|), and n_k = sup|C_k|). The window range is the spread of the two-step ratio over the choice of k, not an error bar. R / m over the primary series runs from {min(rm):.4f} to {max(rm):.4f}, max / min = {max(rm) / min(rm):.2f}.

## Centre radius trend

The rule of Amendment 2 gives **"{r['radius_trend']}"**. It needs all four ratios below 1/1.5 = 0.667 (or all above 1.5).

{trt}

All four ratios are below 1, so R falls as D falls on each estimator, but the C estimator on the secondary series is above 0.667. The estimators are not reliable here:

- At D 3.031 R (p, m) is {chain(320, 3.031)['R']:.3e} with window range {chain(320, 3.031)['R_range']:.1e}, close to the first node's x0 = {x031['x0']:.3e} (D 3.033, M 384: R {chain(384, 3.033)['R']:.3e}, x0 {x033['x0']:.3e}). I have no mechanism.
- R_C is {chain(320, 3.031)['RC'] / chain(320, 3.031)['R']:.2f} times R (p, m) at D 3.031.
- R and R_C between the M 320 and M 384 states at the same D:

{mixt}

R (p, m) differs by a factor of {1 / (chain(320, 3.0425)['R'] / chain(384, 3.0425)['R']):.2f} at D 3.0425. R_C differs by {abs(1 - chain(320, 3.0425)['RC'] / chain(384, 3.0425)['RC']) * 100:.0f}%, {abs(1 - chain(320, 3.045)['RC'] / chain(384, 3.045)['RC']) * 100:.0f}% and {abs(1 - chain(320, 3.05)['RC'] / chain(384, 3.05)['RC']) * 100:.1f}%.

The prediction "R / m stays within a factor 3 over the series" **missed**: max / min = {max(rm) / min(rm):.2f}. The predictions "the layout check holds on every converged state" (largest difference {max(x['lay_d'] for x in conv):.2e} on {len(conv)} states, bound 1e-12) and "m falls as D falls over the lowest 6 primary points" held.

## Non-converged D 3.0300 states ({len(nonc)} files; consistency read, not fitted, not in the verdict)

{ng}

The files with min c0 between {min(k for k in groups if k < 0.0105):.5e} and {max(k for k in groups if k < 0.0105):.5e} lie inside both extrapolants' fit-choice spreads (primary [{min(allm30):.5e}, {max(allm30):.5e}], secondary [{min(sm30):.5e}, {max(sm30):.5e}]). Files {', '.join(carried)} give min c0 equal to the D 3.0425 state's ({cm:.6e}) to 6 digits; I infer they hold a state carried from higher D (the files' meta was not read for this) and they say nothing. The layout check holds on {sum(x['lay_ok'] for x in nonc)} of {len(nonc)} of these files and fails by {min(lf):.1e} to {max(lf):.1e} on the others, as expected for an iterate that is not a solution; it sets no verdict.
dh610's smallest singular value, 1.39e-9, exists only at the D 3.0300 fail state (`I1153-dh610/pilot/README.md`, `i1153diag030.out`; not converged, not in any series). No value exists at a converged state, so none is used.

## What did not go as written

- **The layout bound in the first criteria was wrong.** The first real run (`scripts/real1209_run1.out`, kept) stopped because |c_node0 - c0| <= 10 x0^2 max|c0| failed on every state: the x^2 coefficient of the series is about 1e4 max|c0|, not 10. Amendment 2 replaced the bound by a comparison of node 0's c with the series sum (tolerance 1e-12 absolute), planted before the second run (plant items 4a, 4b, 4c). The first run had printed every state's min c0 before it stopped, so I had seen the m column when I wrote Amendment 2. The verdict rule was not touched.
- **The prediction R / m within a factor 3 missed** ({max(rm) / min(rm):.2f}).
- **The plan-variant files add nothing on plan dependence.** The seven files (`scripts/plan_bits1209.out`, exit 0) have p1, c0 and Delta bit-equal to their chain files', so their min c0 equals the chain's and the plan-difference column is 0.
- **Power of the rule** (`criteria.md`, Plant result): a sqrt-type zero in the window gives PHYSICAL (P2), a flat curve CHART'S (P4), and a linear zero in the window only UNDECIDED (P1), because the sqrt family finds no zero below the data. P3 (positive, 0.06 at D 3.031) and P1b (zero at 3.015) give UNDECIDED. The real curve is near linear with its zeros at D 2.95 to 3.00, outside the window, which the rule calls CHART'S. No plant of that exact shape (a linear curve of slope 0.13 from 0.0099 at D 3.031) was run. So the CHART'S call says min c0 is not near 0 at D 3.030, not that it never reaches 0.
- Reader precision on plants: worst |m - m_true| 2.8e-15 (kappa 200, M 320), worst |theta_min - theta0| 2.4e-10 rad (`plant1209.out`). The five mutation controls (`scripts/plant1209_mut_*.out`) each fail the items they target. There is no second implementation of the minimum. The reader shares its loader with the layout check, which ties c0 to node 0's c to {max(x['lay_d'] for x in conv):.1e} through the series.

## Files

`criteria.md`; `plant1209.out`, `plant1209.json` and the mutation controls `scripts/plant1209_mut_*.out`; `real1209.out`; `scripts/real1209.json`; `scripts/plan_bits1209.out`; `scripts/layout_cause1209*.py` and `.out`; `states.txt` and `states.json` (49 states); `scripts/step1_series.out` (the c0 factor of hp's centre series).
"""
open(os.path.join(HERE, "..", "result.md"), "w").write(txt)
print("wrote result.md,", len(txt.splitlines()), "lines")
