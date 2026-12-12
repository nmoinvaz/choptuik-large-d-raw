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
