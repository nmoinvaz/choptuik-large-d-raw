# SUPERSEDED by forecast_D3.03_M320_vsn.md (t5's order of 04:04 UTC: valley layout with two Newton steps)

# Forecast, D 3.03, M 320 (p5y), job 2, `--match out --plan stored`, `--newton 0`, sigma 7.0200, `--tol 1e-15 --max_it 16`, block, 8 threads (written 2026-12-13 02:09 UTC, before the main run; lane B after job 5b)

Order: t5 (hc 01:58 UTC): job 2 cut to the stored plan as job 4, no Newton, no compare; his reason: the fresh-plan |F| 6.4e-7 moved lam by about 2.8e-11 relative at D 3.011, so at D 3.03 (1.1e-8 fresh |F|) it would move it by about 5e-13, far below the M 320 to 384 change, and the table's D 3.03 row stays the stored-plan state. This replaces the first version of this file (own plan, `--newton 2 --compare --save`, whole run about 9 h by the probe's 7217 own-plan steps; it is in the raw repository's history at commit 59a329ff9).
Check on the stored plan (`D3.03_M320_out/check.log`): |F| 1.255e-16 (chart pilot rebuilt, plan stored, match out); control (`--mutate=chart`) 3.584e-08 fires (2.9e8 times). The earlier own-plan check was 1.320e-08 (waived). The check row is the state's own floor, which for this pilot chart is 1e-16, not the 1e-28 of the designed charts. No Newton step: the residual's effect on lam is about 1.9e-4 per unit |F|, so 2e-20.
Sigma by interpolation (t5's rule): quadratic (desk/next_sigma.py) through D 3.04 (6.512924), 3.026 (7.272968) and 3.02 (7.735430): lam(D 3.03) 7.019987, SIGMA 7.0200; through the four measured points (adding D 3.011) 7.0199; linear through D 3.04 and 3.026: 7.0111. D 3.03 is inside the measured range. Mixed M (the D 3.026 point is M 384, the others M 320) shifts the reading by the M 320 to 384 change, about 1e-7 or less here, small beside the interpolation's 3e-4. Expected |lam - sigma| about 1e-3, ratio 0.55 d about 5e-4.

Basis: stored plan 3226 steps (meta segs; my count equals t5's stored count here). Calibration at 8 threads M 320: job 5 factored 4583 steps in 14397 s (3.14 s per step) and iterated at 189 s per step (0.041 s per plan step); job 3 at 10 threads: 2.79 s per step, 1.03 MB of max RSS per plan step (2.61 GB at 2543). Step law (desk/steps_law.py): d about 1e-3: changes 3e-4, 2e-7, 1e-10, 6e-14, 3e-17, so the bar (|dlam| at most 7e-15 and correction at most 1e-15) is met at step 5.

| quantity | forecast | range |
|---|---|---|
| factor seconds | 10100 s | 8000 to 13500 |
| peak memory (max RSS) | 3.2 GB | 2.5 to 4.3 |
| steps | 5 | 4 to 6 |
| seconds per step | 133 s | 100 to 190 |
| whole run | 10900 s | 8800 to 15000 |
| lam | 7.0200 | 7.015 to 7.025 |
| lam - sigma | 0 | -3e-3 to +3e-3 |
| last \|dlam\| / lam | 1e-17 | 1e-21 to 1e-15 (the bar) |
| residual max\|M(lam)x\|/max\|x\| | 1e-19 | 1e-22 to 1e-15 (the bar) |
