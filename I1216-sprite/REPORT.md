# #1216: a costed plan to reach D 3.010 on the tilted chart (desk work; no runs of hp)

Sprite (Sonnet 5.5) for t5, 2026-12-05 17:03 to about 17:45 UTC. Nothing was committed, pushed or posted. `~/w1216` is untouched (clean). Everything is in `~/out1216`:
`scripts/` (every script is run as `~/venv/bin/python -I scripts/<name>.py`, absolute paths inside), the numbers in the CSVs and `.txt` files named below, and the pass rules,
amendments and clock times in Appendix A (`rules_and_amendments.md`). Inputs: the issues (11 API calls, unauthenticated), a blobless clone of the raw-data repository in `~/raw1216`
(read only; the states used are named in each table), and main's `hp/data`. At most one process at a time, under `nice -n 10`; the longest run took about 5 minutes.
**Status of every number: *numerical evidence* or *estimate*, as marked. No rigorous enclosure appears here.**

## 0. Verdicts

| # | verdict | kind | where |
|---|---|---|---|
| 1 | **Scenario (a) is the plan**, as #1209 reported. Scenario (b) is kept as a branch with a trigger (§7). | #1209's rule | §7 |
| 2 | **The chart's wall has a geometric cause I can measure: the node x = 0.01 enters the sonic oval at D_n = 3.0271 ± 0.0004.** G6(D) = min_θ (c − x) at node 0.01 falls linearly to zero: 2.13e-3 at D 3.04315, 5.35e-4 at 3.031, 3.96e-4 at 3.030 (the unconverged state). The tilt vanishes at the nodes, so any chart that keeps that node has margin ≤ G6 (true in 14 of 14 states). Fits on D ≥ 3.0325 put the zero at 3.0267 (linear), 3.0272 (quadratic), 3.0274 (power) (3.0269 to 3.0274 on D ≤ 3.0425 only) and predicted G6(3.030) within 1% to 7% of the stored state (3.93e-4 to 4.25e-4 against 3.96e-4). | estimate; spread over three fit choices; hold-out passed | §3.2 |
| 3 | The other markers of the wall sit within 0.003 of D_n: margin of the stored chart → 0 near 3.029 (9.2e-5 at 3.030 at A 2.5e-3); K3 of the start residual has a pole fit D_p = 3.0293 (leave-one-out 3.0287 to 3.0294, q 0.42; an exponential's squared residual is 330× larger); #1209's σ_min line zero 3.02995 (from the issue text; I could not verify the 20× fall, §8). I did **not** show that the near-null centre directions are caused by the node wall. | estimate; unproven link | §3.2, §8 |
| 4 | **The chart change to plan: re-node (delete the node at x = 0.01, tilt the merged segment [0.005, 0.02]) before D 3.028, and design h(θ) from the state's own profile** (existing `solver/lowd_sonic/band.design_phi` rule, adapted; the stored chart's h has fixed shape). On the stored D 3.031 state a designed h reaches margin 4.3e-4 (target 5e-4) with min x_ξ 0.75, against the chart's own 1.9e-4. A second, separate lever (deflating or freezing the near-null centre directions) is gated on one diagnostic, not assumed (§5). | design checked on one state; extrapolation is an estimate | §3.3, §5 |
| 5 | **Cost to D 3.010 on dh610 at M 320:** about 37 to 69 call-hours (5 Newton calls per D point), 22 to 41 with chord steps; 43 to 106 and 26 to 64 wall-hours at the logged yields of 0.86 to 0.65. About 0.45 (at 3.030) to 0.9 or 1.3 (at 3.010) D points per 0.001, i.e. 1.3 to 5.6 call-hours per 0.001. **The stored layout cannot be marched past about 3.028: no cost exists for it.** | estimate; spread over K3 growth rate, load, calls per point | §4 |
| 6 | **M for an error of 1e-6 at D 3.010: M 232 to 279 (six model combinations; 281 to 334 for 1e-7). M 320 is enough; M 384 is not needed for the march.** e(M 320) at 3.010 is 1.6e-8 to 1.8e-7 (R4 models) and 2e-7 (empirical exponential in D). The R4 hold-outs under-predict by 1.9× at the tilted pairs (ratio 0.53), drifting down with D, so allow 2 to 4× more: the worst corner is e(320) about 7e-7. Final point: M 320 and M 384 together, so that |Δ(320) − Δ(384)| measures e(320) directly. #1201's "M ≥ 384" is conservative by this model. | resolution change; spread over fit choices; hindcast factor 2.3 | §3.4 |
| 7 | Machine-hours of the recommended split: dh610 does the M 320 march (verdict 5; 48 to 112 wall-hours including the gates). macm3 stops its M 384 march (it would cost 94 to 162 call-hours more for no extra decision) and does a gate plus the M 384 and M 256 final points: about 10 to 15 machine-hours (18 to 25 with the optional M 384 check at 3.020). | estimate | §6 |
| 8 | Checks of mine that **failed**: R2 (call time as a function of steps: leave-one-out errors −37% to +47%, outside the ±35% rule; the cost is quoted as an envelope), R5 (a margin model in A and κ: the A 2.5e-3 hold-outs miss by 56% to 100%+; not used), R7c at ε₀ = 1e-3, the first design in R7, and R7e (runaway, not meaningful). R1, R3, R4, R6 (out of sample 1.19×), R7a, R7b, R7c at 5e-4 and R8 check (1) passed. All controls fired except the first R8 control, which was vacuous (replaced). | | §2, App. A |

## 1. What I did

1. Read #1216, #1153 (38 comments, last 14:43 UTC), #1201, #1209, #1199 and the raw folders `I1153-dh610/pilot`, `I1153-macm3/m384`, `I1153-mac`, `I1200-sprite` (`scripts/collect.py` → `states.csv`, `calls.csv`).
2. Wrote the pass rules (App. A, `rules_written.txt` 17:13:47 UTC) before fitting; ran fits R1 to R4, R6; amended R4 once (A1) after one exploratory spectrum look; found R5 failing; added R3b, R7, R7e and R8 as the data pointed (each rule block is dated in App. A and written before the run it governs).
3. Offline computations on stored states only: spectra (long-double DFT of zh + zl), predictor errors by section of z, a float64 march of the valley segment of the stored D 3.031 state (DOP853), node values of c − x.

## 2. Data that the plan rests on (step 1)

### 2.1 Converged states, per call and per step (`states_table.md`, from `scripts/states_table.py`)

Start |F| is the first state's residual of the solve; "own plan" is the plan the converged state needs; G6 is c − x at node 0.01 (§3.2).

