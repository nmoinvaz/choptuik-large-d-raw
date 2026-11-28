## Result (written 2026-11-28 20:17 UTC by the clock)

**Bar 1 met. Bar 2: the roots are reported below. Bar 3 not met: floor 3e-5 does not sit in a clean gap (ratio 1.68 lo, 1.56 hi; clean is >= 100) and no floor does; the root depends on the cut (floor 3e-5: 0.0471814 lo, 0.0445915 hi). Bar 4: no floor gave `nosign`.** The floor was not moved (t5's rule).

Run: unit `i1111s2-root`, 18:05:40 to 20:12:42 UTC, exit 0, no freeze in this window. Wall 2:06:46 by `/usr/bin/time` (7622 s by the driver's step); the 12 direct block sets took 7518 s (about 626 s each); each of the ten roots took 6.2 to 11.0 s from the interpolation. Peak memory 2.58 GB (cgroup), max RSS 2.16 GB. The cache `~/Source/i1111s2-dh170-cache/c127r0` (448 MB, 12 block sets) stays local, outside this folder. Reader `results_s2.md` (`results_s2.py` 9f541f0e).

**Bar 1.** Interpolation check at lambda 0.04194 (11 nodes on [0.019, 0.081]), max |interpolated - direct| / max |direct| per block, blocks 0 to 12: 2.0e-15 1.5e-15 1.7e-15 1.5e-15 1.7e-15 1.5e-15 1.8e-15 1.9e-15 2.3e-15 2.2e-15 3.5e-15 5.3e-15 2.1e-16 (bar 1e-12). No refusal; 15 nodes not needed.

**Bar 2: the roots** (tol 1e-10; bracket width at most 1e-10 each; offsets from the refined det M root 0.0455917; `lo - hi` is the lambda_ref spread):

| floor | dropped (of 255 decaying) | root, lambda_ref 0.02 (lo) (from 0.0455917) | root, lambda_ref 0.08 (hi) (from 0.0455917) | lo - hi | evaluations lo, hi |
|---|---|---|---|---|---|
| 1e-4 | 120 | 0.0472162497 (+1.62e-03) | 0.0445065498 (-1.09e-03) | +2.71e-03 | 12, 12 |
| 3e-5 | 119 | 0.0471814128 (+1.59e-03) | 0.0445915274 (-1.00e-03) | +2.59e-03 | 17, 10 |
| 1e-5 | 115 | 0.0454913514 (-1.00e-04) | 0.0454477243 (-1.44e-04) | +4.36e-05 | 17, 11 |
| 1e-6 | 115 | 0.0454913514 (-1.00e-04) | 0.0454477243 (-1.44e-04) | +4.36e-05 | 17, 11 |
| 0 (det M's route) | 0 | 0.0455917679 (+6.79e-08) | 0.0455917814 (+8.14e-08) | -1.36e-08 | 17, 20 |

Floors 1e-6 and 1e-5 give one cut (115 dropped) and the same roots. Floor range over 1e-5, 3e-5, 1e-4: 1.72e-03 (lo), 9.41e-04 (hi).

**Bar 3: `rho_at_cut`, `rho_next` and their ratio** (a clean gap: ratio >= 100 with the floor between; k_c 55: 1.09e-6, 7.73e-4, 710):

| floor | lambda_ref | dropped | rho_at_cut | rho_next | ratio | clean (>= 100, floor between) |
|---|---|---|---|---|---|---|
| 1e-5 | lo | 115 | 9.687e-07 | 1.582e-05 | 16.33 | no |
| 1e-5 | hi | 115 | 9.666e-07 | 1.486e-05 | 15.37 | no |
| 3e-5 | lo | 119 | 2.422e-05 | 4.058e-05 | 1.68 | no |
| 3e-5 | hi | 119 | 2.421e-05 | 3.774e-05 | 1.56 | no |
| 1e-4 | lo | 120 | 4.058e-05 | 7.765e-04 | 19.14 | no |
| 1e-4 | hi | 120 | 3.774e-05 | 7.015e-04 | 18.59 | no |

The recorded rho_max(k) (the k deepest decaying directions, 124 values per lambda_ref, the same at every floor) around the cuts:

| k | rho_max(k) lo | x previous | rho_max(k) hi | x previous |
|---|---|---|---|---|
| 109 | 1.076e-07 | 1.12 | 1.025e-07 | 1.10 |
| 110 | 1.077e-07 | 1.00 | 1.026e-07 | 1.00 |
| 111 | 1.077e-07 | 1.00 | 1.027e-07 | 1.00 |
| 112 | 1.078e-07 | 1.00 | 1.028e-07 | 1.00 |
| 113 | 9.504e-07 | 8.82 | 9.482e-07 | 9.23 |
| 114 | 9.676e-07 | 1.02 | 9.654e-07 | 1.02 |
| 115 | 9.687e-07 | 1.00 | 9.666e-07 | 1.00 |
| 116 | 1.582e-05 | 16.33 | 1.486e-05 | 15.37 |
| 117 | 2.361e-05 | 1.49 | 2.350e-05 | 1.58 |
| 118 | 2.363e-05 | 1.00 | 2.350e-05 | 1.00 |
| 119 | 2.422e-05 | 1.02 | 2.421e-05 | 1.03 |
| 120 | 4.058e-05 | 1.68 | 3.774e-05 | 1.56 |
| 121 | 7.765e-04 | 19.14 | 7.015e-04 | 18.59 |
| 122 | 9.395e-04 | 1.21 | 8.749e-04 | 1.25 |
| 123 | 3.330e-03 | 3.54 | 5.639e-03 | 6.45 |

**Reading (mine; each statement is from the tables above).**

- **Floor 0 reproduces det M's root.** 0.0455917679 (lo) and 0.0455917814 (hi) differ by 1.4e-08; against the quoted refined root 0.0455917 (seven digits) they are +6.79e-08 and +8.14e-08. At the root the smallest singular value of A is 9.4e-17 and 3.7e-17, against 2.1e-11 at floor 3e-5: consistent with the near-solutions the method removes.
- **The root depends on the cut.** Dropping 115 directions moves it by -1.00e-04 (lo) and -1.44e-04 (hi) from det M's; dropping 119 or 120 moves it by +1.59e-03 / +1.62e-03 (lo) and -1.00e-03 / -1.09e-03 (hi), and opens a lambda_ref spread of 2.59e-03 / 2.71e-03. At k_c 55 floors 1e-5 to 1e-4 gave one cut and a spread of 1.5e-7; here they give three cuts, a floor range of 1.72e-03 (lo) and 9.41e-04 (hi), and the cut with the smallest lambda_ref spread (115, 4.4e-05) still has 291 times k_c 55's.
- **The gap is not there at any floor.** rho_max(k) steps by 19.1 (lo) / 18.6 (hi) at k = 121, by 16.3 / 15.4 at k = 116 and by 8.8 / 9.2 at k = 113, and by less elsewhere: no consecutive ratio reaches 100 in the 124 recorded values, so t5's ratio bar fails for every floor, not only 3e-5. The directions k = 116 to 120 (rho_max 1.5e-5 to 4.1e-5) sit between the plateau at 9.5e-7 to 9.7e-7 (k = 113 to 115; k_c 55's rho_at_cut was 1.09e-6) and the step at k = 121 (7.8e-4 lo, 7.0e-4 hi). Whether they are near-solutions is what the data do not decide: removing them changes the root by 1.6e-3 and multiplies the lambda_ref spread by 59. I did not test whether they carry the matching and do not rule on it.
- **Floor 1e-6 is not inside a band here**: rho_max(115) = 9.69e-7 < 1e-6, so floors 1e-6 and 1e-5 give the same cut and the same roots (the k_c 55 scatter of floor 1e-6 does not appear).
- I did not move the floor and read no kappa order. A kappa shift from R2 and chord035 at floor 3e-5, lambda_ref lo, would sit on top of this state's own lambda_ref ambiguity (2.6e-03) and cut ambiguity (1.7e-03) unless the three states share the cut; t5 decides what to do with that.
- Cheap with the cache (6 to 11 s a root, the 12 block sets are on disk): the cuts between the ones run, by floors that fall between the lo and hi values of rho_max, are 5e-7 (cut 112), 2e-5 (116), 8.2e-4 (121) and 1e-3 (122). Not run; waits for t5.

**Scorecard** (predictions registered before the run, in the Predictions table above; the gap row is the 55% re-registered under t5's ratio bar before any number):

| item | registered | result | verdict |
|---|---|---|---|
| bar 1: interpolation <= 1e-12 at every block, 11 nodes | 75% | 5.3e-15 at the worst block (0.04194), blocks 0 to 11 from 1.5e-15 to 5.3e-15, block 12 2.1e-16 | met |
| every root reaches tol, except floor 0 | 70% | all ten reach tol, floor 0 included | met |
| floor 3e-5 in a clean gap for both lambda_ref (ratio >= 100) | 55% | ratios 1.68 (lo) and 1.56 (hi); the largest step of the whole sequence is 19.1 (lo) and 18.6 (hi), at k = 121 | missed |
| lambda_ref spread at floor 3e-5 <= 1e-5 | 55% | 2.59e-03 | missed |
| floors 1e-5, 3e-5, 1e-4 give one root within 1e-5 | 45% | range 1.72e-03 (lo), 9.41e-04 (hi): three different cuts (115, 119, 120) | missed |
| root at 3e-5 (lo) within 2e-3 of 0.0455917 | 30% | +1.59e-03 (lo), -1.00e-03 (hi): both within 2e-3 | met |
| floor 0 root within 1e-3 of 0.0455917 | 50% | +6.79e-08 (lo), +8.14e-08 (hi) | met |
| job wall 3 to 6 h | 60% (over the cap 15%) | 2:06:46 (7606 s; the driver's step 7622 s), under 3 h, the unregistered remainder | missed |
| peak memory <= 8 GB | 80% | 2.58 GB (cgroup MemoryPeak), max RSS 2.16 GB | met |

Expected number met 5.2 of 9; observed 5.
