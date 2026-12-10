# D 5.0 M 128: horizon series terms and the ks rule (t5, 10:51 UTC 10 Dec); written before the run

## Measurement (desk/horizon_terms.py, output desk/horizon_terms_D5.0.txt; t_n = max_k |c_n(k)| (x/sigma)^n, x 0.3, sigma 0.25)
| state | t at order 100 | 150 | 190 | 200 | last 3 orders (max) | ratio per order over the last 50 |
|---|---|---|---|---|---|---|
| M 128 call-13 checkpoint | 1.38e-06 | 1.66e-08 | 6.90e-11 | 1.95e-11 | 3.23e-11, 3.71e-11, 1.95e-11 (3.71e-11) | **0.8738** |
| M 96 start state of the lift (converged, dh170b) | 3.18e-24 | 5.78e-36 | 1.35e-44 | 4.10e-47 | 1.47e-46, 8.28e-47, 4.10e-47 (1.47e-46) | 0.5984 |
(M 128 is not monotone: the last three orders are 3.2, 3.7, 1.95e-11. The 0.1 to 0.2 spread of the ratio between neighbouring windows is: orders 100-150 0.914, 150-200 0.874.)

## The rule applied
- r = 0.8738 is below 0.9: the branch "converging, too slowly for ks 200".
- ks = 200 + ceil(ln(1e-32 / 3.7e-11) / ln r) = 200 + ceil(-49.66 / -0.1349) = 200 + 369 = 569, rounded up to a multiple of 20: 580, at most 400: **new ks = 400** (the cap decides).
- Note the cap: at a constant ratio of 0.8738 the tail at order 400 would be 3.7e-11 x 0.8738^200 = 7e-23, not 1e-32. So the rule's ks leaves the horizon floor at about 1e-22, above the 1e-28 floor t5 predicted and below the accept 1e-25 only if the ratio improves with order (it did: 0.914 then 0.874 per 50).

## Run
Same command as the --jac=dd run (jac_dd/run_step.sh) with `--ks=400` in place of `--ks=200`, in folder ks400/, resumed from the CALL-13 checkpoint (states/lift1231_p1_D5.0000_M128_ckpt.npz; I put that file back into hp/data, the dd run's two-call checkpoint is kept as jac_dd/snap/ckpt_104724.npz). The resume fingerprint does not contain ks (lowD_dd.start_fingerprint), so the checkpoint is taken; if the log says "from another start", the run starts from the M 96 state and I stop it (13 f64 calls would be redone) and report.
Stop rules (t5): a call over 30 min, unit memory over 24 GB, an accepted call above 1e-25 that cuts |F| by less than 10x (read as before, any accepted call); backstop RuntimeMaxSec 7200 s.

## Predictions (mine; t5's: |F| 1.1e-11 -> floor near 1e-28 in 2-3 exact calls, tail_h below 1e-30, sens_max back near 5)
- Start |F| at the resume (ks 400, same state): 1e-20 (range 1e-22 to 1e-17), set by the other blocks (6e-21), since block 11's 1e-11 is the truncation beyond order 200: 70% below 1e-18.
- Converges (F below 1e-25, pass 2 at its floor): 60% in 2-4 exact calls. It reaches t5's 1e-28 floor: 40%.
- tail_h at the end: below 1e-30: 15% (the constant-ratio 7e-23 is the main reading; the end value is 1e-22 to 1e-30); sens_max 328 -> below 20: 60%.
- Call wall: 200-500 s (ks doubles the series jets under the exact Jacobian: 158-171 s at ks 200); peak memory 1.2-3 GB.
- The stop rule fires at about 1e-22 (a floor from a tail of 7e-23): 25%.
- If the lift converges, Delta stays within 1e-10 of 3.2217019446309 and moves from the M 96 value 3.221701944626664 by 4e-12.
