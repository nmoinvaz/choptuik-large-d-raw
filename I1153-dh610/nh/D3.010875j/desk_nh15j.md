# D 3.010875 with --junk 8 (M 320, nh chart): data check and forecasts, written 2026-12-13 03:06 UTC 13 Dec 2026, before the run

Order (t5, 03:04 UTC): option (b), new dir D3.010875j, tag nh310875j, from the fresh start nh310875s, `--junk 8`, default `--junk_delta_max` 1e-9, the stop rules of run_nh15_pilot.sh. t5's forecast: call 1's max|dz| after removal at most 0.05 (plain call 1: 1.16, plain call 2: 0.54), removed sigmas below 1e-12 relative to the largest pivot, Delta within 1e-6 of the parabola's 2.0783652, converged within 6 calls.

## Data check before the run (no solve; `diag/nhd310875s_D3.010875_M320_weak.npz`, the 8 weakest right singular vectors of this start's f64 Jacobian, 11 Dec jac_diag)

| vector | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| sigma | 7.25e-7 | 8.20e-7 | 8.26e-7 | 1.29e-6 | 1.29e-6 | 1.48e-6 | 1.49e-6 | 1.74e-6 |
| \|Delta entry\| | 5.1e-6 | 9.3e-8 | 1.7e-8 | 1.3e-7 | 1.6e-7 | 1.1e-7 | 2.1e-7 | 4.6e-8 |

`junk_subspace` keeps a direction when its Delta entry is below `--junk_delta_max` (driver.py:988). At 1e-9 it keeps **0 of 8**: the basis is empty and `--junk 8` runs plain Newton. The same holds at 3.0110r (entries 1.6e-8 to 5.2e-6, 0 of 8 below 1e-9). The sigmas are 7e-7 to 2e-6, 8 to 10 orders above the f64 floor where the M 384 pair sits (7.7e-18 at 3.0184). The weak span holds 0.32 of the step's norm (0.10 of its squared norm; the overlap table of 11 Dec), so removing all 8 (a delta_max of 1e-5) would cut max|dz| by at most about 5%, not to 0.05. The 11 Dec reading stands: no fold and no near-null pair at M 320, and the step is large because |F| is large against sigma about 1e-6 over many directions (jac_diag, 12:25 UTC 11 Dec).

## Forecasts

1. The kept basis at call 1 is empty (0 of 8 weak vectors below 1e-9): P 0.9. Removed sigmas below 1e-12 relative to the largest pivot (t5): P 0.03. Weak sigmas 7.2e-7 to 1.7e-6 (as above, at 5%): P 0.9.
2. Call 1 as the plain run's: max|dz| 1.16 (1.1 to 1.2), lam 0.125, |F| 4.141e-3 -> 3.74e-3 (3.6e-3 to 3.9e-3; the rev differs from 11 Dec's), Delta 2.07836511 (to 1e-8). Max|dz| after removal at most 0.05 (t5): P 0.03.
3. Call 2: |F| rises to 6e-3 (4e-3 to 8e-3), lam 1, max|dz| 0.54: P 0.7. The gate (|F| < 1e-3 after call 3) fails: P 0.9. Converged within 6 calls: P 0.05.
4. Call time 1274 s alone; beside junk A at 10 threads each, 2000 s (1600 to 2600).
5. Delta after call 2 within 1e-6 of the parabola's 2.0783652: P 0.1 (the plain call 2 gave 2.0783617, 3.5e-6 below).

## Outcome (03:10 UTC 13 Dec)
Not run: t5 withdrew (b) at 03:06 UTC after the data check above. The forecasts are void, not scored. Next: t5's full-replan order (3.0110r first, as the planted truth against mm5's re-solved Delta), then 3.010875 built from the three seeds on their plans.
