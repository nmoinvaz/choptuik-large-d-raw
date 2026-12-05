# REPORT, #1199 (Taylor discs in the warped chart) and #1202 (the characteristic return map below D 3.0431): desk work on stored states, no solve

Run on the t5 sprite, 2026-12-05 14:48 to 16:35 UTC (`date -u`). Checkout `~/w1199` at `652d97d4` (main).
Python `~/venv/bin/python` 3.14.4 (numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0, python-flint 0.9.0, multidouble 6.8.0), always `python -I`, every run under `nice -n 10`,
every run under 20 minutes (the longest, the 62-digit discs, about 7 minutes each; the double-double marches 2 to 8 minutes).
Nothing committed, pushed or posted. GitHub API calls: 9 of 50 (issues 1199, 1202, 1153, 1196, the comments of 1199, 1202, 1196, 1153, and one tree listing of `wip/i1153-pilot`); raw files of that branch were read with `curl` from raw.githubusercontent.com (four files, as data, not run).
Raw outputs are in `~/out1199/{results,data,logs,tables}`; I have no credentials to push them to the raw-data repository (a folder `I1199-t5/` would follow the naming).
Inputs: my own sparse clone `~/raw1199` of the raw-data repository (folders `I1153-dh610`, `I1153-macm3`, `I1153-mac`; `~/raw`, which is older and not mine to pull, was not touched), and `~/out1193/data/raw_T82` for the x-chart states at D 3.045.
Code changes left uncommitted in `~/w1199`: `solver/lowd_sonic/derive_characteristics.py` and `notes/LOW_D_RETURN_MAP.md` (both new; `~/out1199/i1199.patch`). Everything else is in `~/out1199/scripts/`.

## 0. Verdicts

| item | result | kind of number | status |
|---|---|---|---|
| **#1199: is the pair of singularities at x_a ± iR the chart's, the solution's, or undecided?** | **The chart's** (what the pair's *distance* does). In the warped chart R stays finite where the x chart's goes to zero, and at fixed state and point it moves with the chart's margin and not with the solution. At the valley of D 3.045, M 384: x chart R = 4.64e-6 (g = 1.06e-4), warped chart R = 4.68e-5 (margin g_p = 1.30e-3): ×10; double-double: 5.31e-6 and 5.60e-5 (×10.5); 62-digit arithmetic on the same data (K 200): 4.95e-6 and 5.11e-5 (×10.3). Below the closing, inside the oval (g = −3.5e-5 at D 3.0425, −1.7e-4 at D 3.04), where the x chart cannot march at all, the warped chart has R = 4.7e-5 (float64) and 5.4e-5 (double-double) at ξ = 0.0140 of D 3.0425; the smallest R over all band points of D 3.04 is 3.8e-5 (float64) and 3.9e-5 (double-double). The A-scan: one state, one point, the tilt amplitude A from 0 (x chart) to 4 A₀: g_p 1.06e-4 → 1.51e-3 (×14) and R 4.64e-6 → 5.13e-5 (×11), R·ω/g_p = 0.087 to 0.112. Over all band points R·ω/g_p is 0.080 to 0.125 (float64) and 0.102 to 0.145 (double-double) in the warped chart, and R·ω/g_x is 0.093 to 0.149 (float64) and 0.111 to 0.248 (double-double) in the x chart; none falls toward the closing. | estimator R (two-term recurrence on the Taylor coefficients of p, m, a, c), spread over four estimators and over chart choices; not a bound | numerical evidence |
| #1199: what the discs do **not** decide | The coefficient 0.1 to 0.2 in R = (0.1 to 0.2) g/ω is not the solution's: at the same stored node, same data, g_p = g, the two charts' radii differ by up to 1.76× in double-double (node 0.02 at D 3.0425, M 320: x chart 1.115e-3, warped 6.37e-4), and double-double radii are 1.00 to 1.78 times the float64 ones depending on node and chart. So no radius here is a property of the solution, and none is M-converged: the discs say the closing is not shown to be a solution singularity reaching the real axis, and give no lower bound on how near one could be. | same | numerical evidence |
| #1199: controls | Taylor steps in the warped chart chained along hp's stored tilted plan reproduce the stored node 0.02 to 1.2e-13 to 1.5e-13 (float64, order 36, 3 states) and to 2.4e-30 to 2.7e-30 (double-double, hp's own closing level); five mutated recursions fail by 4 to 9 orders over the bar (one gives non-finite values); my margin and gap equal hp's JSON values to every printed digit. Designed warp on the x-chart states: node 0.02 reproduced to 2.8e-8 (M 320) and 1.1e-9 (M 384), bars 1e-6 and 1.5e-7; the mutation fails at 4.5e-2. | see section 1.3 | pass |
| **#1202: is there a periodic characteristic (a second self-similarity horizon) below 3.0431?** | **No, down to D 3.031.** The ingoing rays through the valley (x₀ in [0.0125, 0.0165], four phases) never come back: forward in θ they reach the axis x = 0 after 0.45 to 2.42 rad, every one of 108 rays at every one of 15 states, so the forward map over π (the metric's period) and over 2π is undefined. Backward in θ the map is defined and one-signed: x(θ₀ − π) − x₀ ≥ +0.145 (D 3.05) to ≥ +0.162 (D 3.031), x(θ₀ − 2π) − x₀ ≥ +0.549 to ≥ +0.552, and from the valley point itself +0.241 → +0.233 over π, +0.618 → +0.602 over 2π. Over x₀ in [0.003, 0.95] no scan changes sign; the only zero of the map is the light cone x = 1 (the control finds it: P(1) = 1.2e-4 against P(0.9) = −0.126). | return maps of float64 DOP853 integrations (rtol 1e-10) of dx/dθ = (x − c)/ω on c from hp's equations marched from the stored nodes; interpolation error ≤ 4e-6 (grid halved) | numerical evidence |
| #1202: step 1, the derivation | The family whose slope vanishes at x = c is p's: the **ingoing radial null rays**, dx/dθ = (x − c)/ω in hp's variables (θ = ωτ), checked with sympy against hp's system, the metric, and the wave equation (controls fail). The metric's self-similarity is θ → θ + π (p, m odd and a, c even under τ → τ + Δ/2), so "one period" is π; the issue's 2π is its square. | checked symbolically | `solver/lowd_sonic/derive_characteristics.py`, `notes/LOW_D_RETURN_MAP.md` |
| #1202: trend of the minimum drift with D (step 3) | It does not head to zero: from D 3.05 to 3.031 the valley point's backward drift falls from 0.2410 to 0.2333 over π (−3%) and from 0.6175 to 0.6017 over 2π. Linear fits put the zero at D 2.46 (π; 2.42 to 2.49 over the four subsets) and 2.32 (2π; 2.29 to 2.35); quadratic fits at 2.50 to 2.85 (π) and 2.73 to 2.82 (2π). Every zero, over all these fit choices, is below D = 3, where the family ends, after an extrapolation of 0.2 to 0.7 in D from a range of 0.02. The least θ-mean of c − x on the valley segment (#1153's warning) falls from 0.0279 to 0.0260; its linear zero is at D 2.74 to 2.79. | spread over fit choices (linear and quadratic, all states, D ≤ 3.0425, per M) | numerical evidence |
| #1202: control above D_c | D 3.05 and 3.045 give the same maps as the states below the closing, to 1.5% (0.2410 and 0.2386 against 0.2376 at 3.0425 over π). The oval does not change the drift: it is too small. | | |
| #1202: acceptance controls | The planted closed ray in a synthetic c(x, θ) is found to 1e-6 at all four phases in both directions, and a ray moved outside the domain is missed (24 cases pass; `--mutate=sign` and `--mutate=omega` fail all 24). A closed ray planted in the real D 3.0425 field is found at x*(θ₀) to 2e-5 at every phase and the moved-off one is not (`--mutate=sign` fails 12). | | pass |
| #1202: step 4, the causality argument | **Does not hold as a causality argument.** It needs A3 (every null ray ending at the singular point P lies on the boundary of the causal past of P), which is not shown and is not a theorem at a singular point. What holds exactly: a closed ray must meet the set c ≤ x; above D* the only closed ray is x = 1. Section 2.5. | | sketch, each assumption named |

