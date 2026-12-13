# desk_nullvec: the near-null directions of the M 384 half-node Jacobian below D 3.02 (#1153, t5's order of 2026-12-12 21:39 UTC)

Written 21:40 UTC (read from date -u at 21:40:24), before any nullvec run. Code: hp/i1153/nullvec.py of main cfc23965 (worktree ~/Source/choptuik-nullvec, detached), venv ~/Source/venv-1153 (its hpkernel serves).
Inputs (unknowns n = (2 + 4 K + 2) M + 1 with K = 21 nodes here, not the 11 of the script's docstring): M 320, n 28161, J 6.3 GB; M 384, n 33793, J 9.1 GB.

## Observations that set the forecasts (smallest LU pivot of the Newton calls; t5's M 320 values, mine for M 384)
| state | M | smallest pivot |
|---|---|---|
| 3.020, 3.018, 3.016, 3.011 (M 320, converged) | 320 | 3.1e-5, 2.9e-5, 2.6e-5, 2.0e-5 (t5) |
| 3.022 lift (converged) | 384 | 3.9e-5 (t5) |
| 3.0202 (walk, converged) | 384 | 2.0e-5 (t5; first call of the step 2.4e-5) |
| 3.0193 (walk, converged) | 384 | 3.2e-7 (t5; first call 3.6e-7) |
| 3.0184 start (not converged) | 384 | 1.0e-8 (first call) |
| 3.018 lift, call 1 | 384 | 2.8e-9 |

## Forecasts
t5's (adopted): sigma_1 at M 320 D 3.018 about 1e-6 (the M' 128 test state gave 9.2e-7, a centre f0 vector), sigma_1..4 within a factor 3; at M 384 D 3.0193 sigma_1 two or more
decades below the M 320 value and below its own sigma_2, the right vector in k/M above 0.8; at 3.0202 in between.

Mine, with ranges:
- Control (`--mutate=plant`, M 320): prints "found", exit 0 (P 0.95). |cos| above 1 - 1e-8 and sigma_1 below 1e3 eps max|pivot|.
- sigma_1, M 320 D 3.018: 1e-6 (1e-7..1e-5); sigma_4 / sigma_1 under 3 (P 0.6).
- sigma_1, M 384 D 3.0193: 3e-9 (1e-10..1e-7), under sigma_2 / 3 (P 0.7). D 3.0202: 3e-7 (3e-8..2e-6): the pivots fall 60x from 3.0202 to 3.0193, so sigma_1 is
  forecast to fall about as steeply, not smoothly.
