# Forecast, nullvec.py --allow_far on the two frontier starts (written 2026-12-13 11:09 UTC, before the runs; order of t5, 11:01 UTC)

Question (t5): at the stalled frontier starts, is the Newton step dominated by the weak directions of J (their share of |dz|^2), and do they carry Delta? Compared with the converged seeds' step split the same way.

Inputs (both predicted starts, not solutions):

| name | state | sha256 | D | \|F\| at the start | call 1 of the stalled attempt |
|---|---|---|---|---|---|
| nh3109375fs | `I1153-dh610/nh/D3.0109375f/nh3109375fs_D3.010937_M320.npz` (raw blob 7bb872fd, fetched from origin/main) | 117d929685531b543fc26324942c738811b5a86c51974a6584b65cf9ad596806 | 3.0109375 | 1.880e-03 | max\|dz\| 0.615, damped lam 0.125, dDelta +1.31e-07 (full 1.04e-06), pivots 1.98e-05 .. 27.7 |
| nh31075fs | `I1153-mm5/frontier/D3.01075f/nh31075fs_D3.010750_M320.npz` | 6dc8684de2168874ea12e5f2fcc1bf94fe806734873082ef4d6519265014499e | 3.01075 | 9.805e-03 | max\|dz\| 2.116, damped lam 0.25, dDelta -3.90e-06 (full -1.56e-05), pivots 2.08e-05 .. 19.9 |

nullvec.py reads J and F of the same chart as the pilot (`Chart`, `start_state`), so its Newton step dz = -J^-1 F at the start is the pilot's call-1 step before damping. Check that can fail: nullvec's max|dz| must equal the pilot's logged max|dz| (0.615, 2.116) to about 1e-3 relative; a mismatch means the two do not solve the same system.

Added to nullvec.py (`nullvec_step_fields.diff` in this folder, additive, no other output changes; the first four seeds ran without it): `step.max_part` (max|part of dz along the 6 vectors|), `step.max_each`, `step.dz_delta`, `step.part_delta`. States nh3145s, nh_D3.0200 and both frontier starts have them.

Runs: one state at a time after the six weak states, `wk4.sh` (as `wk.sh`, plus a log line that names the patched script, the diff sha256 and the file shas) with `--allow_far`, 10 threads, beside lane B (pilot or rii at 8 threads).

| quantity | forecast | range |
|---|---|---|
| time per state | 1450 s | 1100 to 2400 |
| peak memory | 14.5 GB | 13 to 16 |
| \|F\| printed | 1.880e-03 and 9.805e-03 | the logged values to 4 digits |
| nullvec max\|dz\| against the pilot's | equal (0.615, 2.116) | within 1e-3 relative |
| pivots | 2e-05 .. 27.7 and 2.1e-05 .. 19.9 | the pilot's logged values to 3 digits |
| sigma_1 at 3.0109375 | 7e-7 | 2e-7 to 5e-6 |
| sigma_1 at 3.01075 | 7e-7 | 1e-7 to 1e-5 |
| a sigma below 1e-7 at either state | no | 10% yes |
| share of \|dz\|^2 along the 6 vectors, 3.0109375 | 0.5 | 0.05 to 1.0 |
| share, 3.01075 | 0.5 | 0.05 to 1.0 |
| top block of sigma_1's right vector | centre f0, k/M below 0.5, as at the converged states | 70% |
| Delta share of sigma_1's right vector | 1e-9 | 1e-13 to 1e-4 |
| \|part_delta / dz_delta\| (the weak part's share of the step's Delta) | below 1e-3 | 80% below 1e-3 |
| dz_delta | +1.04e-06 and -1.56e-05 (the pilot's dDelta over its lam) | 10% |
| converged seeds, max\|dz\| of their step (F 1e-27) | 1e-25 | 1e-27 to 1e-22 |

Verdict expected: the weak part carries a minority to half of |dz|^2 at the stalled starts, with small Delta; a share above 0.9 at both starts would say the stall is the weak directions. Share below 0.2 at both says it is not.

## Scored 2026-12-13 12:41 UTC (both starts done 12:39)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| time per state | 1450 s (1100 to 2400) | 1448.6 s and 1518.3 s | hit |
| peak memory | 14.5 GB (13 to 16) | 14.50 GB and 14.51 GB | hit |
| \|F\| printed | 1.880e-03 and 9.805e-03 | 1.880e-03 and 9.805e-03 | hit |
| nullvec max\|dz\| against the pilot's | 0.615 and 2.116 within 1e-3 | 0.61466 and 2.11560 (5e-4 and 2e-4 relative) | hit (the check could fail: it would show a different chart or step) |
| pivots | 1.98e-05 .. 27.7 and 2.08e-05 .. 19.9 | 1.982e-05 .. 27.71 and 2.081e-05 .. 19.92 | hit |
| sigma_1 at 3.0109375 / 3.01075 | 7e-7 / 7e-7 | 7.306e-7 / 7.128e-7 | hit |
| a sigma below 1e-7 | no (10% yes) | no | hit |
| share of \|dz\|^2 along the six | 0.5 and 0.5 (0.05 to 1.0) | 0.0910 and 0.0503 | in range (the second at its edge), 5x to 10x below the value |
| top block and band of sigma_1's right vector | centre f0, k/M below 0.5 (70%) | centre f0, 0.91 and 0.90 | hit |
| Delta share of sigma_1's right vector | 1e-9 (1e-13 to 1e-4) | 2.6e-11 and 2.7e-11 | in range, 40x low |
| part_delta / dz_delta below 1e-3 (80%) | | -0.85 and +0.26 | miss at both starts |
| dz_delta | +1.04e-06 and -1.56e-05 (10%) | +1.0440e-06 and -1.5619e-05 | hit |
| converged seeds, max\|dz\| of the step | 1e-25 (1e-27 to 1e-22) | 7.0e-26 to 4.3e-25 at five, 8.4e-23 at nh3115f | in range |

Verdict as written: a share below 0.2 at both starts says the stall is not the weak directions. Both are below 0.2 (0.091, 0.050).
My expectation of a small weak-part Delta was wrong: the weak part carries -0.85 and +0.26 of the step's Delta (the step's Delta
is itself 1e-6 and 1.6e-5, small against the six's x_i . dz of 0.1 to 2 times a Delta component of 1e-8 to 5e-6).
