# I1177-win2: the held-out D of the rerun, their predictions, and the run plan, written before any solve

Written 2026-12-05 (see this file's commit time in the raw repository), after t5's order that the rerun use held-out D because the criteria were written after the stored rows were seen. The criteria stay frozen at `b3deeed0c` (`criteria_rerun.md` as registered; later commits only add the two addenda about my controls C2 and C2', which are dropped and not used here). Nothing of any solve at these D has been seen. Seen before writing: the ladder fit's predictions (computed now by `hp/i1087/predict.py`, which reproduces the pilot's three predictions to all printed digits), the pilot's three direct values (for the guess distance), and the B3 laws.

## 1. The two D

**D_a = 259.9030.** The nearest below the fold I can ask a solve at without crossing it. The fold of the order-130 system is at W = 259.90330383 (#829) or 259.90361142 (#903's re-planned chain): 3.0e-4 and 6.1e-4 below. No run has visited it (the pilot's nearest is 259.8994, 0.0039 below W). It is where the FOLD and NO FOLD worlds of the planted test differ most: the sigma ratio R = sigma(D)/sigma(255.055) reads 0.006 to 0.016 in a square-root fold world (smooth factor 0.7 to 1.4) and 0.7 to 1.4 with no fold, a factor of about 100, against 36 at 259.8994.

**D_b = 259.0.** Between the pilot's 258.068 and 259.8994, in the rise of the near-crossing bump of sigma_3 and sigma_4 (their ratio goes 2.3 to 1.4 there). A fold world gives R = 0.30 to 0.60 here and no fold 0.7 to 1.4: both read NO FOLD under the frozen rule (R >= 0.3), so D_b does not discriminate by R. It tests what the pilot's three points could not: that B3's laws, the interpolation window for sigma_Delta and the delta prediction hold between the points, and, in the fit, it adds a point to the trend.

## 2. Predictions, from the frozen laws (nothing tuned)

| | D_a = 259.9030 | D_b = 259.0 |
|---|---|---|
| Delta from the ladder, E (`predict.py`, controls fired) | 1.683406259712713297992749530497685059456 +- 7.09e-20 | 1.683542639689176417291821731359891201126 +- 7.75e-20 |
| B1 bar = E + err_sum (err_sum <= 2.4e-20) | 9.49e-20 | 1.015e-19 |
| guess distance in Delta: degree 2 in 1/n through the pilot's direct values at D 255.055, 258.068, 259.8994, less the prediction | +3.7e-14 | -3.95e-12 |
| gain G = 1.1818e9 exp(0.00506 (263 - D)), within 25% | 1.2005e9 [9.00e8, 1.501e9] | 1.2060e9 [9.04e8, 1.508e9] |
| sigma_1, sigma_2 = 3.548e-10 exp(-0.00647 (263 - D)), within 25% | 3.4776e-10 [2.608e-10, 4.347e-10] | 3.4574e-10 [2.593e-10, 4.322e-10] |
| sigma_Delta (criteria section 1), within [0.5, 2] x the 250/263 log-linear interpolation | 1.1334e-6 [5.667e-7, 2.267e-6] | 1.1413e-6 [5.706e-7, 2.283e-6] |
| R = sigma_min,Delta(D) / sigma_min,Delta(255.055) | NO FOLD world 0.7-1.4; FOLD world 0.0055-0.0111 (W 259.90330) or 0.0079-0.0157 (W 259.90361) | NO FOLD 0.7-1.4; FOLD 0.30-0.60 |
| the same for 1/gain | NO FOLD ~ 1.0 (gain moved 0.5% over the pilot grid); FOLD ~ 0.008 | NO FOLD ~ 1.0; FOLD ~ 0.43 |

**Applying the frozen rule to a grid with more points near W.** B4's statistics are defined at the D nearest below W (criteria section 3, B4 (c)). With the new points, R is evaluated at every D below W within 0.01 of it that has a solve (259.8994 and 259.9030), against 255.055, and the fit uses all the grid's D below W (F draws) or all D (the real data, as in the pilot). FOLD if any R <= 0.1 or any fit |D* - W| <= 2.0; NO FOLD needs every R >= 0.3 and the fits >= 5.0 away. No threshold changes. The planted test was rerun on the new grid before this file (`planted_fold_1177_grid7.out`, grid 250, 255.055, 258.068, 259.0, 259.8994, 259.903, 263): P1 largest |D* - W| 0.670 (<= 2.0), P2 smallest 10.77 (>= 5.0), P3 0.1968, C1 fires (10.4), the R statistic reads folds 0.0056-0.0110 and smooth worlds 0.71-1.40: PASS, so B4 (a) holds on the grid with the new points.

**B5** is graded at #603's rows at equal D; there is no row at D 259.0 or 259.903. B5 stays as the pilot passed it (255.055, 258.068, 259.8994). For the new D the nearest chain row's departure from the prediction is information only, not a criterion.

**What would surprise.** Delta farther than the bar from the prediction (B1 fails: a finding about the fit or the band). Newton not reaching |F| <= 1e-48 at D_a (a fold-like loss of convergence). sigma_min,Delta at D_a below 0.3 x its 255.055 value (R <= 0.3 would be INCONCLUSIVE, <= 0.1 FOLD). The Delta-carrying set empty (B3). Any of these is reported as it is.

## 3. The run

Form S as the pilot did: `ladder_new.sh` (pinned tools of `I1177-mm5/tools`, blobs ladder_new.sh 3039e5b9, ladder_point2.sh e0cf5880, kstar_stage.sh c524e441, kmax_rule.py ea7e4776, checked against the originals before use), HP = a new worktree `D:\choptuik-i1177` at d40a9c62 with `hp/ks_gate.py` of 3b3bfc60 (blob a91c7363), KC 146, XL 0.7, MT 48, KMAX 23, KSBAR 1e-64, INNER_CHORD 0, `nice`/`timeout` as there. **Seeds: the nearest stored converged states, the pilot's own final states** `D255.0550`, `D258.0680`, `D259.8994` `tail/release_ls_h23_*.npz` (guess: degree 2 in 1/n, as in the pilot, from three states 0.8 to 4.8 apart instead of the ladder's 250, 300, 360), same for both points. Kernel: `C:/Users/nathan/Source/site_d100k` (#1122's build A, the one D 100000 uses on win2, read only: copied nothing, installed nothing there; PYTHONDONTWRITEBYTECODE=1), Python `C:/Users/nathan/Source/venv-i1177` (a fresh venv from requirements.txt, so the D 100000 venv is not used). **Deviations from the pilot**, recorded: (1) mm5's fastmul7 build became win2's site_d100k (same hp d40a9c62's Rust, multidouble's inline-relax 1613695a; the pilot's own multidouble commit is not stated in the folder); (2) the tools are byte-identical except that `PYTHONPATH=$SITE:$HP` becomes `PYTHONPATH="$SITE;$HP"` (Windows' separator; the D 100000 driver does the same), the diff and both blob hashes are kept in `I1177-win2/tools_diff.txt`; (3) threads 3 each, both at once (the pilot ran three at 3 and 4 threads), beside D 100000's tail at 5 threads; (4) the job's output on `C:/Users/nathan/Source/i1177-run` (D: is 98% full) and pushed to this folder every 30 minutes; (5) one OS: Windows.

Every Newton stage stops at its floor: a step that cuts max|F| by less than 10x ends the stage (the pilot's rule, AGENTS.md); no stage is restarted with other settings. Stop rules by hand: commit headroom under 12 GB or D 100000's tail failing. Then sv.py at kfreeze 3 (c9cf9248, `--w 6 --iters 16`, `--kfreeze 3`) on each final state, 3 threads each; then B1 to B4 and the fold test, graded by the frozen rules, on the grid with the two new points.
