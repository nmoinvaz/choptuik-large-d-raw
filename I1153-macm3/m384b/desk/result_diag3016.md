# desk/result_diag3016: jac_diag --w 4 at the M 384 seed at D 3.016 (2026-12-10 06:17 UTC)

Run 05:13:43 to 06:09 UTC; f64 step 3287 s (|F| 2.5819, |dz| 1.67e2, pivots 4.19e-13..7.01e2); subspace 38 s. diag3016/, weak vectors diag3016/diag384w4_D3.0160_M384_weak.npz, shares desk/weak_shares_3016.out (desk/weak_shares.py).

| j | sigma | p1 share | p1 weight k10 / mean / k90 | above k 251 | above k 329 |
|---|---|---|---|---|---|
| 0 | 4.85e-19 | 0.9999 | 37 / 103 / 175 | 0.002 | 0.000 |
| 1 | 4.05e-18 | 0.9996 | 45 / 112 / 181 | 0.001 | 0.000 |
| 2 | 7.91e-18 | 0.9999 | 49 / 101 / 141 | 0.004 | 0.000 |
| 3 | 2.40e-17 | 0.9991 | 15 / 51 / 107 | 0.002 | 0.000 |

Start residual of the seed (F blocks of the same run): total |F| 2.58, centre block 2.58 (the a component, theta index 18, k of max 63); node blocks 1e-3 to 1e-8 as at 3.020. The M 320 source state m317_D3.0160_M320.npz has centre residual 7.7e-21 (jac_diag --blocks_only, desk-run 06:13 UTC, blk320_3016/). The 3.018 seed (blk3018/): centre 1.10e-3, same place (a, theta index 18, k 63); the 3.020 seed: centre 7.1e-5.

| D (M 384 seed) | start |F| | centre block | smallest pivot / sigma_min |
|---|---|---|---|
| 3.028 | (call cut 1855x at 3.022) | | pivot 4.2e-5 |
| 3.024 | | | pivot 3.8e-5 |
| 3.020 | 5.41e-4 | 7.1e-5 | pivot 1.7e-8, sigma_min 1.55e-15 |
| 3.018 | | 1.10e-3 | (running) |
| 3.016 | 2.58 | 2.58 | pivot 4.2e-13, sigma_min 4.85e-19 |

Scoring (predictions in desk/predict_diag3016_3018.md): sigma_min bucket "about 1e-15 or below 1e-12": hit (4.85e-19, below my 1e-13 central). Four weakest all p1 at 0.99 or more: hit. Share above k 251 of 0.7 to 0.95: MISS (0.00 to 0.004; these are low and mid harmonics, k 15 to 181, not the top band as at 3.020). Share above k 329 in 0.1 to 0.7: MISS (0). Wall 3287 s: the corrected estimate (about 3000 s from 1619 steps) was 10 percent low; the first (4360 s) was 33 percent high.

Reading. t5's rule (sigma_min about 1e-15 at 3.016 means the weakness is M 384's at every D) is met by the number but not clean: the seed is not near a solution (centre a residual 2.58 where M 320 has 1e-21), so this Jacobian is that of a point off the solution, and a sigma_min of 5e-19 there says little about the converged M 384 Jacobian. What the data do say: the resample's centre a residual grows from 7e-5 (3.020) to 1.1e-3 (3.018) to 2.58 (3.016), all at the same place, while the pivot falls 4e-5, 4e-5, 1.7e-8, 4e-13. The two move together. I did not find the cause (a state-dependent piece of the centre a equation at M 384 on the new grid that the M 320 collocation does not see). Not tested: whether a converged M 384 state at 3.016 has the weak directions.
