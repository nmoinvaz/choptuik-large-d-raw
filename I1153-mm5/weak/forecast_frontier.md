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
