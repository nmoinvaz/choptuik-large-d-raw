# Forecast: gamma on W52, D 3.00928125, M 320, 22 nodes, 2431 steps (written 2026-12-17 16:58 UTC, before any check line)

References (all macm3, 6 threads, the same stored 2431-step plan as W52's: mm5's `seg_steps` and `steps_tilted 2431` for W52 equal W5's).
- W5 (`../d3107500_m320_h22/`, venv-1274, the kernel of this run): checks 32.3, 22.8, 23.2 s; Newton 4184 and 4386 s, |F| 3.333e-26 -> 1.594e-28 -> 4.610e-29; factor 40,878 s; iterations 314, 262, 210 s (+ 214 s); wall 50,729 s; rss 3.006 GB.
- W2 (`../d31084375_m320_h22/`, venv-1274): Newton 5392 and 5501 s; factor 43,597 s; wall 55,761 s; rss 3.40 GB.
- W40 (`../d30965625_m320_h22/`, venv-1294): checks 38, 20, 19 s; Newton 6008 and 6085 s, |F| 6.636e-26 -> 1.876e-28 -> 8.226e-28; factor 41,811 s; iterations 296, 245, 196 s; residual check 49 s; compare step 198 s; wall 54,906 s; rss 3.866 GB; 5.86 cores.
- t5's m476: the bench's Newton call took 4,577 to 5,807 s here; dh170's W47 steps (a 5691-step plan, 4 threads) took 11,586 and 11,579 s (not this plan).
- Newton steps ran 4,184 to 6,085 s on this plan and this machine: the spread is the machine's (venv, load, thermal), not the plan. The #1297 pairs ran up to 14% apart on identical bits.
- mm5's point check of W52 (`I1153-mm5/frontier/h22/planchk/point_check_W51_W52.out`, the walk's outward match, `match None`): stored |F| 5.112e-27 = the walk's record; own-plan |F| 4.960e-20 (FAIL of its 1e-20 limit; own plan 2839 steps against 2431 stored).
- rii.py matches at the valley node, so its stored check is above the record by 75x (W40), 279x (W56 on dh370), 3,932x (W45), about 1e5x (W47): not monotone in D (t5's m403).
- sigma 9.03959 (t5's hp sigma_pred over the lowest M 320 readings; degrees 2 and 3 give 9.03959 to 9.03959). Past lam - sigma: +1.513e-05 (W40, relative 1.7e-6), +2.7e-06 (W45).
- Stop rules (t5's m476): a mode LU pivot range above 1e6 stops the run; a Newton step that cuts |F| by less than 10x with max|dz| at most 1e-12 is the floor (the run moves on); the gate is |F| below 1e-26 after step 2.
  My reading of the first: the largest pivot above 1e6 (`pivot_gate.py`). A ratio of largest to smallest above 1e6 would stop every earlier run (W5 4.8e7, W40 1.8e8). The log shows the pivots only after the factor, so this stops the run before its iterations.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, valley match), max abs F | 5e-20 | 1e-22 to 1e-18 | mm5's own-plan 4.960e-20 on the outward match; information only |
| `stored` check (valley match), max abs F | 5e-24 | 3e-25 to 5e-22; P(at most 1e-14) 0.99 | record 5.11e-27 times 75x to 1e5x (W40, W56, W45, W47), median about 1,000x |
| `control` (`--mutate=chart --plan stored`), max abs F | 3e-4 | 1.5e-4 to 5e-4 | 2.2e-4 to 3.8e-4 in every run |
| check seconds (plain, stored, control) | 40, 22, 21 | 18 to 120 each | W40's 38, 20, 19 |
| stop rule (stored at most 1e-14, control above 1e-10) | go, P 0.97 | | risk: rii.py refuses the state |
| Newton seconds per step | 5,000 | 4,000 to 6,200 | W5 4184/4386, W2 5392/5501, W40 6008/6085, the bench 4,577 to 5,807 |
| Newton max abs F after step 1 | 2.5e-28 | 1e-28 to 1e-27 | 1.594e-28, 2.250e-28, 3.677e-28, 1.876e-28 (W5, W2, W45, W40): the floor of the mixed Newton |
| Newton max abs F after step 2 | 8e-28 | 5e-29 to 5e-27; P(at most 1e-26) 0.93 | 4.610e-29, 1.216e-27, 1.508e-27, 8.226e-28 |
| P(the gate stops the run) | 0.07 | | the row above |
| step 1 cut of max abs F | about 2e4x | 1e3x to 1e6x; P(at least 10x) 0.99 | stored check over the row above |
| step 2 is the floor (cut under 10x, max abs dz at most 1e-12) | P 0.85 | | W5 cut 3.5x, W2, W40, W45 raised |
| max abs dz, step 1 and step 2 | 1e-22 and 1e-24 | 1e-24 to 1e-20; 1e-26 to 1e-22 | W40's two steps together 1.1e-22 (dz_steps.py on its saved state) |
| Newton dDelta per step | magnitude 1.5e-27 for step 1, 3e-31 for step 2, sign open | 1e-28 to 1e-26; 1e-32 to 3e-30 | dDelta over the stored |F|: 6.6e-5 (W5), 2.9e-4 (W40); step 2 2.4e-31, -6.3e-31 |
| factor seconds | 41,500 | 36,500 to 47,000 | W5 40,878 (same kernel, plan, threads), W40 41,811, W2 43,597; noise up to 14% |
| smallest / largest pivot of M(sigma) | 2.6e-5 / 3e3 | 1e-5 to 1e-4 / 1.1e3 to 2e4 | 2.4e-5 to 2.9e-5 / 1.3e3 to 6.2e3 |
| P(largest pivot above 1e6, the run stops) | 0.01 | | |
| lam | 9.03960 | 9.03957 to 9.03963 | sigma 9.03959 plus the past rise of 3e-6 to 1.5e-5 |
| gamma = 1/lam | 0.110624 | 0.110624 to 0.110625 | 1/9.03963 = 0.1106240, 1/9.03957 = 0.1106247 |
| iterations to tol 1e-15 | 3 | 3 to 4 | 3 in W40 and W45 |
| seconds per iteration | 300, 250, 200 | 190 to 330 each | W40's 296, 245, 196; W5's 314, 262, 210 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-27 to 1e-22 | 1.98e-25, 2.667e-24, 6.79e-23, 5.8e-27 |
| lam(after) - lam(before Newton) | magnitude 1e-21, sign open | 1e-24 to 1e-18 | +9.6e-21 (W40), -6.3e-22 (W5), -2.1e-19 (W2), +1e-23 (W45) |
| residual check, compare step seconds | 50, 200 | 40 to 120, 150 to 330 | W40 49, 198 |
| max resident set | 3.2 GB | 2.8 to 3.9 | 3.006 (W5), 3.40 (W2), 3.866 (W40) |
| cores (user + sys over wall) | 5.8 | 5.4 to 6.0 | W40 5.86 |
| main-run wall | 52,500 s (14.6 h) | 45,000 to 61,000 | 20 + 2 x 5,000 + 41,500 + 750 + 50 + 200 (the 48 h timeout is 172,800 s: P(timeout) under 0.01) |
| exit code | 0 | P 0.93 | |

Timing, by stage, as a plan for the report: the Newton gate is the 2 x 5,000 s mark, about 2.8 h after the start; the factor ends about 14 h after it; the run about 14.6 h.
Pass (t5's rules): the control fires, the stored check is at most 1e-14, the gate passes (|F| at most 1e-26 after step 2), the largest pivot is at most 1e6, the iterations reach 1e-15 within the 16-step cap, and the run ends inside the 48 h timeout.

## Checks scored and the Newton rows revised (written 2026-12-17 16:59 UTC, after the checks, before the main run; the table above is unchanged)

| quantity | forecast | actual | score |
|---|---|---|---|
| `plain` check max abs F | 5e-20 (1e-22 to 1e-18) | 5.631e-20 | inside |
| `stored` check max abs F | 5e-24 (3e-25 to 5e-22) | 7.490e-20 | ABOVE the range by 150x (15 million times the walk record 5.112e-27; W47's 1e5x was the largest ratio seen) |
| `control` max abs F | 3e-4 (1.5e-4 to 5e-4) | 3.627e-04 | inside |
| check seconds plain, stored, control | 40, 22, 21 (18 to 120) | 48, 22, 21 | inside |
| stop rule | go, P 0.97 | go | as forecast |

The stored plan (2431 steps) does not resolve the valley-matched inward layout at this D (own plan 2839 steps; mm5's own-plan check was 4.960e-20 on the outward match and stopped its lanes at W52). The Newton steps are what fix it.
Revised, from the contraction of the mixed Newton above its floor: W47 1.516e-22 -> 5.767e-28 (3.8e-6 per step), W45 7.655e-24 -> 3.677e-28 (4.8e-5), W43 1.089e-24 -> 4.588e-29; the floor is 5e-29 to 2e-28 at step 1 and 5e-29 to 1.5e-27 at step 2.

| quantity | revised forecast | range | basis |
|---|---|---|---|
| Newton max abs F after step 1 | 1e-24 | 3e-25 to 4e-24 | 7.49e-20 times 4e-6 to 5e-5; this is above the floor, so step 1 is not the floor |
| Newton max abs F after step 2 | 4e-28 | 5e-29 to 1e-26; P(at most 1e-26) 0.88 | step 1 times the same contraction lands on the floor |
| P(the gate stops the run) | 0.12 | | if the contraction is worse than 1e-4 per step (it was 3e-3 only at the floor) |
| step 2 is the floor (cut under 10x, max abs dz at most 1e-12) | P 0.4 | | at the floor in W5, W2, W40, W45; here step 2 may still be above it |
| max abs dz, step 1 and step 2 | 1e-22 and 1e-24 | 1e-23 to 1e-21; 1e-26 to 1e-22 | dz about 1.7e-3 times the stored |F| (W40: 1.1e-22 from 6.6e-26) |
| Newton dDelta per step | magnitude 3e-23 for step 1, 1e-30 for step 2, sign open | 5e-24 to 1.3e-22; 1e-32 to 1e-29 | dDelta over the stored |F|: 6.6e-5 (W5), 2.9e-4 (W40), 1.7e-3 (W47) |
| lam(after) - lam(before Newton) | magnitude 1e-19, sign open | 1e-23 to 1e-16 | the Newton steps move this state 1e5 times more than W40's |

## Newton gate scored (2026-12-17 20:32 UTC; from `rii_m320_block.log`, `delta_steps_gate.txt`, `dz_steps_gate.txt`)

| quantity | revised forecast | actual | score |
|---|---|---|---|
| Newton seconds, step 1 and 2 | 5,000 each (4,000 to 6,200) | 6,281 and 6,357 | 1% and 2.5% above the range; W40 6,008 and 6,085 (+4.5%); load average 8 to 48 beside the run, `suggestd` at 0.8 to 0.9 core throughout |
| max abs F after step 1 | 1e-24 (3e-25 to 4e-24) | 8.918e-28 | BELOW the range by 340x: the step cut 7.490e-20 by 8.4e7 (1.2e-8 per step), not the 4e-6 to 5e-5 of W47 and W45 |
| max abs F after step 2 | 4e-28 (5e-29 to 1e-26) | 3.699e-28 | inside; the gate (at most 1e-26) passes, P 0.88 |
| step 2 is the floor | P 0.4 | yes: cut 2.41x, max abs dz 1.114e-25 | as forecast (a cut under 10x with max abs dz at most 1e-12) |
| max abs dz, step 1 | 1e-22 (1e-23 to 1e-21) | 7.047e-17 | ABOVE the range by 7e4x: my forecast scaled the step from the wrong ratio (dDelta over |F|, not dz over |F|); dz over the stored |F| is 940 here and 1,700 for W40 |
| max abs dz, step 2 | 1e-24 (1e-26 to 1e-22) | 1.114e-25 | inside |
| dDelta step 1 | magnitude 3e-23 (5e-24 to 1.3e-22) | -9.575e-23 | inside |
| dDelta step 2 | magnitude 1e-30 (1e-32 to 1e-29) | +8.036e-31 (the Delta entries differ by +8.135e-31) | inside |
| max abs F before the factor | | 3.699e-28 | the factor forms at this state |

## Run scored (2026-12-18 08:35 UTC; every actual from `rii_m320_block`, `rii_m320_block.log`, `sampler.txt`, `score_out.txt`)

| quantity | forecast | actual | score |
|---|---|---|---|
| factor seconds | 41,500 (36,500 to 47,000) | 42,483.3 | inside, +2.4%; 1.039 x W5, 1.016 x W40, 0.974 x W2 |
| smallest / largest pivot | 2.6e-5 / 3e3 (1e-5 to 1e-4 / 1.1e3 to 2e4) | 2.222e-05 / 9.969e+03 | inside; the largest is not above 1e6, the run goes on |
| lam | 9.03960 (9.03957 to 9.03963) | 9.0395940758333139599 | inside; lam - sigma +4.076e-06 |
| gamma = 1/lam | 0.110624 | 0.11062443640842524368 | inside |
| iterations | 3 (3 to 4) | 3 | as forecast |
| seconds per iteration | 300, 250, 200 (190 to 330) | 233.7, 188.5, 183.4 | the first inside; the second and third below the range by 0.8% and 3.5% |
| max abs M(lam)x / max abs x | 1e-24 (1e-27 to 1e-22) | 5.231e-26 | inside |
| lam(after) - lam(before) | magnitude 1e-19 (1e-23 to 1e-16) | +2.939e-22 | inside; dgamma -3.597e-24 |
| residual check, compare step seconds | 50, 200 (40 to 120, 150 to 330) | 46.4, 186.3 | inside |
| max resident set | 3.2 GB (2.8 to 3.9) | 3.760 GB (peak footprint 2.788 GB) | inside |
| cores (user + sys over real) | 5.8 (5.4 to 6.0) | 5.82 | inside |
| main-run wall | 52,500 s (45,000 to 61,000) | 55,980.51 s (15.55 h) | inside, +6.6%: the Newton steps ran 2,638 s over, the factor 983 s |
| exit code | 0, P 0.93 | 0 | as forecast |
| 48 h timeout | P under 0.01 | not reached | as forecast |
