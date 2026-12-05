# I1177-win2/step3: the held-out check of option C at D 253.06821491606533, written before the run

Written 2026-12-05 (see this file's commit time in the raw repository), per t5's order: the weak rows of the band take the ladder fit's value with err = its E, and one direct solve at the band's low end,
where no direct solve exists, checks that. Nothing of a solve at this D has been seen.

## C's value and E at this D

`hp/i1087/predict.py` of main (the ladder fit's rule on the 22 records of `I1098-mac-a/ladder_records`, D 250 to 20000, its planted calibration with 40 seeds and its two controls; `band_C.log`, `band_C.csv`, `band_C.json`
here, 140 targets in one run, 1 min 21 s: coverage of T1 to T3 passes, control "tight" and control "shift" fire). The same run reproduces the rerun's predictions at D 259.0 and 259.903 to every printed digit.

| | |
|---|---|
| D | 253.06821491606533 |
| C, the ladder fit's Delta | **1.684462469531381403457390436302856976274** |
| E = F_t max(h, s) | **1.3787814512170068e-19** (F_t 1.00; h 1.3788e-19 the candidates' half range, s 2.36e-22 the central fit's data error); central fit 1/D, D_min level 0, K 12 of 12 candidates |
| the row's current value and err | chain_fit 1.684462434967904859..., err 3.0e-06 (weak pivot): 3.5e-8 below C, as its err allows |

## The pass bar, fixed now

**|Delta_direct - C| <= E = 1.3787814512170068e-19**, Delta_direct the pilot's `ladder_record.py` Delta (final state, octo-double |F| <= 1e-48). I also report the difference against E + err_sum (err_sum expected near 6e-21).
Expected size from the seven checks (the direct solves at D 259.0, 259.903, 255.055, 258.068, 259.8994 and the three of #1087): 2e-22 or less, a few hundred times inside E.

## The run, as the rerun's (`ladder_new.sh`, pinned tools and blobs checked against the originals, HP d40a9c62 + ks_gate 3b3bfc60, kernel `site_d100k`, venv-i1177, 3 threads, BelowNormal, beside D 100000)

Seeds (the three nearest stored M 32 states): `D250_h31.npz` (blob 32b25094..., kfreeze 31), `release_ls_h13_D255.0550.npz` (6a144742...), `release_ls_h13_D258.0680.npz` (2dd8ec5d...), the pilot's (the guard of form_s_lastnode.py,
main 8f52b7ec, refuses a state that is not M 32: all three are M 32). Output `I1177-win2/pilot253/D253.06821491606533`. Predicted guess distance in Delta (degree 2 in 1/n through those three, less C): **+4.046e-11**.

Predicted times (win2's rerun actuals, 0.65 to 0.75 of the pilot's on mm5; the log is read at twice the figure in brackets): guess + jump 15 s (1 min); M 32 release h5 to h11 11 min (22); h13 at M 32 13 min (26); M 48 tail 65 min (130); k* stage 10 min (20); whole job 100 min (200).

## Stop rules (step3_plan.md section 4), fixed before the run

1. Every Newton stage stops at its floor (a step that cuts max|F| by less than 10x); no stage is restarted with other settings.
2. The guess's Delta off the final Delta by more than 4.0e-10 (ten times the prediction), or the jump not converging from the guess, ends the run and the plan: the predictor is wrong; reported with the numbers.
3. B1 as above; B2: final octo-double |F| <= 1e-48, k* rc 0, ks gate change <= 1e-64, err_xcheck_M <= err_sum.
4. The log is read at twice the predicted time of each step; nothing runs when commit headroom is under 12 GB or D 100000's tail fails.
5. A failed 1 to 3 is reported as it is; C's rows are then not proposed for D 253 to 254.4 (where the fit extrapolates from the same side) until t5 decides.
