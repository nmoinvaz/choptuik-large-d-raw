# pred_k10: operator or state at M 512 (#1217 order k10), written 13:28:17 UTC before the run

State: `states/k10_c_D3.0220_M512.npz` = k4's (c) (`states/seed_rn_D3.0220_M384.npz`, D 3.0220) resampled exactly to M 512 with `tools/build_seed_nh.py` (selftest 384 -> 512 -> 384 ok, 5.2e-16; mutations 1, 2 exit 1). Premise correction: (c) is not converged at M 384. It is (b), the converged M 320 state (|F| 9.4e-17), resampled to M 384 with |F|_2 1.7e-3, so its harmonics above M 320 are zero. At M 512 it has zero harmonics 321..511 against 385..511 for the (a) resample of k9. Same D, same chart and plan as (a), so the vectors can be compared. The converged M 384 state at the other D (q384_D3.0320) is not used.
Run: `tools/run_weak_k10.sh`: `weak_dir.py --plan asked --w 8 --threads 14` then `tools/k9_cross.py`, alone, cap 7200 s each. Overlap: `tools/k10_overlap.py` on the two _X.npz files (controls: A with A is 1, a random vector is below 0.05; --mutate exits 1).

Rule (t5's, unchanged): OPERATOR if sigma_1 <= 1e-8 and the weakest vectors are centre block, odd, median k/M in 0.3..0.7, and |<x_1(c), x_1(a)>| >= 0.9. STATE if sigma_1 >= 1e-7 with the weakest vectors at the band edge (median k/M >= 0.9). Else AMBIGUOUS, stop and post. I add, outside the rule, the principal cosines of the 2- and 4-vector subspaces, because sigma_1 and sigma_2 of (a) differ by only 25% and x_1 may be a mix of the pair.

Predictions:
1. sigma_1(c) <= 1e-8: 70%. If so, within a factor 3 of (a)'s 2.879e-9: 70%. >= 1e-7: 12%. Between: 18%.
2. Weakest vectors centre block odd: 85%. Median k/M of x_1 in 0.3..0.7: 70%.
3. |<x_1(c), x_1(a)>| >= 0.9: 40%. Principal cosine of the 2-subspace both >= 0.9: 60%. The (c) vectors differ from (a)'s in the zero harmonics (321..384 are content in (a) and zero in (c)), and sigma_1,2 are not a 3% pair, so a mix is likely.
4. Verdict: OPERATOR 35%, STATE 12%, AMBIGUOUS 53% (the overlap clause is the likeliest to fail).
5. |F|_2 on the asked plan: finite (0 non-finite) 90%; between 3e-4 and 1e-2 70%.
6. Controls of weak_dir pass 90%; k9_cross reproduces the run, bisected plan equal to 1e-6 relative 85%.
7. Wall: f64 step 3400..4200 s (same size and plan class as (a), 3712 s), total 4300..5400 s (75%), under the cap 90%. Peak RSS 2..3 GB.

## Scored 14:56:08 UTC
Data: `out/weak/k10_*`, README "Order (k10)". Verdict by the rule: AMBIGUOUS.
1. sigma_1(c) <= 1e-8: right (9.717e-9, 3% under the line). Within a factor 3 of (a)'s 2.879e-9: wrong (3.4 times above). Not >= 1e-7.
2. Weakest vectors centre block odd: right (all 8, odd share 0.999999996 or more). Median k/M of x_1 in 0.3..0.7: wrong (0.826; x_2 0.850, x_4 0.865, x_3 0.311, x_5..x_8 0.54..0.58).
3. |<x_1(c), x_1(a)>| >= 0.9: wrong (0.108). Principal cosines of the 2-subspace 0.304 and 0.069 (wrong), of the 4-subspace 0.46 at most.
4. Verdict AMBIGUOUS 53%: right (OPERATOR 35% and STATE 12% did not happen).
5. |F|_2 on the asked plan finite, in 3e-4..1e-2: right (1.9396e-3, 0 non-finite; stored plan 14336 non-finite).
6. weak_dir controls pass: right. k9_cross reproduces and the bisected plan (8944 steps against 4472) equals the asked plan to 1e-6: right (3e-14).
7. Wall: f64 step 3310 s (predicted 3400..4200: wrong, low), weak_dir 4114 s (predicted total 4300..5400: wrong, low), cap kept: right. Peak RSS 4.13 GB (predicted 2..3: wrong).