| M | D | A | start \|F\| | Newton calls | steps used | own plan | margin | min(c−x) | G6 | mean t_jac (s) | wall (s) | file |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 320 | 3.04315 | 0.00145 | 7.62e-07 | 4 | 1409 | - | 1.12e-03 | 1.69e-06 | 2.13e-03 | 1360 | 5612 | pilot_D3.043150_M320 |
| 320 | 3.043 | 0.00145 | 2.06e-02 | 5 | 1409 | 814 | 1.10e-03 | -6.87e-06 | 2.11e-03 | 1429 | 7368 | pilot_D3.0430_M320 |
| 320 | 3.0425 | 0.00145 | 6.92e-02 | 6 | 1409 | 841 | 1.07e-03 | -3.55e-05 | 2.05e-03 | 1786 | 12920 | pilot_D3.0425_M320 |
| 320 | 3.04 | 0.00145 | 3.59e-01 | 8 | 841 | 1002 | 8.62e-04 | -1.79e-04 | 1.73e-03 | 1229 | 10141 | p5s_D3.0400_M320 |
| 320 | 3.03875 | 0.00145 | 4.63e-02 | 4 | 1002 | 1115 | 7.57e-04 | -2.53e-04 | 1.57e-03 | 1351 | (restart, 21) | p5x_D3.038750_M320 |
| 320 | 3.035 | 0.00145 | 1.06e-01 | 5 | 1002 | 1723 | 4.24e-04 | -4.79e-04 | 1.08e-03 | 1439 | 7489 | p5x_D3.0350_M320 |
| 320 | 3.0325 | 0.00145 | 1.12e-01 | 5 | 1723 | 3081 | 1.86e-04 | -6.35e-04 | 7.41e-04 | 2948 | 15313 | p5x_D3.0325_M320 |
| 320 | 3.031 | 0.0025 | 5.68e-02 | 4 | 2103 | 3036 | 1.92e-04 | -7.31e-04 | 5.35e-04 | 2004 | 8291 | p5x_D3.0310_M320 |
| 384 | 3.04315 | 0.00145 | 1.11e-07 | 4 | 1512 | - | 1.15e-03 | 1.59e-06 | 2.13e-03 | 2477 | 10294 | pilot_D3.043150_M384 |
| 384 | 3.043 | 0.00145 | 2.06e-02 | 6 | 1512 | 886 | 1.14e-03 | -6.91e-06 | 2.11e-03 | 3219 | 19919 | pilot_D3.0430_M384 |
| 384 | 3.0425 | 0.00145 | 6.92e-02 | 6 | 1512 | 906 | 1.10e-03 | -3.53e-05 | 2.05e-03 | 3453 | 24702 | pilot_D3.0425_M384 |
| 384 | 3.038 | 0.00145 | 6.87e-02 | 4 | 906 | 1288 | 7.28e-04 | -2.98e-04 | 1.47e-03 | 2755 | 5703 | q384_D3.0380_M384 |
| 384 | 3.036 | 0.00145 | 6.26e-02 | 4 | 906 | 1600 | 5.49e-04 | -4.18e-04 | 1.21e-03 | 2744 | 11196 | q384_D3.0360_M384 |
| 384 | 3.033 | 0.00145 | 1.21e-01 | 5 | 1600 | 2772 | 2.66e-04 | -6.03e-04 | 8.09e-04 | 3696 | 18878 | q384_D3.0330_M384 |

- **Step sizes in D** between converged states: M 320: 0.0025, 0.00125, 0.00375, 0.0025, 0.0015 (3.0425 → 3.040 → 3.03875 → 3.035 → 3.0325 → 3.031). M 384: 0.0045, 0.002, 0.003 (3.0425 → 3.038 → 3.036 → 3.033).
- **Calls per point:** 4 for a start |F| of 0.046 to 0.069 (3.03875, 3.031, M 384 3.038 and 3.036), 5 for 0.106 to 0.121 (3.035, 3.0325, M 384 3.033). The solves down to D 3.040 ran to the residual floor (6 to 8 calls); the later feeders stop at tol 1e-12 (4 to 5 calls).
- **Call times** (all of it the Jacobian, 1.5 to 4.7 s of LU): M 320, 10 threads, dh610: 1.2 to 1.8 ks at 841 to 1409 steps, 1.4 ks at 1002, 2.9 to 3.0 ks at 1723 (3.0325), 1.9 to 2.1 ks at 2103 (3.031 and the second 3.030 attempt, A 2.5e-3), 3.4 ks for one call of the first 3.030 attempt at the same 2103 steps and load. M 384: dh610 2.5 to 3.5 ks at 1512 steps; macm3 (8 threads) 2.75 ks at 906 and 3.7 ks at 1600 steps.
- **Yield** (converged-solve call seconds / elapsed, `scripts/yield.py`, output `yield.txt`; window ends from the comment times): dh610 0.86 over 39.0 h (P1 start 3 Dec 21:13 to 3.031 converged 5 Dec 12:11), macm3 0.97 over 11.6 h (5 Dec 03:05 to its stop 14:43). Both end at their walls; the failed 3.030 attempts and diagnostics after that are not in these.

### 2.2 M 320 against M 384 in Δ, by D

