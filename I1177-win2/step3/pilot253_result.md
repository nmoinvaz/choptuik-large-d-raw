# I1177-win2/step3: the result of the held-out check of option C at D 253.06821491606533

Run 2026-12-05 09:21:47 to 11:00:49 UTC on win2 (job rc 0, 99.0 min), the run and the bar of `pilot253_criteria.md` (written and posted before the run, #1177 comment 7435587751). Folder `../pilot253/D253.06821491606533`, record `record/direct_s.jsonl` (`hp/ladder_record.py` of d40a9c62, state `tail/release_ls_h23_D253.0682.npz`, blob 7d91c208...).

## B1, the bar fixed before the run: |Delta_direct - C| <= E = 1.3787814512170068e-19

| | |
|---|---|
| C, the ladder fit's Delta | 1.684462469531381403457390436302856976274 |
| Delta_direct (record) | 1.684462469531381403457269548582389879729 |
| direct - C | **-1.209e-22** |
| E | 1.3788e-19 |
| \|direct - C\| / E | **0.0009** (0.09% of E) |
| err_sum of the record | 1.4876e-21 (err_resid 6.13e-23, err_tail 2.06e-25, err_xcheck_M 1.4261e-21) |
| \|direct - C\| / (E + err_sum) | 0.0009 |

**B1 passes**, by a factor of 1140. The difference has the sign and size of the eight checks in `notes/LADDER_BAND.md` (-1.65e-22 at D 255.055 to -2.01e-22 at D 259.9, -1.68e-22 at D 267): -1.21e-22 here continues the same smooth curve (it shrinks toward the low end).

## B2 and the stop rules

| | bar | actual |
|---|---|---|
| final octo-double max\|F\| | <= 1e-48 | 3.74e-58 |
| k* stage rc | 0 | 0 (re-converge 2.41e-50 to 8.51e-76, shift 8.9e-32) |
| ks gate (octo-double residual change, ks 800 to 900) | <= 1e-64 | 4.39e-70 |
| err_xcheck_M | <= err_sum | 1.4261e-21 <= 1.4876e-21 |
| the guess's Delta off the final Delta (stop rule 2) | <= 4.0e-10 | +4.0459e-11 from C (+4.046e-11 predicted) |
| the jump converged | yes | yes (rc 0, 14 s) |

All pass. No step reached twice its predicted time; no log was read for that reason (the watcher `watch_pilot253.sh` checked each minute). sv.py (kfreeze 3) was not run: the criteria did not ask for it.

## Times (predicted, from the rerun's actuals; actual)

| step | predicted | actual |
|---|---|---|
| guess + jump | 15 s | 14 s |
| M 32 release h5 to h11 | 11 min | 11.3 min |
| h13 at M 32 | 13 min | 9.5 min |
| M 48 tail h13 to h23 | 65 min | 67.2 min |
| k* stage | 10 min | 10.5 min |
| whole job | 100 min | 99.0 min |

## What it says, and not

One more point on the fit's side of the table: the fit's value matches a full solve at the band's low end, where no direct solve existed, to 1.2e-22, 0.09% of E. Nine direct solves from D 253.068 to 267 now sit within 2.1e-22 of the fit.
Stop rule 5 does not apply (nothing failed). It does not test D 250 to 253 (the fit's data end at the record D 250) or non-analytic terms; the caveats of `notes/LADDER_BAND.md` stand.