- The right vector of sigma_1 at M 384 3.0193: at least 70% of its energy at k/M above 0.8 (P 0.7); most of it in node blocks rather than the centre (P 0.7). Left vector in the same bands (P 0.6).
  At M 320 3.018: the centre block f0 and k/M under 0.5 (P 0.6, from the M' 128 state).
- Memory: peak RSS about 20 GB at M 320 with the plant (J, its LU copy, and the outer-product temporary: 6.3 + 6.3 + 6.3 GB) and about 21 GB at M 384 (9.1 + 9.1 GB + the chart's 3 GB). The machine has 62 GB.
- Time per run: the walk's Newton calls (F, f64 J, one LU, solve) took 2100..2450 s at M 384 with 10 threads. Forecast: M 320 runs 25 min (18..35), M 384 runs 38 min (30..50).
  The set of four: 2.1 h (1.7..2.8): P(over t5's 2 h cap) 0.5. The M 384 runs have n 33793, so t5's 10..25 min per run is low by a factor of about 2.
- Run 5 (the lift's call-1 iterate): skipped, |F| 1.98e-5 is above the 1e-6 guard.

## Scored: steps 1-4 (steps 1-3 read at 23:07 UTC, step 4 at 23:50)
| forecast | result | verdict |
|---|---|---|
| control found, exit 0 (mine P 0.95; t5: must) | found, |cos| 1.000000000000, sigma_1 7.2e-16, sigma_1/sigma_2 2.4e-9, rc 0 | hit |
| M 320 3.018 sigma_1 1e-6 (1e-7..1e-5) (t5 about 1e-6) | 2.973e-7 | in range, 3.4x low |
| M 320 sigma_1..4 within a factor 3 (mine P 0.6) | 2.973e-7, 2.978e-7, 4.173e-7, 4.223e-7: a factor 1.42 | hit |
| M 320 sigma_1's right vector in the centre f0 block, k/M under 0.5 (mine P 0.6) | centre f0 share 1.000, but 0.91 of it in k/M above 0.9 (0.8-0.9 .09, 0.9-0.95 .21, 0.95-1 .70) | miss (block right, band wrong) |
| M 384 3.0193 sigma_1 3e-9 (1e-10..1e-7), under sigma_2 / 3 (mine); two or more decades under the M 320 value (t5) | sigma_1, sigma_2 = 2.107e-16, 2.190e-16 (the control's floor is 7.2e-16); sigma_3, sigma_4 = 1.596e-13, 1.597e-13 | miss by 5 decades under my range; t5's direction right, its size 9 decades; sigma_1 is not under sigma_2/3: they are a pair |
| M 384 3.0193 right vector at least 70% above k/M 0.8, mostly node blocks (mine P 0.7, 0.7) | centre f0 share 1.000; 0.99 above 0.8 (.14, .47, .38) | band hit; block miss (centre, not nodes) |
| M 384 left vector in the same bands (mine P 0.6) | left = nodes 19 and 20 f2, 0.97-1.00 in 0.95-1 | hit |
| M 384 3.0202 sigma_1 3e-7 (3e-8..2e-6) (mine); between the M 320 value 3e-7 and the floor (t5) | sigma_1, sigma_2 = 5.430e-15, 5.460e-15 (7.5x the control's floor 7.2e-16, so resolved); sigma_3, sigma_4 = 1.634e-12, 1.639e-12; right vector centre f0, 0.65 in k/M 0.95-1; left nodes 19, 20 f2, 1.00 in 0.95-1 | mine miss by 8 decades; t5's between-bounds forecast hit, at the floor end |
| step 4 time (M 384 38 min) | 43.7 min (J 2443 s, LU 161 s) | in range |
| memory about 21 GB | not sampled | unscored |
| time: M 320 25 min (18..35), M 384 38 min (30..50) | plant 21.3 min, M 320 21.4 min; M 384 43.3 min (J 2415 s, LU 164 s) | M 320 in range (low), M 384 in range |

## Forecasts for steps 6-8 (t5's hc of 23:24 UTC; written 23:24:59 UTC before step 6)
Code: main 5053faa48 (adds the step split: max|dz|, the share of |dz|^2 in the span of the 4 right vectors, x_i . dz). Steps one at a time, same threads, 2.5 h cap for 6-8.
t5's: step 7 max|dz| within 10% of the lift call 1's 14.8 (logged 14.839, undamped max of the step, lam 1) and share above 0.99; step 8 max|dz| within 10% of 830 (the walk's call 1 logged
829.92, undamped max, applied at lam 1/64) and share above 0.99; a share under 0.5 refutes the hypothesis.
Mine:
- Step 6 (control with the step split): found, step share above 0.999, rc 0 (P 0.9).
- Step 7: max|dz| within 10% of 14.84 (P 0.55; the LU differs from the pilot's block-storage one, and a step along a floor-level sigma depends on its rounding); share above 0.99 (P 0.5); share under 0.5 (P 0.2).
- Step 8: max|dz| within 10% of 829.9 (P 0.5); share above 0.99 (P 0.5); under 0.5 (P 0.2).
- sigma_1 at the step-7 seed: between 1e-12 and 1e-8 (P 0.6); at the step-8 start: under 1e-12 (P 0.5).
- Time: step 6 22 min (20..30); steps 7 and 8 44 min each (40..55) with J 2400 s; set 1.8 h (1.6..2.2); P(within 2.5 h) 0.9.
Inputs: step 7 lift384/seed384_from320_D3.0180.npz (sha256 3d65733d069caff0..., |F| 8.602e-4 at its call 1); step 8 cont384/D3.0184/c30184qs_D3.0184_M384.npz (sha256 b8a8915d9c97ab68..., |F| 4.68e-3).

## Step 9 (t5's hc of 23:53 UTC, option B), forecast written 23:55:02 UTC before the run
State: I1153-dh610/rn384/rn384_D3.0260_M384.npz (sha256 13cd6dc7...), the walk's re-noded D 3.026 M 384 state, K 20 nodes, n 32257 (J 8.3 GB). `fcheck.py` (nullvec's chart build, no Jacobian) reads |F| 4.729e-15 (t5: 4.7e-15) at 23:54 UTC.
(mm5's D3.026_M384 Newton state is on the match-5 inward chart, which nullvec cannot build; see README.)
t5's: structural if sigma_1 at most 1e-12 with the same centre f0 / last-node f2 vectors; D-driven if 1e-8 or more.
Mine: sigma_1 median 1e-11 (1e-15..1e-5): structural (at most 1e-12) P 0.4, in between P 0.25, D-driven (1e-8 or more) P 0.35.
Reasoning: the pair fell 25x or more from D 3.0202 to 3.0193 (5.4e-15 to 2e-16), which on a pure exponential in D gives 1e-6 at D 3.026; but the rn384 Newton solves at D 3.022 and 3.026 converged with ordinary
steps and a 3.9e-5 smallest pivot at D 3.022, which favours a floor. sigma_2 within 10% of sigma_1 (the pair): P 0.8. Right vector in the centre f0 block at k/M above 0.8 if sigma_1 is under 1e-8: P 0.85; left vector on the last two nodes' f2 (19, 18 here, K 20): P 0.6.
Time 39 min (35..48): J 2150 s (n^2.5 against 2430 s at n 33793), LU 140 s.

## Scored: steps 6-8 (read at 00:51 and 01:33 UTC)
| forecast | result | verdict |
|---|---|---|
| step 6 control: found, step share above 0.999, rc 0 (mine P 0.9) | found, |cos| 1.000000000000, step share 1.000000, rc 0 (the step is at the rounding level, max|dz| 0) | hit |
| step 7 max|dz| within 10% of 14.84 (t5; mine P 0.55) | 14.927 (+0.6%) | hit |
| step 7 share above 0.99 (t5; mine P 0.5); under 0.5 refutes (mine P 0.2) | 0.9038; the rest (|dz| 47.5, max|rest| 3.70) is 0.999999 centre f0, 0.88 of it at k/M under 0.8 | miss for 0.99, far from 0.5 |
| step 7 sigma_1 between 1e-12 and 1e-8 (mine P 0.6) | 1.638e-18 (sigma_2 7.1e-17: both under the control floor 7.2e-16); sigma_3, sigma_4 2.59e-15, 2.60e-15 | miss by 6 decades |
| step 8 max|dz| within 10% of 829.9 (t5; mine P 0.5) | 829.89 (the walk logged 829.916; -0.003%) | hit |
| step 8 share above 0.99 (t5; mine P 0.5) | 1.000000 (max|rest| 0.088) | hit |
| step 8 sigma_1 under 1e-12 (mine P 0.5) | 7.703e-18; sigma_2 9.5e-17; sigma_3, sigma_4 1.145e-14, 1.151e-14 | hit |
| time, steps 7, 8: 44 min (40..55) each | 37.6 min (J 2066 s, LU 163 s) and 42.1 min (J 2338 s, LU 158 s) | step 7 under range, step 8 in range |
Step 6 took 21.9 min (22, 20..30).

The step's own coefficients x_i . dz are the LU's, not -(u_i . F) / sigma_i: the sigma_1 and sigma_2 here are below the floor of J x in f64 (the control's 7.2e-16), so their quotients (1e9..1e13) are not steps.
x_1, x_2 . dz: step 7 +22.4, -39.2; step 8 +991.5, +3396.4. The pair's right vectors have the same bands in both (centre f0, k/M .8-1); left vector u_2 is the Delta equation (share 0.996 and 0.995), u_1 the f2 equations of the last two nodes (step 8) or node 5's f2 (step 7).

## Scored: step 9 (nv_D3.0260_M384, 01:33:26 to 02:15:39 UTC, read at 02:16)
State `I1153-dh610/rn384/rn384_D3.0260_M384.npz` (t5's option B: the walk's re-noded state, K 20, n 32257; the walk's states are K 21, n 33793).
|F| 4.729e-15; sigma 4.093e-10, 4.104e-10, 3.617e-9, 3.652e-9 (converged by iteration 4; residuals 6e-17..5e-16).
| forecast | result | verdict |
|---|---|---|
| sigma_1 median 1e-11 (1e-15..1e-5) | 4.09e-10 | inside the range, 1.6 decades above the median |
| structural, sigma_1 <= 1e-12 (P 0.4) | no | miss |
| in between (P 0.25) | yes | hit |
| D-driven, sigma_1 >= 1e-8 (P 0.35) | no | miss |
| sigma_2 within 10% of sigma_1 (P 0.8) | 4.104e-10, +0.3% | hit |
| right vector in centre f0 above k/M 0.8 (P 0.85) | share 1.000, bands .8-.9 0.11, .9-.95 0.23, .95-1 0.66 | hit |
| left vector on the last two nodes' f2 (P 0.6) | nodes 18 and 19 of K 20, 0.464 each (node 17 0.07), 0.98 at k/M above 0.95; Delta 6.5e-16 | hit |
| time 39 min (35..48) | 42.2 min (J 2373 s, LU 134 s) | hit |
The step split at this state: max|dz| 1.53e-9, share 0.803 along the 4 vectors, x_i . dz equals -(u_i . F)/sigma_i to 5 digits (-2.842e-10, +4.367e-9, -2.536e-9, +2.859e-9): the sigmas are resolved here, so the nominal coefficient is the step.

Pair against D (M 384, f64 J; the first two rows' sigmas are at or below the control's floor 7e-16, the K differs in the last row):
| D | K | sigma_1, sigma_2 | sigma_3, sigma_4 |
|---|---|---|---|
| 3.0184 (start, \|F\| 4.7e-3) | 21 | 7.7e-18, 9.5e-17 | 1.145e-14, 1.151e-14 |
| 3.0193 | 21 | 2.11e-16, 2.19e-16 | 1.596e-13, 1.597e-13 |
| 3.0202 | 21 | 5.43e-15, 5.46e-15 | 1.634e-12, 1.639e-12 |
| 3.026 | 20 | 4.093e-10, 4.104e-10 | 3.617e-9, 3.652e-9 |
Between the resolved points D 3.0202 and 3.026, sigma_1 falls 4.9 decades in 0.0058 of D (1 decade per 0.0012); the pair has the same vectors throughout (centre f0 above k/M 0.8; left on the last two nodes' f2). The pair at M 320 D 3.018 is at 3e-7 (K 21).
Not separated by this run: D and K (3.026 is a K 20 chart; the K 21 states at D 3.0220 and 3.0260 are in cont384/states: nh_D3.0220_M384.npz converged, nhs_D3.0260_M384.npz).