| D | Δ(320) − Δ(384) | source |
|---|---|---|
| 3.04315 | 1.008e-10 | `hp/data/delta_dd_lowD.csv`; tilted pilot P1 (comment 7398511824) |
| 3.0430 | 1.042e-10 | comment 7423063593 |
| 3.0425 | 1.164e-10 | comment 7423063593 |
| 3.04375, 3.045, 3.0475, 3.05 (x chart) | 8.8e-11, 6.7e-11, 3.8e-11, 2.1e-11 | `delta_dd_lowD.csv`, `change_from_lower_M` |
| below 3.0425 | **no pair exists** (also #1209's finding) | |

The series' tail estimates in the comments (2.3e-10 at 3.040, 2.5e-8 at 3.035, 1.3e-7 at 3.0325, 3.2e-7 at 3.031) are series truncation, not resolution; I did not use them as M differences.

### 2.3 σ_min

The only pushed values: the eight smallest singular values of the first Jacobian at the unconverged D 3.030 state (M 320, A 2.5e-3, |F| 1.49e-7, 2103 steps): 1.389e-9, 1.395e-9, 6.06e-9, 6.09e-9, 1.345e-8, 1.352e-8, 2.73e-8, 2.74e-8, all of the mass in the centre unknowns (`I1153-dh610/pilot/diag/diag030_D3.0300_M320.json`); their Δ components are 6e-12 to 2.6e-10. The smallest pivots of the f64 LU are flat: 5.2e-5 (3.03875), 4.7e-5 (3.035), 4.3e-5 (3.0325), 4.5e-5 (3.030). The control `diag031c` and the σ at D 3.031 that the "20×" rests on are named in dh610's README but are **not in the raw repository at d3d3f396**, so the 20× is unverified here (§8).

## 3. Models and what they predict (step 2). Each model, its data, its hold-out, its control

### 3.1 Plan steps follow the margin alone (R1: passed) — `r1_plan_vs_margin.csv`, `scripts/plan_fits.py`

N_own = exp(c0) · m^(−r), m the converged state's tilt margin min(c − x + ω x_θ) and N_own the steps its own plan needs on the valley segment.

| M | fit set | c0, r | hold-out (m → N logged, N predicted) | ratio | control (margins permuted; worst hold-out error) |
|---|---|---|---|---|---|
| 320 | D 3.0425 to 3.035 (4 states) | 1.442, 0.774 | 3.0325 (1.86e-4 → 3081, 3272); 3.031 at A 2.5e-3 (1.92e-4 → 3036, 3200); 3.030 fail state at A 2.5e-3 (9.2e-5 → 4929, 5657) | 1.06, 1.05, 1.15 | 0.94 (fires) |
| 384 | D 3.0425 to 3.036 (3 states) | 1.239, 0.818 | 3.033 (2.66e-4 → 2772, 2907) | 1.05 | 0.81 (fires) |

The two A values fall on one curve, so the step count (and the cost) is set by the margin, not by A. A margin held at 5e-4 means N ≈ 1520 (M 320), 1730 (M 384); at 3e-4, 2400 and 2750. Error bar: hindcast error (≤ 15%).

### 3.2 The node wall (R8) — `r8_node_wall.csv`, `scripts/node_wall.py`, `scripts/g6_holdout.py`, `g6_holdout.txt`, `node_wall_controls.txt`

Because β vanishes at ξ = 0.01 and 0.02, margin(ξ = 0.01) = c − x there. So **margin ≤ G6 = min_θ(c − x) at node 0.01** for every chart that keeps the node. Check (1): margin ≤ G6 in 14 of 14 converged states (pass); the control "field a − x instead" was vacuous (a − x is far above every margin; fires in 0 states), so I added control 2 (G6 lowered by 1.5e-3), which fires in 14 of 14 states.

| quantity | M 320 values, D = 3.0425 / 3.040 / 3.035 / 3.0325 / 3.031 / 3.030 (unconverged) |
|---|---|
| G6 | 2.05e-3 / 1.73e-3 / 1.08e-3 / 7.41e-4 / 5.35e-4 / 3.96e-4 |
| margin of the stored chart | 1.07e-3 / 8.62e-4 / 4.24e-4 / 1.86e-4 / 1.92e-4 (A 2.5e-3) / 9.2e-5 |
| margin / G6 | 0.52 / 0.50 / 0.39 / 0.25 / 0.36 / 0.23 |
| G5 (node 0.005), G7 (node 0.02) | G5 6.5e-3 to 5.0e-3, G7 1.3e-2 to 2.8e-2 over 3.0425 to 3.031: both stay far from zero |

Zero of G6 (extrapolation, 0.004 past the data): linear 3.0269, quadratic 3.0272, power-law 3.0274 on D 3.031 to 3.0425 (6 states, residual ≤ 1e-5); 3.0267, 3.0272, 3.0274 when fitted on D ≥ 3.0325 only, which predicted G6(3.031) to 0 to 4% and G6(3.030) to 1 to 7% (hold-out, rule: stated here after the result, not before: R8 had no bar on D_n; the hold-out is added as evidence). M 384 states give 3.0267. **Error bar: spread over three fit choices, ±0.0004.**

The valley itself drifts to lower x (`valley_drift.csv`, gap_xi): 0.01411 (3.04315), 0.01370 (3.040), 0.01315 (3.035), 0.01258 (3.031), slope about 0.12 per unit D; its left wall is at x_v − √(−g/α) with α ≈ 180 (LOW_D_CONTINUE.md §1), which is what reaches 0.01 near D 3.027.

Other markers (all *numerical evidence*): the start-residual constant K3 = |F|₀/Π|D − Dᵢ| has a pole fit (`k3_pole.txt`): ln K3 = 11.35 − 0.42 ln(D − 3.0293), leave-one-out D_p 3.0287 to 3.0294 (squared residual 3e-4 against 0.098 for an exponential). K3 grows in the stored plan's residual, so part of it may be the plan's: three starts were non-finite because the reused plan was too short. In z-space (R3b, `scripts/z_sections.py`, `scripts/z_trend.py`) the third-difference error of the parabola predictor grows by about ×1.5 to 1.7 from D 3.035 to 3.031 in the nodes 0 to 6 as well as in p1, so some of the growth is physical. 97% of the squared predictor error is in p1 (harmonics 8 to 100 carry 85% of that), while Δ's own error gives Δ‴ = 4.0e3, 4.6e3, 5.3e3 at 3.035, 3.0325, 3.031: its growth ×1.31 matches ε^(−5/2) (×1.35), so Δ(D) shows no pole near 3.029. Slope test (`fold_check.txt`): dΔ/dD grows ×1.0685 from 3.036–3.033 to 3.031–3.030, against ×1.0636 for √(D − 3), ×2.88 for a fold at 3.02995 and ×1.49 for one at the node wall; a planted fold gives 3.37 and a planted √ law 1.063.

### 3.3 A designed tilt (R7) — `scripts/design_margin.py`, `r7_design.csv`, `r7_design_v1_FAILED.csv`, `r7e_recentred.csv`

I marched the valley segment of the stored D 3.031 state (M 320) in float64 (own code; equations of `hp/src/model.rs`'s header, n = D − 2): end state differs from the stored node 0.02 by **4.4e-8** (rule 1e-5, pass); marched min(c − x) = −7.3124e-4 equals the logged −7.3124e-4 (pass). Then I designed h′ from g*(θ) by the `design_phi` rule with the negative compensation placed where g* > 5ε₀ (Amendment R7-A1) and evaluated min(c − x + ω x_θ) on the same profile:

| case (D 3.031 profile as stored) | ε₀ | margin | min x_ξ | max \|h β′\| | peak ω h′ | verdict |
|---|---|---|---|---|---|---|
| designed, amended rule | 5e-4 | **4.33e-4** (0.87 ε₀) | 0.75 | 0.25 | 9.5e-3 | **pass** (rule ≥ 0.8 ε₀, x_ξ ≥ 0.2) |
| designed, amended rule | 1e-3 | 5.2e-4 | −1.46 | 2.46 | 6.9e-2 | **fail** |
| first design (uniform mean removal) | 5e-4 | −5.6e-4 | 0.30 | 0.70 | 1.9e-2 | **fail**, kept (`r7_design_v1_FAILED.csv`) |
| the stored chart rebuilt (A 2.5e-3, κ 5.5, valley index 26, zero-mean h) | - | 3.5e-4 | 0.86 | - | - | logged 1.92e-4 at θ index 46; mine is at 12: my h is not pilot.py's |
| control h → −h | 1e-3 design | −8.2e-3 | | | | fires |

Reading: a margin of about 0.8 G6 is reachable at D 3.031 and costs a small tilt, so the chart's own margin (0.36 G6) is not forced; but **no margin above G6 is reachable while node 0.01 stays**. R7d (a uniformly shifted copy of the profile) and R7e (recentred radial bump) did not give interpretable numbers: at 3.025 every shape runs away (margins of −10³), because the shifted profile has c − x of about 7e-5 at the node. That is the node wall again, so I replaced them by R8 and report them as failed, not as evidence.

### 3.4 M needed (R4: passed) — `m_model_spectra.csv`, `m_model_sfixed.csv`, `m_fit_holdout.csv`, `m_predictions.csv`, `scripts/m_model.py`, `scripts/m_fit.py`, `scripts/m_predict.py`

Model: ln e = a − b s(D) M with s(D) the log-slope per harmonic of the spectrum of p and c at x = 0.005 over k = 30 to 72 (long-double DFT; the odd fields must be twisted by e^(−iπj/M): without it the spectra are not smooth). Fit on the x-chart ladder at D 3.05 and 3.05625: a = −2.156, b = 0.766.

| hold-out | pred/obs |
|---|---|
| x chart D 3.0625 to 3.08125, M 192→256 and 256→320 (8 pairs) | 0.88 to 2.30 |
| tilted M 320→384 at D 3.04315, 3.0430, 3.0425 | 0.55, 0.54, 0.53 |
| control: s held at its D 3.05 value | 0.13 to 0.15 at the tilted pairs (fires: > 3×) |

s(D) at M 320 (tilted states) falls 0.0875 (3.04315) → 0.0785 (3.031), linear zero at D 2.922; extrapolated to D 3.010: 0.0635 (linear), 0.0607 (quadratic), 0.0545 (power ε^0.32).
Predicted error e of Δ(M) against the converged value (R4 pre-registered fit and the refit on all 15 pairs, three s(D) models: range over the six; empirical = exponential in D of the logged d(320→384), rate 228 per unit D from 3.05 to 3.0425):

| D | e(256) | e(320) | e(384) | empirical d(320→384) |
|---|---|---|---|---|
| 3.030 | 2.1e-8 to 2.8e-8 | 5.2e-10 to 6.1e-10 | 1.3e-11 to 1.4e-11 | 2.0e-9 |
| 3.020 | 8.3e-8 to 1.8e-7 | 2.9e-9 to 6.3e-9 | 1.0e-10 to 2.2e-10 | 2.0e-8 |
| 3.010 | 3.3e-7 to 2.6e-6 | 1.6e-8 to 1.8e-7 | 8.0e-10 to 1.2e-8 | 1.9e-7 |

M needed for e ≤ 1e-6 at D 3.010: 232, 240, 243, 251, 270, 279 (six combinations); for 1e-7: 281 to 334. **Error bar: spread over fit choices (a factor 11 in e(320)) plus the hindcast factor 1.9 to 4 in the direction of larger e.** The two estimates share the same Δ ladder and tilted pairs, and nothing else; an independent check is the M pair at D 3.020 (gate G4, §6), predicted 2.9e-9 to 6.3e-9 (R4) or 2.0e-8 (empirical).

### 3.5 Call time (R2: FAILED, envelope used) — `r2_fits.json`, `scripts/plan_fits.py`

ln t_jac = −0.471 + 1.065 ln N + 0.0774 (load − 10) for dh610, M 320 (12 states, 5 distinct N); without load 2.164 + 0.733 ln N. Leave-one-out errors of the state mean run from −0.37 to +0.47, outside the ±35% rule, so I quote times as the range between load 10 and load 15 of the first model (1.5 to 2.3 ks at N 1520; 2.1 to 3.1 ks at N 2060). The control was not run: the model fails its rule without it. The anomalies are: the first D 3.030 call (3.4 ks against 1.9 to 2.0 ks for the same plan and load) and 3.0325 (2.95 ks at N 1723, higher than the 3.031 state at N 2103). The M exponent of t between 320 and 384 is 3.3, 3.0, 3.4 (three dh610 pairs, load-corrected), mean 3.2; macm3 at M 384 is 1.27× (N 1600, load 17) to 1.74× (N 906, load 28) the dh610 model at load 10. **R6 (out of sample):** fit on states with N ≤ 1409, predicted call-seconds of 3.0325 and 3.031 = 27.2 ks against logged 22.9 ks (ratio 1.19, rule ±30%: pass); doubling t gives 2.37 (fires).

### 3.6 Start residual and the D step (R3: passed) — `r3_k3.csv`, `scripts/k3_fit.py`

K3 (M 320): 5.7e5 (3.040), 7.54e5 (3.035), 9.58e5 (3.0325), 1.221e6 (3.031), 1.776e6 (3.030, second attempt). M 384: 5.93e5 (3.038), 6.87e5 (3.036), 8.47e5 (3.033). One-step-ahead log-linear extrapolation in D predicts the next K3 to 0.91, 0.91, 0.81 (M 320) and 1.01 (M 384) of the logged value (rule: within 1.5×; pass); holding K3 at the chain's first value (5.7e5 at 3.040, 5.93e5 at 3.038) gives 0.60, 0.47, 0.32 (M 320) and 0.70 (M 384): fires. The local log-slope of K3 in D at M 320 is 56, 96, 162, 375 per unit D at D 3.0375, 3.034, 3.032, 3.0305 and at M 384 74 and 70: for the forecast I use ρ = d ln K3/dD = 70, 100, 160, 250 per unit D below 3.030, with K3(3.030) = 1.78e6 and the step h = (F₀/(6 K3))^(1/3) for F₀ = 0.12 (the logged 4-or-5-call regime). A pole (ρ unbounded) is the case in which the march cannot pass: stop rule S3.

## 4. Predicted cost to D 3.010 (step 2). Models and data stated per row

Data: §2.1, `cost_table.csv`, `cost_final.txt`, `scripts/cost_model.py`. Model: points n = ∫ dD/h(D) from D 3.030 to the target, h from §3.6; N from §3.1 at a held margin m* = 5e-4 plus, for the re-noded layout, 540 steps (the 361 to 711 steps of the segment 0.005 → 0.01 logged at 3.030, `blk030*`; estimate, R1 was not calibrated on that segment); t_call from §3.5; calls per point 5 (Newton) or 3 Jacobians plus chord steps (LOW_D_SPEEDUP.md step 3: a chord step costs about 10 s at M 320; not measured on the tilted chart); wall = call-hours / yield 0.86 (best, logged dh610) to 0.65 (below the walls). Error bar: spread over ρ and load; not a bound.

| machine, M | layout | N | ρ | D points 3.030 → 3.010 | t_call (s) | call-hours (5 Newton calls) | call-hours (3 Jac + chords) | wall-hours (5 calls) |
|---|---|---|---|---|---|---|---|---|
| dh610, 320 | re-noded | 2057 | 100 | 12.7 | 2.1 to 3.1 ks | 37 to 55 | 22 to 33 | 43 to 84 |
| dh610, 320 | re-noded | 2057 | 160 | 16.0 | 2.1 to 3.1 ks | 47 to 69 | 28 to 41 | 54 to 106 |
| dh610, 320 | tilted [0.01, 0.02] at margin 5e-4 (not reachable: margin ≤ G6, §3.2) | 1517 | 100 / 160 | 12.7 / 16.0 | 1.5 to 2.3 ks | 27 to 40 / 34 to 50 | 16 to 24 / 20 to 30 | 31 to 61 / 39 to 77 |
| macm3, 384 | re-noded | 2271 | 100 / 160 | 12.7 / 16.0 | 5.3 to 7.3 ks | 94 to 129 / 119 to 162 | 57 to 78 / 71 to 97 | 110 to 199 / 138 to 250 |

Further points: ρ = 70: 11.4 points; ρ = 250: 23 points (re-noded dh610, 5 calls: 68 to 99 call-hours). **Per 0.001 of D** (re-noded, M 320, dh610, 5 calls, load 10 to 15): ρ = 100: 0.45 points and 1.3 to 1.9 call-hours at 3.030; 0.62 and 1.8 to 2.7 at 3.020; 0.87 and 2.6 to 3.8 at 3.010. ρ = 160: 0.45 and 1.3 to 1.9; 0.76 and 2.2 to 3.3; 1.30 and 3.8 to 5.6.

What a shorter run buys, using #1201's planted identification of one extra point of error 1e-6 (`I1200-sprite/REPORT.md` §4.4, window 0.05, model C; F, P, Q): stop at 3.025 (2.4 to 2.6 points): 0.59, 0.20, 0.71; 3.020 (5.3 to 5.9): 0.87, 0.21, 0.94; 3.015 (8.7 to 10.3): 1.00, 0.86, 0.94; 3.010 (12.7 to 16.0): 1.00, 0.97, 1.00. The ≥ 90% bar for all three is met only at 3.010.

## 5. Scenario (a): what changes, and its cost (step 3a)

**Why the stored chart ends.** Three facts together (§3): the tilt vanishes at the nodes, so margin ≤ G6, and G6 reaches zero at D_n = 3.027 ± 0.0004; the steps of the valley segment grow as N ∝ m^(−0.77), so cost per call grows as the margin falls (3036 steps at 3.031, 4929 at 3.030 for A 2.5e-3, divergent near 3.029); the start residual constant K3 has a pole fit at 3.0293. Raising A does not help (margin +1.5e-4 for ΔA = 1.05e-3 at both 3.035 and 3.0325, from `p5q` probes and the converged 3.0325 replan; and a bump that is too large breaks x_ξ > 0, §3.3). #1199's result (the closing is a wall of the chart) is the same statement one level down.

### 5.1 Change 1, the chart (do this first; the cheapest change that moves the wall)

| step | what | where | cost (estimate) |
|---|---|---|---|
| 1a | Re-node: delete the node at x = 0.01 and tilt the merged segment [0.005, 0.02]. Node 0.005 has c − x = 5.0e-3 at 3.031 and about 2.2e-3 at 3.010 (G5 slope 0.13 per unit D, `r8_node_wall.csv`); the oval's left edge stays near 0.0067 at 3.010 (x_v 0.0101 − 3.4e-3, α 180: estimates). Node 0.02 has G7 ≥ 1.3e-2. | node list of `make_solver` and the state; `hp/relayout.py` exists for large D | driver: 1 to 2 days. **Unverified:** the tilt code (`feat/i1153-tilt`, 448c64b8) is not on main (`grep -c tilt hp/src/model.rs` = 0); review comment 7372573499 notes that `tilt_k2.py` refuses any segment other than [0.01, 0.02]. If `Ctx::tilt` is tied to that segment in Rust, add 3 to 5 days (as the original tilt) plus a rebuild (31 min Linux, 19 min Mac, 1.5 h of bit checks) |
| 1b | Design h′ per state: `solver/lowd_sonic/band.design_phi` (softplus of ε₀ − g*, compensation where g* > 5ε₀), g* from the state's own valley profile (pilot.py already evaluates min(c − x + ω x_θ) on the plan) | `hp/i1153/pilot.py` (wip branch) | 1 day; test = §3.3 (margin 4.3e-4 at ε₀ 5e-4 on the stored 3.031 state) |
| 1c | Each D point: redesign from the converged state above, target ε₀ = 5e-4 (margin ≥ 3e-4 after convergence); a change of h makes the state's |F| about 4e-7 on the new chart (logged for A: 4.2e-7), one extra Newton call | pilot.py | included in §4 |

Effect on N: designing alone at 3.030, before any re-noding, would give margin 3.2e-4 (0.8 G6) and N ≈ 2150 by R1, against 4929 for the A 2.5e-3 chart: 2.3× fewer steps per call. After re-noding, N ≈ 2060 at margin 5e-4 (§4).

### 5.2 Change 2, the centre unknowns (gated, not assumed)

What is known: the eight weakest singular vectors of the first Jacobian at 3.030 are entirely in (p1, c0) with Δ components of 6e-12 to 2.6e-10; the predictor error of z is 97% in p1; the minimum pivot is flat. What is not known: which of p1 and c0 the vectors are made of, their harmonic numbers, and whether the node wall is their cause (no stored σ at any other D; §8).

Gate G2 (first, ≈ 1 Jacobian plus inverse iterations, 0.8 to 1.5 h on dh610; macm3 1.3 to 1.7× slower): at the converged D 3.031 state, `jac_diag.py` on (i) the stored layout (dh610's `diag031c`, if pushed) and (ii) the re-noded layout of G1; print the eight smallest σ, their p1 and c0 shares and harmonic numbers. Decision: σ_min(new)/σ_min(old) ≥ 10 → the node wall was the cause, no unknown change; < 3 → apply an option below.

| option | what | cost | check that can fail |
|---|---|---|---|
| U1 deflation in the step | remove the weak directions without Δ content from each Newton step, as `deflated_newton`'s `junk` option does (dense quad-double path); at M 320 get the vectors by shift-invert on JᵀJ with the block LU, as `jac_diag.py` does for eight | driver only, about 2 days; per call a few LU solves (1.5 to 3.4 s each), negligible against the 0.5 to 1 h Jacobian | Δ from the deflated solve at 3.031 equals the undeflated one to 1e-9; control: deflating directions of σ ≈ 1e-3 must change Δ by more than 1e-9 or stall |
| U2 `kfreeze` | pin the high p1 harmonics (existing for the dense layout) | **refused with block storage** (`hp/src/model.rs:1946`, `hp/src/python.rs:461`), and it covers p1 only; needs a bordered staircase in multishoot, days to a week, rebuild, bit checks (`ref`, `scaled`, `jets` against the stored references) | the K1-type bit-identity with the option off, its mutation control |
| U3 held values for p1 harmonics | the large-D `held_fit` | not a Newton option; skip | |

Order: change 1 first; G2 decides; U1 before U2.

## 6. The plan: legs, gates, stop rules (step 4)

Allocation (decided by cost, §4): **dh610** marches M 320 from 3.031 to 3.010. **macm3** stops its M 384 march (it would add 94 to 162 call-hours for no new decision), runs the gates that need a second machine, and runs the M 384 point at 3.010 from the resampled M 320 state (`resample_z` is exact, #1179). One job per machine as now; code in a worktree, raw output in `I1216-<machine>/` of the raw-data repository (AGENTS.md).

| leg | action | machine | machine-hours (estimate) | pass | stop rule (written now) |
|---|---|---|---|---|---|
| L0 | **G0 chart probe, no Newton**: add the design option (§5.1, 1b) to `pilot.py`, then on the stored 3.031 and 3.0325 states read margin and x_ξ of designed charts for ε₀ ∈ {3e-4, 5e-4, 8e-4} with the pilot's `--it_max 0` probe (20 to 100 s each) | dh610 | 0.5 machine-hours after about 1 day of code | margin ≥ 0.8 ε₀ at 3.031 with x_ξ ≥ 0.2 (my offline value: 4.3e-4 at ε₀ 5e-4) | margin < 0.8 ε₀ at 3.031 → the offline design is wrong; stop, report both profiles |
| L1 | **G1 re-node at 3.031**, M 320, from `p5x_D3.0310_M320.npz`: tilt on [0.005, 0.02], then G2 | dh610 (G2 may go to macm3) | 1.8 to 2.6 (3 calls) + G2 0.8 to 1.5 (macm3 1.1 to 2.6) | converged in ≤ 6 calls; \|Δ − 2.3231651839797692\| ≤ 1e-9; margin ≥ 3e-4; N ≤ 2500; control h = 0 on the merged segment must fail (the untilted march meets min c − x = −7.3e-4 inside the oval) | not converged in 6 calls, or Δ off by more than 1e-8 (report, do not tune), or N > 3500 |
| L2 | march M 320, D 3.030 → 3.020: predictor from the last 3 states, F₀ target 0.12, design h at each point; 5 calls per point (3 + chord steps after a pass of the chord check below) | dh610 | 5.3 to 5.9 points: 16 to 26 call-hours at 5 calls (9 to 15 with chords) | each point: \|F\| < 1e-12; margin ≥ 3e-4; Δ within 5× of the previous point's 3-point extrapolation error; M-pair gate G4 at 3.020 | S1 to S8 below |
| L3 | M 384 at 3.020 (optional G4), from the resampled M 320 state | macm3 | 7.4 to 10.2 | \|Δ(320) − Δ(384)\| between 2.9e-9 (R4 low) and 1e-7 (5× the empirical 2.0e-8) | outside that band: R4's extrapolation is wrong; reconsider M before continuing (if > 5e-7, add M 384 to the march) |
| L4 | march M 320, D 3.020 → 3.010 | dh610 | 7.4 to 10.1 more points: 22 to 44 call-hours at 5 calls (13 to 26 with chords) | as L2 | as L2 |
| L5 | final: D 3.010 at M 320 (the march's) and M 384 (resampled); M 256 optional | dh610 / macm3 | 7.4 to 10.2 (384) + 1.8 to 2.5 (256) | \|F\| < 1e-12 at each; e(320) = \|Δ(320) − Δ(384)\| ≤ 1e-6; Δ(3.010) then carries error ≈ e(384), 0.05 to 0.07 of e(320) by R4 (8e-10 to 1.2e-8 absolute) | e(320) > 1e-6 → add M 448 at 3.010 only (the pair 384/448 costs 2× the 384 point); do not extrapolate |

Totals: **dh610** L2 plus L4 is the §4 row, 37 to 69 call-hours at 5 calls per point (22 to 41 with chords), plus L0 and L1 (about 4): 41 to 73 call-hours, **48 to 112 wall-hours in the plain case** (yield 0.86 to 0.65), 30 to 69 with chords. **macm3** about 10 to 15 machine-hours (G2 on macm3, L5's M 384 and M 256), 18 to 25 with L3. The stored layout, continued as is on both machines, has no finite cost below about 3.028.

**Chord check** (before it is used; saves ~40% of the call-hours): at the converged 3.031 state, take the call-3 Jacobian's LU and do chord steps to |F| 1e-12; pass: Δ equals the Newton-path Δ to 1e-12 and fewer than 3 chord steps cost less than 10% of a Jacobian; control: chord with the LU of a state at D + 0.003 must stall or need more than 10 steps.

**Stop rules, each leg:**
- **S1 margin.** After each converged state, margin < 2e-4 → redesign with ε₀ raised before the next point; < 1e-4 after a redesign → stop. A margin above G5-limited values is not needed; the node wall disappears only if G1 passes.
- **S2 oval against nodes.** Stop if the oval's left edge (x_v − √(−g/α), from the state) is within 1e-3 of x = 0.005, or its right edge is above 0.018 (then move the node 0.02 to 0.03 before continuing). Both are estimates until computed on the new states.
- **S3 start.** Start \|F\| > 0.4 or non-finite at the planned step → halve ΔD; ΔD < 4e-4 → stop (the K3 pole case: report K3 per point and D_p).
- **S4 Newton.** The existing rule: cut ≥ 2× per call, ≤ 12 calls; a plateau above 1e-8 for two calls → run G2's diagnostic, do not retry; a call longer than 2× its §3.5 prediction (or 90 min at M 320, 60 min at macm3 for the first) → pause and report.
- **S5 Δ continuity.** |Δ − 3-point extrapolation| > 5× the previous point's extrapolation error → stop and report (a kink or a fault); the scale is Δ‴ ≈ 4.6e3 × (0.0325/ε)^2.5 (estimate; ε = D − 3).
- **S6 fold.** dΔ/dD growth per 0.001 above 1.5× the √(D − 3) law's (1.0685 against 1.0636 now; a fold at 3.02995 would give 2.88) → stop and go to §7.
- **S7 resolution.** The M-pair gate G4 outside its band → stop (L3).
- **S8 budget.** More than 50 call-hours on dh610 without reaching 3.020 → stop and report (twice the §4 upper range to 3.020, 26 call-hours).

## 7. Which #1209 outcome selects which scenario, and scenario (b) (step 3b)

| #1209 outcome | scenario | what to do |
|---|---|---|
| CHART'S: min_τ c₀ stays at or above ~0.0098 down to D 3.030; all 21 fit variants give a zero at D 2.95 to 3.00 (comment 7441770806; the stated power gap: no plant had the real curve's shape) | **(a)** | §5 and §6 |
| PHYSICAL: min_τ c₀ heads to 0 inside [3.010, 3.030) | (b) | below |
| not decided, or new states change the curve | (a) until a state contradicts it | rerun #1209's reader (it exists in `I1209-dh170`) on every state of L1, L2 and L4: min c₀ more than 10% below the extrapolation band at that D (9.77e-3 to 9.85e-3 at 3.030) or its slope doubling → (b) |

**Scenario (b), if it came to that.** The centre would turn sonic at some D_c in the window, c₀ → 0 would make every centre coefficient blow up (the P, M step's determinant is −c₀²(k − 1)(k + n − 1), #1209), and the family would end at D_c: D 3.010 is not on it. For #1201: (i) the point that decides does not exist on this family; the best available is the last converged state, and #1201's identification table gives for one point of error 1e-6 at 3.025 or 3.020 only 0.59/0.20/0.71 and 0.87/0.21/0.94 (F/P/Q), below the 0.9 bar, so "undecided" stays; (ii) a square-root fold at D_c ≥ 3.02 is already disfavoured by the slope test (×1.0685 measured, ×2.88 for a fold at 3.02995, ×1.49 at the node wall); an endpoint would need another form; (iii) the decision then has to come from other data (#1152's evolutions) or from the analytic form t5 proposed (a solvability condition at D = 3), not from this family. Nothing in my numbers points to (b); it is the branch the S6 rule and the c₀ reader guard.

## 8. Not done, discrepancies, and open points

1. **The frontier differs from the task text.** The task says the march is at D 3.030 (M 320) and 3.032 (M 384). In the pushed data (raw repository at d3d3f396 after a `git fetch` during this task) the last converged states are D 3.031 (M 320) and D 3.033 (M 384); D 3.030 at M 320 ended on the cut rule (|F| 1.49e-7, two attempts) and macm3 stopped at 3.033 with non-finite starts at 3.031 and 3.030 (14:43). A third dh610 attempt began 14:45 and 3.030 or 3.032 may have converged since; none of it is pushed. I used only pushed data. A converged 3.030 and 3.032 would add two points to every fit here (G6, R1, R3); the predictions to check: G6(3.030) 3.96e-4 (the unconverged state), margin ≤ G6.
2. **The "σ_min fell 20× from D 3.031 to 3.030" is not checkable.** Only the 3.030 values are in the raw repository (§2.3); dh610's README names `diag031c_*` and `i1153diag031c.out`, which are absent at d3d3f396.
3. **#1201's "M ≥ 384".** My R4 says M 320 with an M 384 check suffices (e(320) 2e-8 to 2e-7), but R4 under-predicts the tilted pairs by 1.9×, and extrapolates 0.032 in D from data ending at 3.0425 (the only M pairs). The gate G4 at 3.020 tests it before the last 10 points.
4. **My rebuild of the stored chart does not reproduce its logged margin** (3.5e-4 against 1.92e-4, location θ index 12 against 46): my h is not `pilot.py`'s (not on main). The marched profile is validated independently (end state 4.4e-8, gap equal to the logged to 5 digits), so §3.3's designed-chart numbers do not depend on it.
5. **The tilt code and `pilot.py` are not on main**, so whether the tilt accepts another segment, and what the driver already has for h, were not read. §5.1's cost has two cases for that reason.
6. **Checks of mine that failed or were not meaningful:** R2 (§3.5), R5 (margin model in A, κ: the κ 2 hold-out passes at 0.96, the A 2.5e-3 hold-outs give 0.44, 0.27, −0.08, −0.83; `r5_margin_model.csv`), R7c at ε₀ 1e-3, the first design in R7 (`r7_design_v1_FAILED.csv`), R7d and R7e (runaway), and the first R8 control (vacuous). Two headings in a first draft carried guessed clock times, corrected from file times (App. A).
7. **Not done:** any run of hp (not built here, by rule); a test of a cubic predictor (R3b only measured where the quadratic predictor's error sits); the cause of the near-null centre directions (a separate issue; my inputs for it: §3.2); an estimate of kfreeze-in-block-storage beyond reading `model.rs:1946`; macm3's M 320 speed (I used its logged M 384 ratios); the K3 and Δ behaviour below D 3.030 (everything below is extrapolated from D 3.031 and above).
8. **What the two estimates of e share.** R4's spectral model and the empirical exponential in D use the same Δ ladder and tilted pairs; an independent check is only G4. R8 and R3b share the stored z.
9. **API use:** 11 unauthenticated calls (issues 1216, 1153, 1201, 1209, 1199, their comments, and one `since` refetch of #1153's comments). The raw clone is read-only; the only checkouts are the `.npz` and text files named in the tables.

## 9. Reproduce (from `~/out1216`; each prints the numbers quoted, `-I` mode)

```
~/venv/bin/python -I scripts/collect.py ~/raw1216 ~/out1216        # states.csv, calls.csv
~/venv/bin/python -I scripts/plan_fits.py                          # R1, R2   (r1_plan_vs_margin.csv, r2_fits.json)
~/venv/bin/python -I scripts/k3_fit.py; ~/venv/bin/python -I scripts/k3_pole.py     # R3, K3 pole
~/venv/bin/python -I scripts/z_sections.py; ~/venv/bin/python -I scripts/z_trend.py  # R3b
~/venv/bin/python -I scripts/m_model.py; ~/venv/bin/python -I scripts/m_fit.py; ~/venv/bin/python -I scripts/m_predict.py   # R4
~/venv/bin/python -I scripts/margin_model.py                       # R5 (fails)
~/venv/bin/python -I scripts/design_margin.py; ~/venv/bin/python -I scripts/design_margin2.py   # R7, R7e
~/venv/bin/python -I scripts/node_wall.py; ~/venv/bin/python -I scripts/g6_holdout.py            # R8
~/venv/bin/python -I scripts/cost_model.py                         # R6, §4  (cost_final.txt, cost_table.csv)
~/venv/bin/python -I scripts/fold_check.py; ~/venv/bin/python -I scripts/yield.py
~/venv/bin/python -I scripts/states_table.py                       # §2.1
```
`design_margin.py --mutate chart|D|sign` are its mutation controls (chart term dropped, D + 0.01, h → −h); they print and exit before the design step.
Scripts that read the states need the raw clone with those `.npz` files checked out (`git -C ~/raw1216 checkout HEAD -- <file>`; blobless, fetched on demand).

---

# Appendix A: pass rules and amendments, as written before the runs (verbatim from the first REPORT.md)

## A.0 Pass rules, written before the model fits were run (2026-12-05 UTC, see `rules_written.txt` for the clock)

Disclosure: before these rules I had printed, but not fitted, the tables of per-call times, own-plan steps, margins and
Δ differences (`states.csv`, `calls.csv` from `scripts/collect.py`). The model forms below were chosen after that look at
the raw numbers. Every fit, hindcast and control below was run after this section was written.

Common: a model is *used* in the plan only if its hindcast rule passes. A model that fails is reported, and the plan then
quotes the envelope of the models that were tried, labelled "spread over models". Every control must fail on purpose.

| id | quantity | model (fit set) | hold-out | pass rule | control that must fail |
|---|---|---|---|---|---|
| R1 | own plan steps N of the valley segment | N = N* (m/m*)^(−r), m the converged state's tilt margin min(c − x + ω x_θ); fit on M 320, D ≥ 3.035 (4 states) | M 320: 3.0325 (A 1.45e-3), 3.031 and 3.030 (A 2.5e-3); M 384 fit on D ≥ 3.036 (3 states), hold-out 3.033 | every hold-out within ±20% of the stored own-plan steps | margins permuted among the fit states: some hold-out must miss by more than 20% |
| R2 | seconds per Newton call, t_jac | ln t = ln s_M + γ ln N + δ (load − 10), per (machine, M) | leave one state out (mean of its calls) | LOO error of the state mean within ±35% for every state; any state outside is named as an outlier and the cost envelope widens by its factor | N permuted among states: LOO error must exceed 35% somewhere |
| R3 | start residual of a new D | \|F\|₀ = K3 · Π\|D − Dᵢ\| (parabola through the last three states); K3 fitted as a power of (D − D_K) from the logged starts | each logged start predicted from the earlier ones | one-step-ahead within a factor 1.5 for the starts below D 3.035 | K3 held constant at its D 3.035 value: must miss by more than 1.5 at D ≤ 3.031 |
| R4 | M needed for an error of 1e-6 | ln e(M, D) = a − b s(D) M, s(D) the e-folding rate per harmonic of the field spectrum envelope (x ∈ [0.02, 0.3], p m a c, long-double DFT of the stored states); a, b fitted on the x-chart ladder at D 3.05 and 3.0562 (Δ differences of `hp/data/delta_dd_lowD.csv`) | ladder at D 3.0625 to 3.0875, and the tilted pair at 3.0425 (M 320 vs 384, 1.164e-10) | each hold-out e within a factor 3 | b set to 0 (no D dependence of the rate): must fail the 3.0425 hold-out by more than 3 |
| R5 | margin as a function of (D, A, κ) | m = min over θ of [g(D) + b_θ Δθ² + e_t A (φ_κ(Δθ) − ⟨φ_κ⟩)], b_θ and e_t fitted to the recorded margins at κ 5.5 and the three variants at D 3.04315 | A 2.5e-3 at D 3.030 and 3.031, κ 2 at 3.04315 | each within 25% | e_t set to 0: must fail |
| R6 | cost per 0.001 and totals | the product of R1–R3 with the D-step set by \|F\|₀ ≤ 0.12 and 4 calls per point below \|F\|₀ 0.07, 5 above (the logged counts) | the logged elapsed time of the M 384 track on macm3 and the M 320 track on dh610 from D 3.0425 down | the model's call-hours for the states already solved within ±30% of the logged call-hours (sum of `wall_s` over the converged states) | doubling t_jac: must fail |

What each error bar will be called: *spread over fit choices* (the same data fitted with the listed alternative models),
*hindcast error* (a held-out state against its prediction), *resolution change* (Δ differences between M), *bound* only for
a proved inequality. None of this report's numbers is a rigorous enclosure.

Scenario choice: #1209 (dh170, comment 7441770806) reported CHART'S, so scenario (a) is the plan. Scenario (b) is
written as a branch with its trigger, in case #1209's verdict is overturned by a state below D 3.030.

### Amendment A1 to R4 (written after `spec_explore.csv` 17:14:26 UTC and `spec_diag.py` 17:14:39, before the first R4 output `m_model_spectra.csv` 17:15:45; file times by `stat`)

The exploratory run (`spec_explore.csv`, `scripts/spec_diag.py` on the M 320 state at D 3.0425) showed that the fields m and a at
x ≥ 0.02 carry a flat floor of 1e-6 to 1e-8 of their largest coefficient from k ≈ 20 to the Nyquist, so an envelope over
them measures that floor, not a decay rate. R4 now takes s(D) from the fields p and c at the node x = 0.005 (just before
the valley segment, where the spectrum decays smoothly), as the slope of ln|coefficient| against harmonic index over
k = 30 to 120 (M 320 and M 384; k up to 0.375 M for the M 192 states), long-double DFT of zh + zl with the odd fields twisted by
e^(−iπ j/M) (twist = 1; the untwisted odd spectra are not smooth, `spec_diag.py`). The hold-out rule and the control are unchanged
(the control keeps s at its D 3.05 value).

### Rule R3b (written in the same command that first ran `scripts/z_sections.py`, 17:21:38 UTC by `stat`; no output of it had been seen)

Quantity: where the quadratic predictor's error sits in z, by section (centre p1, centre c0, nodes 0-6 [x ≤ 0.01], node 7 and up,
horizon data, Δ). Method: Lagrange parabola through three stored same-M states; hold-outs M 320 at D 3.0325 (from 3.035, 3.03875, 3.040)
and D 3.031 (from 3.0325, 3.035, 3.03875); M 384 at D 3.033 (from 3.036, 3.038, 3.0425). Planted check: states built as an exact
quadratic in D must be predicted to 1e-12 relative; the same with two D labels swapped must miss by more than 1e-4 (control).
Reported, not a pass rule: each section's share of the squared error, and the third divided difference of Δ alone.

### Rule R7, written before `scripts/design_margin.py` was run (file time of this block in `rules_R7.txt`)

Question: on the stored converged D 3.031 state (M 320, tilted chart A 2.5e-3, κ 5.5), what margin does a tilt designed from the
state's own profile reach, and how large must the tilt be at lower D? Method: march the valley segment (node x = 0.01 to 0.02) in
float64 (DOP853, rtol 1e-10, atol 1e-12) in a valid tilted chart; collect c(x, θ); design h′ by the rule of
`solver/lowd_sonic/band.design_phi` (softplus of ε₀ − g*, mean removed, divided by ω β_min), adapted to β(ξ) = 16 s²(1 − s)²; evaluate
min(c − x + ω x_θ) and min x_ξ for the new chart on the same c(x, θ) (interpolation in x at each θ).

| id | check | pass | control that must fail |
|---|---|---|---|
| R7a | the marcher's end state equals the stored node 0.02 | relative max-difference ≤ 1e-5 | chart term ω x_θ dropped: end differs by more than 1e-3 or the march is non-finite |
| R7b | the marched min(c − x) equals the logged one (−7.31e-4 at the converged state, `p5x_D3.0310_M320.json` final) | within 5% | the equations of D + 0.01: more than 5% off |
| R7c | designed chart for ε₀ = 5e-4 and 1e-3: margin ≥ 0.8 ε₀ and min x_ξ ≥ 0.2 | both | h → −h: margin < 0 |
| R7d | extrapolation (reported, no pass rule): g* lowered uniformly by 0.07 (3.031 − D), pessimistic against the logged 0.061–0.065 per unit D; amplitude of the designed h at D 3.030 … 3.010 and its min x_ξ | constraint x_ξ ≥ 0.2 | none |

### Amendment R7-A1 (after the first R7 run, 17:3x UTC by `stat` of `r7_design_v1_FAILED.csv`)

First run of `design_margin.py`: R7a and R7b passed (end-state difference 4.4e-8, marched min(c − x) −7.3124e-4 equal to the logged −7.3124e-4).
R7c FAILED for the first design (uniform mean removal after the softplus, as in `band.design_phi`): margin −5.6e-4 for ε₀ = 5e-4 even after
raising ε₀ by 1.3× ten times (`r7_design_v1_FAILED.csv`; `design_debug.py` shows the margin minimum +9e-6 at the oval's edge, θ index 52, where the removed
mean makes ω h′ = −6.2e-4). Cause: the mean is taken from the whole θ circle, including θ close to the oval, so the negative offset lands where
c − x is only about 2 ε₀. Amendment: the compensating negative part of h′ is placed where g*(θ) > 5 ε₀ (weight clip(g* − 5ε₀, 0)), and ε₀ is raised
additively (not by a factor) until the margin reaches 0.9 ε₀ (≤ 12 steps). The pass rule R7c is unchanged (margin ≥ 0.8 ε₀, min x_ξ ≥ 0.2). The first design stays in the report as a negative result.

### Result of the amended R7 run, and rule R7e (written before `scripts/design_margin2.py` was run)

Amended run (`r7_design.csv`, D 3.031 as stored, ε₀ 5e-4): margin 4.33e-4, min x_ξ 0.75, max |h β′| 0.25: R7c PASSES at ε₀ 5e-4. For ε₀ 1e-3 it FAILS
(margin 5.2e-4, min x_ξ −1.46). Under the uniform-shift extrapolation (R7d) ε₀ 5e-4 gives margin 3.96e-4 at D 3.030 (just under the 0.8 ε₀ rule), and fails by
D 3.025 (margin 9e-5 with min x_ξ −1.2); deeper cases did not run (NaN from an empty weight set). The tilted segment's radial bump β(ξ) peaks at ξ = 0.015
while the valley's radial position, `gap_xi` of the converged states, falls from 0.01411 (D 3.04315) to 0.01258 (D 3.031): see `valley_drift.csv`.
Rule R7e: with β replaced by s²(1 − s)^(2r) (zero value and slope at both ends), normalised to peak 1 at s_p = 1/(1 + r), s_p ∈ {0.5, 0.3, 0.2}, designed as in R7c at ε₀ 5e-4,
and the profile shifted for D 3.031 → D by δx = 0.125 (3.031 − D) toward lower x and g* lowered by 0.07 (3.031 − D): pass if some s_p keeps margin ≥ 0.8 ε₀ and min x_ξ ≥ 0.2 at D = 3.025
(the first D where s_p = 0.5 fails). Reported for 3.020, 3.015. This is an *estimate* (a shifted copy of the D 3.031 profile), not a solution at those D.

### Result of R7e and rule R8 (written before `scripts/node_wall.py` was run)

R7e did not give a usable answer: at D 3.025 every shape (s_p 0.5, 0.3, 0.2) fails with runaway designs (margins of order −10³): a bug-like failure of the
shifted-profile design, not a physical result (`r7e_recentred.csv`, kept). Reading its inputs, the shifted profile has c − x of only about 7e-5 at the node
ξ = 0.01 at D 3.025, and β = 0 there, so no tilt can lift it. That suggests a simpler, exact statement, tested by R8:
at ξ = 0.01 and 0.02 the tilt vanishes, so the margin of any chart that keeps those nodes is at most min_θ(c − x) at the node.
R8: G6(D) = min_θ c(θ, node x = 0.01) − 0.01 and G7(D) = min_θ c(θ, node x = 0.02) − 0.02 on every converged state (fields c of node 6 and 7 of z). Checks:
(1) the logged converged margin ≤ G6 in every state (an identity if my reading of z is right); control: the same with field a instead of c must fail for some state;
(2) G6 extrapolated to 0 by linear, quadratic and power fits over the M 320 states (3.0425 and below, ≥ 6 states): zero D_n, spread over the three fits.
No pass bar on D_n (reported); check (1) is the pass rule.