## 1. #1199: Taylor discs in the warped chart

### 1.1 What each number is

| name | meaning | kind |
|---|---|---|
| warped chart | x = ξ + h(θ)β(ξ) on [0.01, 0.02], β = 16u²(1 − u)², u = (ξ − 0.01)/0.01, h′ = A(φ − ⟨φ⟩), φ = exp(κ(cos 2(θ − θ_v) − 1)), A = 1.45e-3, κ = 5.5 (the stored tilted states carry A, κ and the valley index iv in their meta; for the x-chart states at D 3.045 I used hp's recipe, iv at the node 0.01). This is #1153's chart (`notes/LOW_D_CONTINUE.md` section 3, `hp/i1153/pilot.py` on `wip/i1153-pilot`). `notes/LOW_D_SONIC.md`'s warp (x = ζ + b(ζ)φ(θ), b = sin²) is a different map and was not used: the stored states are in #1153's. | definition |
| physical points | the same numbers ξ_a = x_a as #1196's discs (nodes 0.01 and 0.02, the valley, the gap ladders 1e-3 to 1.5e-4 on both sides), plus 8 points ξ = 0.0125 to 0.016 across the valley, which are inside the oval at D 3.0425 and 3.04. The curve ξ = ξ_a is x = ξ_a + h(θ)β(ξ_a), not x = x_a, so the gap of the point changes: g_x = min_θ(c − x) on ξ = ξ_a, and g_p = min_θ(c − x + ωh′β), the p characteristic's slowness (the tilt's margin). | choice |
| R, φ | radius and direction of the disc of hp's fields (p, m, a, c on the θ grid, order K = 300, 200 in 62-digit runs): the two-term recurrence of #1196, least squares over orders K/2 to K, eight columns, smallest of the four fields. | **estimator**, not a bound |
| spread | the range of four estimators (two-term, Domb-Sykes on the sup norm, Domb-Sykes on the phase-free envelope, LS3): printed in the JSON as `estimator_spread` | **spread over estimator choices** |
| float64 / dd / qd | float64 recursion (`warp.py`, float64 Dm: its entries are accurate to 7.7e-12 only, from cot near π, not what limits R, section 1.6); double-double (32 digits, `mpw.py`, exact Dm from 80-digit cotangents, the stored states' both words); quad-double (62 digits) | arithmetic |
| marched states | float64: DOP853, rtol 1e-12 from the stored node (check: the node 0.02 to 1e-9 or better, section 1.3); double-double: Taylor steps of order 36 along hp's stored plan with the target inserted (x-chart states: an adaptive plan), checked against DOP853 at 3e-13 and against the stored node 0.02 by the chain control | measured |

### 1.2 States

| D | M | file | chart of the state | notes |
|---|---|---|---|---|
| 3.045 | 320, 384 | `~/out1193/data/raw_T82/lowDhm_x0.000157-0.975_D3.0450_M{320,384}.npz` | x chart | tilt designed by hp's recipe (A 1.45e-3) |
| 3.0425 | 320, 384 | `I1153-dh610/pilot/pilot_D3.0425_M{320,384}.npz` | tilted (converged, `tol` 1e-28) | min(c − x) = −3.53e-5 |
| 3.04 | 320 | `I1153-dh610/pilot/p5s_D3.0400_M320.npz` | tilted (converged, floor) | min(c − x) = −1.79e-4 |

The states D 3.035 and below, which exist in the raw-data repository, were used for #1202 only (section 2). #1199 asks for 3.045, 3.0425, 3.04.

### 1.3 Controls, with pass rules written before the real-data runs

Bars sit in each script's docstring (written before its first run on a state; the three that were changed are named in section 5).

| control | pass rule (written first) | result |
|---|---|---|
| chain of Taylor steps along hp's stored plan (`chain_check.py`, float64; `chain_dd.py`, double-double) | the stored node 0.02 to 1e-9 (float64, #1196's bar) and 1e-20 (dd); each mutation (`nochart`, `noxs`, `hflip`, `wsum`, `nh`) must exceed the bar | float64 1.2e-13 to 1.5e-13; dd 2.4e-30 to 2.7e-30; mutations 2.6e-5 to inf; my margin and gap against hp's JSON: equal (1.065112e-3 at ξ 0.014728, −3.545156e-5 at ξ 0.014023 for D 3.0425 M 320; 8.623456e-4 and −1.794503e-4 for D 3.04) |
| h = 0 equals hp's x-chart recursion (`h0_check.py`) | orders 0 to 4: 1e-8 (float64), 1e-11 (longdouble), and longdouble differences ≥ 100 times smaller (rounding); `--mutate=nh` must fail | 1.6e-10, 9.8e-14, ratios 2217, 1410, 1668; mutation 4.0e-1 |
| designed warp on an x-chart state, DOP853 march 0.01 → 0.02 (`march_check.py`) | #1153's K2 bars 1e-6 (M 320) and 1.5e-7 (M 384); `--mutate=nochart` must fail | 2.8e-8, 1.1e-9; mutation 4.5e-2 |
| every interval's marched end against the stored node, all 15 states (`retmap_data.py`) | ≤ 1e-8 | ≤ 5.2e-10 |
| estimators (`~/out1196/scripts/est_planted_1196.py`, rerun) | #1196's bars | ESTIMATOR CONTROLS PASS |
| interpolation | not a bar: halving the ξ grid changes the return maps by ≤ 4.0e-6 | |

| control | state | steps | worst relative error at node 0.02 | bar | verdict |
|---|---|---|---|---|---|
| f64 chain along hp's plan, mutate=none | D 3.04 M 320 | 841 | 1.26e-13 | 1e-09 | pass |
| f64 chain along hp's plan, mutate=none | D 3.0425 M 320 | 1409 | 1.21e-13 | 1e-09 | pass |
| f64 chain along hp's plan, mutate=hflip | D 3.0425 M 320 | 1409 | 9.78e-02 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=nh | D 3.0425 M 320 | 1409 | 4.85e-01 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=nochart | D 3.0425 M 320 | 1409 | inf | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=noxs | D 3.0425 M 320 | 1409 | 7.30e-02 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=wsum | D 3.0425 M 320 | 1409 | 2.62e-05 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=none | D 3.0425 M 384 | 1512 | 1.48e-13 | 1e-09 | pass |
| dd chain (K 36) along hp's plan, mutate=none | D 3.04 M 320 | 841 | 2.38e-30 | 1e-20 | pass |
| dd chain (K 36) along hp's plan, mutate=nochart | D 3.04 M 320 | 841 | nan (non-finite) | 1e-20 | fails (as a mutation must) |
| dd chain (K 36) along hp's plan, mutate=none | D 3.0425 M 320 | 1409 | 2.71e-30 | 1e-20 | pass |
| dd chain (K 36) along hp's plan, mutate=none | D 3.0425 M 384 | 1512 | 2.36e-30 | 1e-20 | pass |
| DOP853 march in the designed warp (A 0.00145), mutate=none | D 3.045 M 320 | - | 2.76e-08 | 1.0e-06 | pass |
| DOP853 march in the designed warp (A 0.00145), mutate=none | D 3.045 M 384 | - | 1.06e-09 | 1.5e-07 | pass |
| DOP853 march in the designed warp (A 0.00145), mutate=nochart | D 3.045 M 384 | - | 4.46e-02 | 1.5e-07 | fails (as a mutation must) |

### 1.4 Discs at the same points in both charts (float64)

The x-chart column is the same code with A = 0 (it reproduces #1196's radii: e.g. 4.638e-6 at the D 3.045 valley), marched in x from the same nodes. Where the x chart's march meets x = c it fails, as it must.

| D | M | points in the band, warped / x chart | min g_p (warped) | min g_x on the warped curves (negative: inside the oval) | smallest R, warped chart | smallest R, x chart | R_w omega / g_p: min, median, max | R_x omega / g_x: min, median, max |
|---|---|---|---|---|---|---|---|---|
| 3.045 | 384 | 19 / 19 | 1.232e-03 | +1.110e-04 | 4.419e-05 (right gap 2.0e-04) | 4.638e-06 (valley) | 0.080, 0.092, 0.097 | 0.093, 0.103, 0.113 |
| 3.045 | 320 | 19 / 19 | 1.257e-03 | +1.107e-04 | 5.525e-05 (valley) | 5.679e-06 (valley) | 0.096, 0.113, 0.116 | 0.113, 0.127, 0.138 |
| 3.0425 | 320 | 18 / 16 | 1.074e-03 | -3.532e-05 | 4.720e-05 (xi 0.0140) | 2.446e-06 (xi 0.0135) | 0.097, 0.113, 0.125 | 0.113, 0.126, 0.149 |
| 3.0425 | 384 | 18 / 16 | 1.112e-03 | -3.529e-05 | 3.997e-05 (xi 0.0145) | 1.971e-06 (xi 0.0135) | 0.083, 0.091, 0.102 | 0.093, 0.103, 0.120 |
| 3.04 | 320 | 18 / 14 | 8.680e-04 | -1.686e-04 | 3.841e-05 (xi 0.0140) | 5.985e-06 (xi 0.0150) | 0.097, 0.113, 0.123 | 0.112, 0.125, 0.139 |

Direction and estimators over the band discs (nodes excluded; `results/discsw_*.json`, `results/ddd_*.json`): the pair is at ±i in both charts and both arithmetics, as in #1196.

| chart, arithmetic | discs | φ (rad), range and median | sign flips per order | the four estimators, max/min: median and largest |
|---|---|---|---|---|
| warped, float64 | 92 | 1.557 to 1.622, median 1.568 | 0.49 to 0.52 | 1.10, 1.15 |
| x, float64 | 84 | 1.540 to 1.628, median 1.572 | 0.49 to 0.52 | 1.06, 1.12 |
| warped, double-double | 92 | 1.546 to 1.664, median 1.571 | 0.49 to 0.52 | 1.08, 1.24 |
| x, double-double | 84 | 1.521 to 1.693, median 1.572 | 0.49 to 0.53 | 1.13, 1.41 |

Selected rows (all rows, all five states: `tables/F64_warped_vs_x.md`):

### D 3.0425, M 320 (A 0.00145, kappa 5.5, iv 7)

| point | xi | g_x = min(c - x) on xi = const | g_p = min(c - x + omega x_th) | R warped | R x chart (same code, A=0) | R x chart (#1196) | R warped / R x | R_w omega / g_p | R_x omega / g_x |
|---|---|---|---|---|---|---|---|---|---|
| node 0.01 | 0.010000 | +2.045e-03 | 2.045e-03 | 9.192e-05 | 9.031e-05 | 9.031e-05 | 1.0 | 0.116 | 0.114 |
| node 0.02 | 0.020000 | +1.300e-02 | 1.300e-02 | 6.370e-04 | 6.292e-04 | 6.292e-04 | 1.0 | 0.127 | 0.125 |
| left gap 1.0e-03 | 0.011435 | +9.927e-04 | 1.696e-03 | 6.342e-05 | 4.358e-05 | 4.020e-05 | 1.5 | 0.097 | 0.113 |
| left gap 5.0e-04 | 0.012292 | +4.788e-04 | 1.625e-03 | 6.127e-05 | 2.285e-05 | 2.048e-05 | 2.7 | 0.098 | 0.118 |
| left gap 3.0e-04 | 0.012718 | +2.731e-04 | 1.517e-03 | 6.264e-05 | 1.439e-05 | 1.314e-05 | 4.4 | 0.107 | 0.124 |
| left gap 2.0e-04 | 0.012971 | +1.713e-04 | 1.442e-03 | 6.216e-05 | 9.896e-06 | 9.009e-06 | 6.3 | 0.112 | 0.128 |
| left gap 1.5e-04 | 0.013114 | +1.213e-04 | 1.398e-03 | 5.720e-05 | 7.551e-06 | 7.181e-06 | 7.6 | 0.106 | 0.130 |
| right gap 1.0e-03 | 0.016220 | +1.276e-03 | 1.685e-03 | 8.067e-05 | 4.540e-05 | 4.074e-05 | 1.8 | 0.124 | 0.118 |
| right gap 5.0e-04 | 0.015697 | +6.942e-04 | 1.304e-03 | 5.841e-05 | 2.380e-05 | 2.125e-05 | 2.5 | 0.116 | 0.123 |
| right gap 3.0e-04 | 0.015403 | +4.479e-04 | 1.176e-03 | 5.168e-05 | 1.466e-05 | 1.444e-05 | 3.5 | 0.114 | 0.127 |
| right gap 2.0e-04 | 0.015216 | +3.196e-04 | 1.121e-03 | 5.080e-05 | 1.013e-05 | 9.059e-06 | 5.0 | 0.117 | 0.131 |
| right gap 1.5e-04 | 0.015105 | +2.542e-04 | 1.099e-03 | 4.890e-05 | 7.817e-06 | 7.730e-06 | 6.3 | 0.115 | 0.135 |
| xi 0.0125 | 0.012500 | +3.734e-04 | 1.576e-03 | 6.738e-05 | 1.838e-05 | - | 3.7 | 0.111 | 0.120 |
| xi 0.0130 | 0.013000 | +1.605e-04 | 1.433e-03 | 6.009e-05 | 9.414e-06 | - | 6.4 | 0.109 | 0.129 |
| xi 0.0135 | 0.013500 | +1.829e-05 | 1.281e-03 | 5.281e-05 | 2.446e-06 | - | 21.6 | 0.107 | 0.149 |
| xi 0.0140 | 0.014000 | -3.532e-05 | 1.151e-03 | 4.720e-05 | march fails (meets x = c) | - | - | 0.106 | - |
| xi 0.0145 | 0.014500 | +1.859e-05 | 1.074e-03 | 4.790e-05 | march fails (meets x = c) | - | - | 0.116 | - |
| xi 0.0150 | 0.015000 | +1.984e-04 | 1.083e-03 | 4.901e-05 | 5.766e-06 | - | 8.5 | 0.117 | 0.138 |
| xi 0.0155 | 0.015500 | +5.222e-04 | 1.212e-03 | 5.374e-05 | 1.747e-05 | - | 3.1 | 0.115 | 0.126 |
| xi 0.0160 | 0.016000 | +1.008e-03 | 1.499e-03 | 7.252e-05 | 3.447e-05 | - | 2.1 | 0.125 | 0.117 |

### 1.5 The A-scan: the same solution, different charts

At a fixed state and point, only A changes. If the pair were the solution's, R would not depend on A. It follows the margin:

### D 3.045, M 384 (A0 = 0.00145)

| xi | A / A0 | A | g_x = min(c - x) on xi = const | g_p (margin) | R | R omega / g_p | R omega / g_x |
|---|---|---|---|---|---|---|---|
| 0.01446 | 0.00 | 0 | +1.060e-04 | 1.060e-04 | 4.640e-06 | 0.112 | 0.112 |
| 0.01446 | 0.25 | 0.000362 | +1.061e-04 | 5.845e-04 | 2.216e-05 | 0.097 | 0.536 |
| 0.01446 | 0.50 | 0.000725 | +1.071e-04 | 9.217e-04 | 3.382e-05 | 0.094 | 0.811 |
| 0.01446 | 1.00 | 0.00145 | +1.110e-04 | 1.297e-03 | 4.679e-05 | 0.093 | 1.083 |
| 0.01446 | 2.00 | 0.0029 | +1.288e-04 | 1.508e-03 | 5.127e-05 | 0.087 | 1.022 |
| 0.01446 | 4.00 | 0.0058 | +2.164e-04 | 1.216e-03 | 4.282e-05 | 0.090 | 0.508 |
| 0.01446 | 8.00 | 0.0116 | march fails: the curve meets x = c | | | | |
| 0.01350 | 0.00 | 0 | +2.545e-04 | 2.545e-04 | 1.014e-05 | 0.102 | 0.102 |
| 0.01350 | 0.25 | 0.000362 | +2.471e-04 | 7.539e-04 | 2.784e-05 | 0.095 | 0.289 |
| 0.01350 | 0.50 | 0.000725 | +2.400e-04 | 1.133e-03 | 4.021e-05 | 0.091 | 0.430 |
| 0.01350 | 1.00 | 0.00145 | +2.251e-04 | 1.571e-03 | 5.401e-05 | 0.088 | 0.616 |
| 0.01350 | 2.00 | 0.0029 | +1.959e-04 | 1.857e-03 | 6.251e-05 | 0.086 | 0.820 |
| 0.01350 | 4.00 | 0.0058 | +1.433e-04 | 1.657e-03 | 4.869e-05 | 0.075 | 0.873 |
| 0.01350 | 8.00 | 0.0116 | +1.108e-04 | 4.311e-04 | 1.250e-05 | 0.074 | 0.290 |

Over A/A₀ in [0.25, 4]: g_p changes by ×2.0 to ×3.1 and R by ×1.7 to ×2.8 in all eight scans (2 points × 4 states), R·ω/g_p between 0.075 and 0.121 (`scripts/tab_ascan.py`; a measurement, no bar was set in advance). At A = 8 A₀ the margin falls again (the tilt overshoots) and R falls with it (0.092 to 0.165 in R·ω/g_p). The other three scans are in `tables/F64_ascan.md`.

### 1.6 Double-double and 62-digit discs

Double-double: the recursion of `mpw.py` on the dd stored nodes and on dd-marched points (order-36 Taylor steps along hp's plan, 0.28 s per step), K = 300.

| D | M | R_w omega/g_p over the band points: min, median, max | R_x omega/g_x: min, median, max | R_w / R_x: min .. max | smallest R, warped (dd) | smallest R, x chart (dd) |
|---|---|---|---|---|---|---|
| 3.045 | 384 | 0.102, 0.111, 0.119 | 0.129, 0.155, 0.170 | 1.3 .. 10.5 | 5.457e-05 | 5.306e-06 |
| 3.045 | 320 | 0.104, 0.115, 0.145 | 0.152, 0.188, 0.209 | 1.2 .. 8.7 | 5.727e-05 | 6.573e-06 |
| 3.0425 | 320 | 0.111, 0.121, 0.139 | 0.116, 0.152, 0.213 | 1.3 .. 22.6 | 5.055e-05 | 2.496e-06 |
| 3.0425 | 384 | 0.102, 0.111, 0.119 | 0.111, 0.134, 0.248 | 1.0 .. 23.9 | 4.805e-05 | 2.273e-06 |
| 3.04 | 320 | 0.103, 0.118, 0.136 | 0.116, 0.170, 0.212 | 1.2 .. 7.3 | 3.945e-05 | 6.959e-06 |

At the nodes the state is the same in both charts and g_p = g:

| D | M | node | chart | R (f64) | R (dd) | dd / f64 | R omega / g (dd) |
|---|---|---|---|---|---|---|---|
| 3.045 | 384 | 0.01 | warped | 9.9159e-05 | 9.9893e-05 | 1.01 | 0.109 |
| 3.045 | 384 | 0.02 | warped | 4.7052e-04 | 4.6768e-04 | 0.99 | 0.111 |
| 3.045 | 384 | 0.01 | x | 1.0035e-04 | 1.3504e-04 | 1.35 | 0.147 |
| 3.045 | 384 | 0.02 | x | 4.7030e-04 | 8.0186e-04 | 1.70 | 0.191 |
| 3.045 | 320 | 0.01 | warped | 1.0443e-04 | 1.0443e-04 | 1.00 | 0.114 |
| 3.045 | 320 | 0.02 | warped | 5.3669e-04 | 5.3627e-04 | 1.00 | 0.127 |
| 3.045 | 320 | 0.01 | x | 1.1862e-04 | 1.6048e-04 | 1.35 | 0.175 |
| 3.045 | 320 | 0.02 | x | 5.3430e-04 | 8.0155e-04 | 1.50 | 0.190 |
| 3.0425 | 320 | 0.01 | warped | 9.1915e-05 | 9.2079e-05 | 1.00 | 0.117 |
| 3.0425 | 320 | 0.02 | warped | 6.3697e-04 | 6.3700e-04 | 1.00 | 0.127 |
| 3.0425 | 320 | 0.01 | x | 9.0314e-05 | 9.0384e-05 | 1.00 | 0.114 |
| 3.0425 | 320 | 0.02 | x | 6.2915e-04 | 1.1148e-03 | 1.77 | 0.222 |
| 3.0425 | 384 | 0.01 | warped | 8.7399e-05 | 8.6549e-05 | 0.99 | 0.110 |
| 3.0425 | 384 | 0.02 | warped | 5.4088e-04 | 5.4167e-04 | 1.00 | 0.108 |
| 3.0425 | 384 | 0.01 | x | 8.5529e-05 | 8.6353e-05 | 1.01 | 0.109 |
| 3.0425 | 384 | 0.02 | x | 5.3598e-04 | 9.5458e-04 | 1.78 | 0.190 |
| 3.04 | 320 | 0.01 | warped | 7.6365e-05 | 7.6362e-05 | 1.00 | 0.115 |
| 3.04 | 320 | 0.02 | warped | 7.5388e-04 | 7.5397e-04 | 1.00 | 0.127 |
| 3.04 | 320 | 0.01 | x | 7.7283e-05 | 7.7278e-05 | 1.00 | 0.117 |
| 3.04 | 320 | 0.02 | x | 7.7919e-04 | 1.2962e-03 | 1.66 | 0.218 |

Two things in this table are not what I expected, and I report them as found. (1) The warped-chart radius at a node is the float64 value to 1% in every case, while the x-chart radius is 1.00 or 1.35 to 1.78 times its float64 value, depending on the node. (2) At the same node and the same data the two charts' radii differ by up to 1.76×. Since the charts differ by O(h(ξ − ξ_node)²) ~ 1e-6 there, a solution singularity at distance R would appear at the same distance in both. So the radii are properties of each chart's discrete recursion on these data. The chart's own rounding is not the cause: replacing hp's float64 h, h′ (which differ from their closed forms by up to 4.3e-19 and 1.3e-18, white across the harmonics) by closed forms evaluated in dd gives the same R to 5 digits (`chart_noise_test.py`, logs `chart_noise_test_*.log`; its pass rule, written first, was "if the chart's rounding limits R, R(exact) is within 10% of R(x chart) and above R(float64 h) by 10%; otherwise the three agree within 10%": neither branch held, the first because R(exact) = R(float64 h), the second because the x chart differs).

62-digit (quad-double) discs on the same stored dd data, K = 200, against dd at K = 200 (same estimator window) and at K = 300:

| D | M | point | chart | R qd (K 200) | R dd (K 200) | qd / dd, same K | R dd (K 300) | R omega / g (qd) | estimator range (qd) |
|---|---|---|---|---|---|---|---|---|---|
| 3.045 | 320 | node 0.01 | warped | 1.0475e-04 | 1.0475e-04 | 1.0000 | 1.0443e-04 | 0.114 | 1.05e-04 .. 1.38e-04 |
| 3.045 | 320 | node 0.01 | x | 1.6076e-04 | 1.6076e-04 | 1.0000 | 1.6048e-04 | 0.175 | 1.03e-04 .. 1.61e-04 |
| 3.045 | 384 | node 0.01 | warped | 9.5229e-05 | 9.5229e-05 | 1.0000 | 9.9893e-05 | 0.104 | 9.52e-05 .. 1.23e-04 |
| 3.045 | 384 | valley | warped | 5.1086e-05 | 5.1086e-05 | 1.0000 | 5.5974e-05 | 0.101 | 5.11e-05 .. 7.32e-05 |
| 3.045 | 384 | node 0.01 | x | 1.3565e-04 | 1.3565e-04 | 1.0000 | 1.3504e-04 | 0.148 | 8.87e-05 .. 1.36e-04 |
| 3.045 | 384 | valley | x | 4.9523e-06 | 4.9523e-06 | 1.0000 | 5.3056e-06 | 0.120 | 4.95e-06 .. 6.15e-06 |

The 62-digit radius equals the double-double one at the same K to four digits in every case: the dd arithmetic is converged for these discs, and what is left is the data (double-double, residuals 1e-28, so "exact on the stored data" as in #1196's 50-digit runs, not a 50-digit solution), the estimator's window (K 200 against 300: ≤ 5%) and M. The x chart's lift over float64 (1.35 at node 0.01 of D 3.045) is therefore not an arithmetic effect beyond double-double. Marching in quad-double costs 1.2 µs per element operation here (hours per march), so the interior points are double-double data.

M dependence at the node 0.01 of D 3.045 (dd, K 300): warped 1.0443e-4 (M 320) and 9.989e-5 (M 384), −4.4% for +20% in M; x chart 1.6048e-4 and 1.3504e-4, −16%. Neither is M-converged; the x chart's falls roughly as 1/M, the warped chart's much less.

### 1.7 The verdict and what it rests on

**The pair is the chart's.** Three facts, each from a different test:

1. *Same points, two charts* (sections 1.4 and 1.6): the warped radius at the valley is ×10 the x chart's, ×22 at ξ = 0.0135 of D 3.0425 (x chart, g = 4.25e-5: 2.45e-6; warped, margin 1.28e-3: 5.28e-5, float64), and finite (≥ 3.8e-5 float64, ≥ 3.9e-5 dd) inside the oval, where the x chart's march fails. R_w/R_x tracks g_p/g_x (valley, D 3.045 M 384, float64: 10.1 against 11.7).
2. *Same solution, A varied* (section 1.5): R follows g_p over a factor 14 in g_p.
3. *R·ω/g is flat along each chart's ladder*: warped 0.10 to 0.12 (dd, g_p from 1.1e-3 to 2.0e-3), x chart 0.11 to 0.25 (dd, g from 2.4e-3 down to 4.3e-5), with no fall toward the closing.

So the pair's distance is (a constant of order 0.1 to 0.2) × the p characteristic's slowness g/ω in the chart used. In the x chart the slowness goes to 0 at the closing, and so does R; in the warped chart it stays near 1e-3.

**What it does not say.** The constant 0.1 to 0.2 is not the solution's (section 1.6: chart-dependent by up to 1.76× at one node). No radius is converged in M or independent of the arithmetic. R is an estimator on 300 Taylor coefficients of a discrete system, not a bound. A solution singularity at distance below about 4e-5 in ξ from the valley, if there is one, would be hidden by the pair of the discretization. So: the closing is **not shown to come from a solution singularity reaching the real axis**; the pair that #1196 read as that approach is the chart's slowness times a constant.

### 1.8 What could not be done

- **Quad-double (62-digit) marching, and 62-digit discs at all points.** Cost (1.2 µs per element operation; one disc takes 6.5 minutes at M 384, K 200; a march of 1000 steps would take hours). Six discs at D 3.045 (node 0.01 at M 320 and M 384, both charts; the valley at M 384, both charts) were run (section 1.6); the other points are double-double or float64. The valley at M 320 and the points of D 3.0425 and 3.04 were not run at 62 digits.
- **A converged radius** (M ≥ 512, exact states of the discrete system): the stored states have residuals 1e-28.
- **D 3.035 and below in the warped chart:** not asked, not run.
- **hp's own kernel Taylor coefficients:** hp cannot be built here; my recursion reproduces hp's stored nodes to 2.4e-30 (dd) and 1.2e-13 (float64).
- **Raw output in the raw-data repository:** no credentials.

## 2. #1202: the characteristic return map below D 3.0431

### 2.1 Step 1: the derivation (`notes/LOW_D_RETURN_MAP.md`, `solver/lowd_sonic/derive_characteristics.py`)

Eight sympy checks in four groups (log `logs/derive.log`, exit 0), and three mutations that each exit 1 (`logs/derive_mutations.log`):

| check | result |
|---|---|
| (a) principal symbol of hp's system (`hp/src/model.rs` header): det S = 2x⁴k_x²(k_x(x − c) + ωk_θ)(k_x(x + c) + ωk_θ) | characteristic curves dx/dθ = (x − c)/ω (p), (x + c)/ω (m); a and c carry no θ derivative (θ = const lines) |
| (b) the metric ds² = −α²dt² + a²dr² + r²dΩ with t = −e^{−τ}, r = xe^{−τ}, c = α/a (`solver/dss.py`) | radial null directions dx/dτ = x − c (ingoing, dr/dt = −α/a), x + c (outgoing): p's rays are ingoing |
| (c) the wave equation □φ = 0 gives p_τ + (x − c)p_x = c_x p − cp/x + nc(p + m)/(2x), and the m equation | identically, with x c_x = G only substituted afterwards |
| (d) the warped chart: dξ/dθ = [(x − c)/ω − x_θ]/x_ξ = −(c − x + ωx_θ)/(ωx_ξ) | ξ = const is non-characteristic where #1153's margin c − x + ωx_θ is positive |
| mutations: n c → (n − 1)c; slope sign flipped; null direction x + c in place of x − c | (c) fails; (a) fails; (b) fails |

Self-similarity: p, m are odd and a, c even under τ → τ + Δ/2 (`solver/dss.py` docstring; hp's `dmat_odd` is the folded matrix for f(θ + π) = −f(θ)). So c has period π in θ, the rays' equation is π-periodic, and the metric's self-similarity is θ → θ + π; Δ is the period of the scalar field. A closed ray over π is closed over 2π; the converse fails for period-2 rays, which I do not exclude separately (the 2π map is the π map squared).

### 2.2 Controls (pass rules written first; `retmap_planted.py`, `retmap_plant_real.py`, `retmap_horizon.py`)

| control | pass rule | result |
|---|---|---|
| planted closed ray in a synthetic c on the grid and ω of D 3.045 M 384: c = ξ − ωx*′ + k(ξ − x*) + δ, x* = 0.0143 + 0.002 sin 2θ, k 0.3, through the same `CField`, `orbit`, `scan` | δ = 0: sign change at x*(θ₀) to 1e-6, all 4 phases, both directions; δ = 0.003: at x*(θ₀) − δ/k; δ = 0.02: none in [0.002, 0.04], and P equal to the analytic map | 24 of 24; max \|P − analytic\| 1.2e-13; `--mutate=sign` and `--mutate=omega` fail 24 of 24 |
| the same ray planted in the real D 3.0425 M 320 field (a Gaussian of width 0.004 in x around x*) | backward map: a sign change within 2e-5 of x*(θ₀) at all 4 phases; moved off (δ 0.01): none and P > 0; the real field: none and P > 0 | pass (the plant makes a second, unstable closed ray near x* − 1e-3, listed); `--mutate=sign` fails 12 |
| the light cone x = 1, c = 1, is a closed ray | forward map over π for x₀ in [0.90, 0.97]: fitted P(1) below 1% of \|P(0.9)\| | 1.0e-3 (D 3.045), 9.9e-4 (3.0425), 9.4e-4 (3.031); under `--mutate=sign` the rays leave the grid |
| marching grid | every stored interval's marched end against the stored node ≤ 1e-8; thinned grid changes P by ≤ 4.0e-6 | 5.2e-10; 4.0e-6 |
| hp's `mean_min` | the least θ-mean of c − x on the segment equals hp's JSON value | 0.027031 and 0.026763 against hp's 0.027031 and 0.026763 |

### 2.3 Results

The valley window is x₀ in [0.0125, 0.0165] (the oval's x extent plus margin); four phases θ₀ = 0, π/4, π/2, 3π/4; maps over π and over 2π. "Forward" is θ increasing (the rays fall inward, dx/dθ = (x − c)/ω < 0 where c > x); "backward" is θ decreasing. The minimum sits at the window's lower edge, x₀ = 0.0125: P grows with x₀. The valley point is the grid point of the minimum of c − x on the segment, at its own angle.

| D | M | tilt A | min(c - x) on the band | min over the band of <c - x>_theta | backward, x0 in [0.0125, 0.0165]: min P over pi (x0, phase) | min P over 2 pi | forward: rays that complete the period, over pi / over 2 pi (of N) | forward: theta at the axis, min / median / max | valley point (x, theta): P over pi, backward |
|---|---|---|---|---|---|---|---|---|---|
| 3.05 | 384 | none | +3.812e-04 | 0.0279 | 0.1450 (0.0125, 0.79) | 0.5492 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.45 / 1.30 / 2.31 | 0.2410 at (0.01500, 0.205) |
| 3.045 | 320 | none | +1.060e-04 | 0.0273 | 0.1478 (0.0125, 0.79) | 0.5490 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.48 / 1.34 / 2.34 | 0.2393 at (0.01445, 0.216) |
| 3.045 | 384 | none | +1.061e-04 | 0.0273 | 0.1478 (0.0125, 0.79) | 0.5490 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.48 / 1.34 / 2.34 | 0.2386 at (0.01445, 0.221) |
| 3.04315 | 320 | 0.00145 | +1.694e-06 | 0.0271 | 0.1491 (0.0125, 0.79) | 0.5490 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.49 / 1.35 / 2.35 | 0.2380 at (0.01426, 0.226) |
| 3.043 | 320 | 0.00145 | -6.804e-06 | 0.0271 | 0.1492 (0.0125, 0.79) | 0.5491 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.49 / 1.35 / 2.35 | 0.2383 at (0.01426, 0.226) |
| 3.0425 | 320 | 0.00145 | -3.532e-05 | 0.0270 | 0.1495 (0.0125, 0.79) | 0.5491 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.49 / 1.35 / 2.35 | 0.2376 at (0.01416, 0.226) |
| 3.0425 | 384 | 0.00145 | -3.529e-05 | 0.0270 | 0.1495 (0.0125, 0.79) | 0.5491 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.49 / 1.35 / 2.35 | 0.2382 at (0.01415, 0.221) |
| 3.04 | 320 | 0.00145 | -1.794e-04 | 0.0268 | 0.1515 (0.0125, 0.79) | 0.5493 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.50 / 1.37 / 2.37 | 0.2373 at (0.01385, 0.226) |
| 3.03875 | 320 | 0.00145 | -2.531e-04 | 0.0266 | 0.1526 (0.0125, 0.79) | 0.5494 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.51 / 1.38 / 2.37 | 0.2365 at (0.01375, 0.236) |
| 3.038 | 384 | 0.00145 | -2.976e-04 | 0.0266 | 0.1533 (0.0125, 0.79) | 0.5495 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.52 / 1.39 / 2.38 | 0.2360 at (0.01364, 0.237) |
| 3.036 | 384 | 0.00145 | -4.177e-04 | 0.0264 | 0.1554 (0.0125, 0.79) | 0.5499 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.53 / 1.40 / 2.39 | 0.2356 at (0.01338, 0.237) |
| 3.035 | 320 | 0.00145 | -4.790e-04 | 0.0263 | 0.1565 (0.0125, 0.79) | 0.5501 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.54 / 1.41 / 2.40 | 0.2348 at (0.01329, 0.245) |
| 3.033 | 384 | 0.00145 | -6.032e-04 | 0.0261 | 0.1590 (0.0125, 0.79) | 0.5507 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.55 / 1.43 / 2.41 | 0.2344 at (0.01302, 0.245) |
| 3.0325 | 320 | 0.00145 | -6.348e-04 | 0.0261 | 0.1597 (0.0125, 0.79) | 0.5509 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.55 / 1.43 / 2.41 | 0.2333 at (0.01298, 0.255) |
| 3.031 | 320 | 0.0025 | -7.310e-04 | 0.0260 | 0.1619 (0.0125, 0.79) | 0.5515 (0.0125, 0.79) | 0 of 108 (π), 0 of 108 (2π) | 0.56 / 1.44 / 2.42 | 0.2333 at (0.01280, 0.255) |

At the valley point, the forward ray reaches the axis (ξ below the first stored node 1.57e-4) after 1.500 to 1.509 rad at every state. The global scans (x₀ = 0.003 to 0.95, 40 points): forward P < 0 wherever defined (the ray survives the period only for x₀ ≳ 0.16 over π and x₀ ≳ 0.61 over 2π at D 3.0425), with min |P| = 0.064 at x₀ = 0.95 shrinking to 0 as x₀ → 1; backward P > 0 everywhere it is defined (x₀ ≤ 0.82; the grid ends at 0.975), min |P| over π = 0.073 to 0.101 (at x₀ = 0.003 or 0.82, depending on the phase) and over 2π = 0.146 at x₀ = 0.82 (D 3.0425; the other states within 0.144 to 0.147). No scan changes sign (`scripts/retmap_summ.py KEY`).

### 2.4 Step 3: trend with D

| D | M | gap at the valley | P_pi (backward) at the valley point | P_2pi (backward) | forward: theta at the axis from the valley point |
|---|---|---|---|---|---|
| 3.05 | 384 | +3.812e-04 | 0.24103 | 0.61751 | 1.509 |
| 3.045 | 320 | +1.060e-04 | 0.23927 | 0.61388 | 1.509 |
| 3.045 | 384 | +1.061e-04 | 0.23857 | 0.61344 | 1.504 |
| 3.04315 | 320 | +1.694e-06 | 0.23805 | 0.61211 | 1.504 |
| 3.043 | 320 | -6.804e-06 | 0.23827 | 0.61217 | 1.506 |
| 3.0425 | 320 | -3.532e-05 | 0.23764 | 0.61150 | 1.505 |
| 3.0425 | 384 | -3.529e-05 | 0.23823 | 0.61188 | 1.509 |
| 3.04 | 320 | -1.794e-04 | 0.23726 | 0.60985 | 1.509 |
| 3.03875 | 320 | -2.531e-04 | 0.23653 | 0.60865 | 1.505 |
| 3.038 | 384 | -2.976e-04 | 0.23602 | 0.60788 | 1.504 |
| 3.036 | 384 | -4.177e-04 | 0.23563 | 0.60641 | 1.508 |
| 3.035 | 320 | -4.790e-04 | 0.23480 | 0.60524 | 1.504 |
| 3.033 | 384 | -6.032e-04 | 0.23442 | 0.60371 | 1.508 |
| 3.0325 | 320 | -6.348e-04 | 0.23328 | 0.60263 | 1.500 |
| 3.031 | 320 | -7.310e-04 | 0.23334 | 0.60165 | 1.504 |

Fits of the valley point's backward drift against D (15 states; spread over fit choices):

| states | quantity | degree | slope dP/dD at D 3.03 | rms of fit | zero(s) in D |
|---|---|---|---|---|---|
| all 15 states (15) | P_pi | 1 | +0.4080 | 2.8e-04 | 2.459 |
| all 15 states (15) | P_pi | 2 | +0.4303 | 2.8e-04 | 3.707, 2.729 |
| all 15 states (15) | P_2pi | 1 | +0.8435 | 2.6e-04 | 2.317 |
| all 15 states (15) | P_2pi | 2 | +0.9669 | 1.8e-04 | 3.423, 2.789 |
| D <= 3.0425 (below the closing) (10) | P_pi | 1 | +0.4182 | 2.9e-04 | 2.473 |
| D <= 3.0425 (below the closing) (10) | P_pi | 2 | +0.4776 | 2.9e-04 | 3.327, 2.846 |
| D <= 3.0425 (below the closing) (10) | P_2pi | 1 | +0.8813 | 2.2e-04 | 2.348 |
| D <= 3.0425 (below the closing) (10) | P_2pi | 2 | +1.0060 | 1.9e-04 | 3.352, 2.821 |
| M 384 only (6) | P_pi | 1 | +0.3826 | 2.3e-04 | 2.421 |
| M 384 only (6) | P_pi | 2 | +0.3163 | 2.1e-04 | none |
| M 384 only (6) | P_2pi | 1 | +0.8076 | 1.7e-04 | 2.285 |
| M 384 only (6) | P_2pi | 2 | +0.8900 | 1.4e-04 | 3.581, 2.727 |
| M 320 only (9) | P_pi | 1 | +0.4292 | 2.6e-04 | 2.488 |
| M 320 only (9) | P_pi | 2 | +0.4293 | 2.6e-04 | 47.219, 2.495 |
| M 320 only (9) | P_2pi | 1 | +0.8775 | 2.0e-04 | 2.345 |
| M 320 only (9) | P_2pi | 2 | +0.9734 | 1.7e-04 | 3.435, 2.786 |

The quadratic fits' second roots at 3.3 to 3.7 lie above the data, where the control states D 3.045 and 3.05 have P = 0.24: they are extrapolations of a parabola, not predictions. The tilt-free quantity #1153 watches:

| states | degree | mean at D 3.05 -> 3.031 (fit) | zero(s) in D |
|---|---|---|---|
| all 15 (15) | 1 | 0.0278 -> 0.0259 | 2.77 |
| all 15 (15) | 2 | 0.0279 -> 0.0260 | none |
| D <= 3.0425 (10) | 1 | 0.0277 -> 0.0260 | 2.74 |
| D <= 3.0425 (10) | 2 | 0.0280 -> 0.0260 | none |
| M 384 (6) | 1 | 0.0279 -> 0.0259 | 2.79 |
| M 384 (6) | 2 | 0.0279 -> 0.0260 | none |
| M 320 (9) | 1 | 0.0277 -> 0.0260 | 2.75 |
| M 320 (9) | 2 | 0.0280 -> 0.0260 | none |

### 2.5 Step 4: the causality argument (sketch; `notes/LOW_D_RETURN_MAP.md` section 3)

What holds (item 1 *proved* from the slope of section 2.1; items 2 and 3 *numerical evidence* on the states):

1. Along any ray, x(θ₀ + π) − x(θ₀) = −(1/ω)∫(c − x)dθ along the ray. A closed ray satisfies ∮(c − x)dθ = 0, so it lies on c = x or meets Σ = {c ≤ x}.
2. Above D* (3.0431) Σ is empty on the stored states for x ≤ 0.975 (min c − x on the grid: 3.8e-4 at D 3.05, 1.06e-4 at 3.045, 1.7e-6 at 3.04315, 1.7e-2 at x = 0.975; the horizon series beyond is not examined): **the only closed ray is the light cone x = 1** (c = 1 there). *Numerical evidence.*
3. Below D* a closed ray with x* < 1 must thread the oval. The data: the oval has c − x ≥ −7.3e-4 (D 3.031) and a ray leaves the valley within about 1.5 rad.

The issue's argument (a closed ray is a null curve invariant under the self-similarity, ending at the singular point P, a "second past light cone", which causality forbids) needs:

| | assumption | status |
|---|---|---|
| A1 | the solution is regular for t < 0 with a regular centre (a ≥ 1, c finite) | holds on the stored states (min a = 1.00009 on the D 3.0425 state) |
| A2 | P is the endpoint of the centre and of the cone x = 1, and x = 1 lies on the boundary of J⁻(P) | holds by the gauge c(τ, 1) = 1 |
| A3 | every null ray ending at P lies on ∂J⁻(P): one past null cone | **not shown; not a theorem at a singular point**: the metric is singular at P, so J⁻(P) is not defined the way it is at a regular point |
| A4 | a closed ray with x* < 1 would be a second cone, so ∂J⁻(P) would have two nested cones | follows from A3 only |

Without A3 a closed ray is not a causal contradiction: the rays below it reach the centre before P, those between it and the cone stay between; Raychaudhuri's equation along it (R_kk = 2n(k·∂φ)² ≥ 0) makes r reach 0 in finite affine parameter, which is consistent with ending at P. Causality excludes only closed rays with x* > 1 (no ray ends at P outside the cone). **So step 4 does not hold as a causality argument.** What excludes closed rays with x* < 1 is item 2 above (above D*) and the return map (below D*, down to D 3.031), not causality.

### 2.6 What could not be done

- **The forward return map from the valley:** undefined (the rays reach the axis): the issue's x(2π) − x₀ exists only backward.
- **A proof below D = 3.031.** The states stop there (D 3.030's solve was not completed in #1153); the trend is an extrapolation.
- **Closed rays that are not on the π or 2π return maps:** a closed ray of period 2π with no π-periodic partner would be a fixed point of the 2π map: the 2π map has no sign change either.
- **Period of the horizon control:** the light cone was tested over π only.

## 3. Discrepancies with the notes and the issues

1. **"x(2π)" in #1202 and "the τ circle" in `notes/LOW_D_BELOW.md` §2.1:** the metric's period is Δ/2 in τ (π in θ): `solver/dss.py` says p, m odd and a, c even under τ → τ + Δ/2, and `dmat_odd` folds f(θ + π) = −f(θ). hp's Δ is the scalar field's period. I report π and 2π.
2. **#1202's "return map x₀ ↦ x(2π) − x₀, its minimum over x₀":** forward it does not exist for rays through the valley (they reach the axis within 2.4 rad), so I report the backward map and the forward time to the axis.
3. **#1196's 50-digit radii "1.26 to 1.72 times the float64 ones, M-dependent":** reproduced in the x chart at the nodes (1.35, 1.50, 1.70; quad-double at D 3.045 node 0.01, M 384: 1.3565e-4 against dd 1.3504e-4: arithmetic-converged), but **not in the warped chart** (1.00 at all ten nodes), and not at the x chart's node 0.01 of the tilted states (1.00, three cases): the dd radius is the float64 one in 13 of the 20 node radii and 1.35 to 1.78 times it in the other 7 (all x chart). #1196 attributed the float64 radii to the arithmetic floor; for these data that holds in the x chart at some nodes only (section 1.6).
4. **#1196's step-3 float64 floor:** float64 D matrix in `solver/factored/fseries.py` (`dmat_odd`): entries accurate to only 7.7e-12 (max over entries, M 320) because cot((i − jj)π/N) is evaluated from a rounded argument near π. It does not limit R here (dd, exact D, gives the same node radii in the warped chart), but any float64 Taylor coefficient from `fseries.dmat_odd` carries it.
5. **`notes/LOW_D_SONIC.md` and #1153 have two different warped charts** (x = ζ + b(ζ)φ(θ), b = sin², and x = ξ + h(θ)β(ξ), β = 16u²(1 − u)²). #1199 says "the warped chart's map is in notes/LOW_D_SONIC.md and #1153's design": I used #1153's, the one of the stored states.
6. **hp's tilt carries rounding noise:** h and h′ are float64 FFT results, 1e-15 relative noise in every harmonic (max 4.3e-19 in h, 1.3e-18 in h′). hp treats them as exact, so the stored states solve that noisy chart; my dd chain reproduces them to 2.4e-30 only because it uses the same float64 h, h′. It does not change any radius (section 1.6).
7. **AGENTS.md "raw output goes to the raw-data repository":** not possible here (no credentials).
8. **#1153's `⟨c − x⟩_θ` "at least 0.0271":** 0.0271 at D 3.0431, 0.0270 at 3.0425 and falling to 0.0260 at D 3.031 (not constant).
9. **Numbers in `notes/LOW_D_RETURN_MAP.md` (new, uncommitted)** come from `~/out1199/results` and `~/out1199/tables`, which are not in the repository: before the note is committed they must go to the raw-data repository (`I1202-t5/`) with `retmap_*.py`, as AGENTS.md's rule on quoted numbers asks.

## 4. Commands

All from `~/w1199`, `PY=~/venv/bin/python`, every command `nice -n 10 $PY -W ignore -I`; scripts in `~/out1199/scripts/`.

| number | command | output |
|---|---|---|
| chain controls, float64 | `scripts/chain_check.py STATE.npz OUT.json [--mutate=nochart\|noxs\|hflip\|wsum\|nh]` | `results/chain_*.json`, `logs/chain_*.log` |
| chain controls, double-double | `scripts/chain_dd.py STATE.npz OUT.json [--mutate=nochart] --ckpt=FILE` | `results/chaindd_*.json` |
| h = 0 check | `scripts/h0_check.py T82/..._D3.0450_M384.npz 0.01 [--mutate=nh]` | `logs/h0_check2.log` |
| designed warp, DOP853 | `scripts/march_check.py STATE.npz OUT.json [--mutate=nochart]` | `results/march_*.json` |
| float64 discs, both charts | `scripts/run_discs_w.py STATE.npz KEY OUT.json [--A=0]`; table `scripts/tab_f64.py tables` | `results/discsw_*.json`, `tables/F64_*.md` |
| A-scan | `scripts/ascan.py STATE.npz OUT.json XI1,XI2 --As=0,0.25,0.5,1,2,4,8`; table `scripts/tab_ascan.py` | `results/ascan_*.json`, `tables/F64_ascan.md` |
| dd marches | `scripts/dd_march.py STATE.npz OUT.npz TARGETS [--side=left\|right] [--tilt=none]` | `data/ddm_*.npz` |
| dd and qd discs | `scripts/dd_discs.py STATE.npz KEY MARCH.npz,MARCH.npz OUT.json [--tilt=none] [--n=4 --K=200 --only=TAG]`; tables `scripts/tab_dd.py`, `tab_nodes.py`, `tab_qd.py`, `tab_chain.py` | `results/ddd_*.json`, `results/ddq_*.json`, `tables/DD_*.md`, `tables/QD_discs.md`, `tables/P1_controls.md` |
| chart noise | `scripts/chart_noise_test.py STATE.npz KEY` | `logs/chart_noise_test_*.log` |
| derivation | `$PY -I solver/lowd_sonic/derive_characteristics.py [--mutate=n\|slope\|null]` (sympy is in `~/venv` only) | `logs/derive.log`, `logs/derive_mutations.log` |
| c grids for the return map | `scripts/retmap_data.py STATE.npz data/rm_KEY.npz` (15 states: `scripts/states_list.txt`) | `data/rm_*.npz` |
| return maps | `scripts/retmap_run.py KEY results/rm_KEY.json [--thin=2]`; summary `scripts/retmap_summ.py KEY`; tables `scripts/retmap_tables.py tables`, `scripts/mean_trend.py` | `results/rm_*.json`, `tables/RM_*.md` |
| planted rays | `scripts/retmap_planted.py [--mutate=sign\|omega]`; `scripts/retmap_plant_real.py [--mutate=sign]`; `scripts/retmap_horizon.py` | `logs/retmap_planted*.log`, `logs/retmap_plant_real*.log`, `logs/retmap_horizon.log` |

## 5. What went wrong on the way (so that the numbers can be judged)

- **Bars I changed after a first run, before using the control on any result:** `h0_check.py` first asked 1e-10 over 60 orders; float64 coefficients are noise beyond order 5 (the two recursions differ by 100× more per order), so the bar became orders 0 to 4 with a longdouble comparison and a mutation (section 1.3). `retmap_plant_real.py`'s first run failed at phase 3π/4 because x*(3π/4) = 0.0123 lay outside my x₀ window [0.0125, 0.0165]; I widened the window to [0.0115, 0.0175] and kept the bars (`logs/retmap_plant_real_firstrun_window41.log`). Its first plant also mixed ξ and x; fixed.
- **Process limit:** a launch loop of mine started ten double-double marches at once (load 8) for about two minutes instead of four; I killed six and reran them through a queue of three.
- **A shell slip** (`path` is tied to `PATH` in zsh) broke one launch batch; it was rerun.
- **The estimator's K:** 62-digit discs use K = 200 and the dd discs K = 300; the comparison table gives both.
