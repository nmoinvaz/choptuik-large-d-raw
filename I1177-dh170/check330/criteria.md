# I1177-dh170/check330: the held-out check of option C at D 330.0, written before the run

Written 2026-12-05 12:48 UTC, per t5's order (check256 PASS accepted, #1177 comment 7438116598): the series rows of D 260 to 390 are to move to the ladder fit's value C. D 330 is the
series row farthest in 1/D from any full solve (between the direct solves at D 300 and D 360). Nothing of a solve at this D has been seen.

## C's value and E at this D

`hp/i1087/predict.py` of main a65a488c (worktree `~/Source/choptuik-1177-main`), on the 22 records of `I1098-mac-a/ladder_records` of the raw tree at d752786bf, python-flint 0.9.0 (venv 1058b).
Files here: `predict/pred_330.0.{log,csv,json}` (the run) and `predict/pred_256.5686101485725.*` (the control).

| | |
|---|---|
| D | 330.0 |
| C, the ladder fit's Delta | **1.675079635756543475633497355074948683781** |
| E = F_t max(h, s) | **2.1807529325733975e-22** (F_t 1.0315, planted-calibrated above 1; h 2.1141e-22, the candidates' half range; s 6.801e-23, the central fit's data error); central fit 1/D, D_min level 0, 13 terms, 12 candidates |
| what E is | an estimator error, planted-calibrated (T1 to T3 cover 100% of their n 20, 19, 20 plants), not an enclosure; the candidates' range is -3.61e-22 to +6.18e-23 about C |
| the series row | 1.6750796357739699183215519258294288, err 1.69e-10 (`data/delta_series.csv:track_c`); C is 1.7426e-11 below it (0.103 of its err) |

Controls of the run (the pinned command's own): checks pass (T1 to T3 cover >= 90%), control "tight" fires, control "shift" fires, exit 0. Two disclosures:

1. The shift control fires thinly at D 330.0: the prediction moved by 2.50e-22 against E 2.18e-22 (1.15 times).
2. My first run took the two targets 330.0 and 256.5686101485725 together and exited 1: the shift is sized from the first target's E (2.2e-21), which is 0.02 of E at D 256.57, so it could not fire there
   (`predict/pred_2targets.log`; C and E of both targets are the same digits as in the single-target runs). Run one target at a time, both exit 0.

Control of the desk: the D 256.5686101485725 run reproduces check256's C 1.683914577329118418177525857633199519693 and E 9.837876637130702e-20 (`I1177-win2/step3/band_C.csv` row 33) to every digit.

## The pass bar, fixed now

**|Delta_direct - C| <= E = 2.1807529325733975e-22**, Delta_direct the `ladder_record.py` Delta of the final state (octo-double |F| <= 1e-48). Also reported: the difference against E + err_sum
(err_sum expected 1.7e-25, as the D 300 and D 360 records), in units of E, and against the series row (value and err).

**Prediction, written before the run: |Delta_direct - C| <= 1e-22** (0.46 E; central expectation 5e-23). The three highest-order candidates (K 13) agree to 1.4e-24, the K 12 ones differ by -2.8e-23,
and only the K 11 level-1 ones by -1e-22 to -3.6e-22. The bar is 450 times tighter than at D 256.57 (E 9.8e-20, observed diff -1.85e-22), where it was set by the extrapolation to the low end of the
ladder. Here the fit interpolates between two records. A diff above 1e-22 inside E is reported as a miss of this prediction, not as a pass. Against the series row: expected Delta_direct - series = -1.74e-11
(0.10 of its err 1.69e-10); outside its err would mean the series err is understated, which I report as a finding (it does not set the exit status).

`grade_330.py RECORD.jsonl` computes all of it (exit 0 iff the bar, the D string, |F| <= 1e-48 and err_xcheck_M <= err_sum hold). `--selftest`: +-0.5 E pass, +-2 E, a wrong D, |F| 1e-40 and
err_xcheck_M above err_sum fail, and a record at series + 2 err reads OUTSIDE (exit 0, run before this run). With the bar mutated to `bar = True` the selftest exits 1. A planted record at C + 0.5 E exits 0
and with `--mutate=shiftC` (C + 3 E) exits 1.

## The run (dh170, nothing to build; as check256)

| item | here |
|---|---|
| tools | `~/Source/i1177-run/tools`: ladder_new.sh 3039e5b9, ladder_point2.sh e0cf5880, kstar_stage.sh c524e441, kmax_rule.py ea7e4776 (blobs checked by the driver) |
| HP | worktree `~/Source/choptuik-1177` at d40a9c62, `hp/ks_gate.py` of 3b3bfc60 (blob a91c7363) |
| kernel | `~/Source/site_A170`, #1122 build A (i1098-hpA f91c9c1e), native Linux AVX2 build; the same binary as check256 |
| Python | `~/Source/choptuik-large-d-1058b/.venv` (numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, python-flint 0.9.0) |
| env | HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 (set by ladder_point2.sh), KSTAR_CAP=12h |
| call | `ladder_new.sh 330.0 146 6 OUT SEEDS 0.7 48 23`; KS 512, A 8.0, KS0 390 (the tool's formulas for n = 328), KSBAR 1e-64, INNER_CHORD 0 |
| threads | 6, `nice -n 10`, MemoryMax 20G; idle machine (load 0.15, MemAvailable 22 GB at 12:45) |
| output | `~/Source/choptuik-large-d-raw/I1177-dh170/check330/D330.0` |

Why KC 146, XL 0.7, M 48, KMAX 23: both neighbouring ladder records, D 300 and D 360, are kc 146, kt 36, with err_kc measured 0.0 (kc + 20 changes nothing at 1e-48, D 300). The seeds' last node is 0.7,
which is XL. The tail's kmax rule (kmax_rule.py, h25 if h23 stepped or the fall is slow) runs after the tail as in check256. kc 180 starts at D 432.

Disclosed differences and limits:
- The kernel binary is native Linux; a bit check of this exact binary on the recipe has not been done (the #1157 checks passed for main's build here).
- The pinned form_s_lastnode.py of d40a9c62 has no M = 32 guard; `m32_guard.py` applies main's (8f52b7ec) rule to the seeds first, with an M 48 control that must be refused.
- The seeds D 300 and D 360 are two of the 22 records the fit is built on. The final Delta does not depend on the guess (the Newton solves fix it), so the check stays a check of C.
- The ladder records D 300 and D 360 are M 32 finals; this solve ends at M 48 with err_xcheck_M from the h13 re-converge (the M 32 to 48 shift at D 300 is 7.3e-26).

## Seeds: the three nearest stored M 32 states, by |D - 330| (the rule of band_plan.py and of check256)

| state | |D - 330| | 1/(D-2) distance | blob | where from |
|---|---|---|---|---|
| release_ls_h13_D300.0000.npz | 30 | 3.07e-4 | 04116df9000ed7b385f8761d852310e2b9e30f37 | I1098-mm5/fix6/D300_u6: the h13 state the ladder record of D 300 was tailed from (ks 306, u horizon) |
| release_ls_h13_D360.0000.npz | 30 | 2.56e-4 | 572bc483fc379317b8c9bf0b64add16431ea4ad3 | I1098-dh610/ladder/D360/rls: the ladder's h13 (ks 557, Moebius) |
| release_ls_h13_D267.0000.npz | 63 | 7.25e-4 | 61285210a5b851d14ec448df90cdb6c14fee067c | I1087-mm5/D267/rls13 (ks 820) |

All three: M 32, 577 unknowns, kfreeze 13, nodes 0.3 to 0.7 (read by load_o; `guard.log` of the run repeats this with the control). The guess uses the inner unknowns only, so the ks and horizon of a seed do not enter.
The third seed is a near-tie in 1/(D-2): D 432 (blob 18b932d6..., `I1098-mm5/ladder/D432/rls`, kc 180) is 7.23e-4 away. By D, D 267 is nearer (63 against 102), which is the rule used so far, so D 267. Other direct
solves within 100 of D 330: D 263 (67), D 265.08 (65), D 400 (70, err 8.7e-10, no stored M 32 state); D 267 is the nearest after D 300 and D 360.

Predicted guess distance in Delta (degree 2 in 1/(D-2) through the three seeds' final Delta, as band_plan.py's `guess`, mpmath 50 digits): guess less C **-1.9768e-8** (less the series row -1.9786e-8).
For the other third seed the same rule gives D 300, 360, 432: +2.0022e-8; D 263, 300, 360: -2.1333e-8. This is 3000 times the distance at check256 (6.8e-12): the points are 30 apart, not 1.5.
The seeds' h13 Delta differs from their final Delta by at most 1e-16, far below this. Whether the jump converges from a guess 2e-8 off is untested; it is the first thing the run shows (0.5 min).

## Predicted times

The measured times of the check256 run (D 256.57, 6 threads, this machine, ks gate 810) times 1.3: the expected gated ks, 990 or 1090, over 810 (the gate steps by 100 from KS0 390,
and the need at n = 328 is about 1040 at check256's 3.18 n). Whether the cost goes with ks is a guess; the range is 1.0 to 1.7 times. The log is read at twice the figure in brackets.

| step | check256 measured (min) | predicted here (read at) |
|---|---|---|
| guess + jump | 0.3 | 0.5 (1) |
| M 32 release h5 to h11 | 11.4 | 15 (30) |
| h13 at M 32 | 14.4 | 19 (38) |
| M 48 tail h13 to h23 | 68.7 | 89 (178) |
| k* stage | 10.7 | 14 (28) |
| whole job | 105.8 | 137 min = 2.3 h (274) |

## Stop rules (as check256), fixed before the run

1. Every Newton stage stops at its floor (a step that cuts max|F| by less than 10x); no stage is restarted with other settings.
2. The guess's Delta off the converged jump's Delta (at once, `guess_dist.py` of the guess and the jump states, stop 1.98e-7) or the final Delta (at the end) by more than 1.98e-7 (ten times the prediction),
   or the jump not converging from the guess, ends the run and the plan: the predictor is wrong; reported with the numbers.
3. B1: |Delta_direct - C| <= E; also reported against E + err_sum. B2: final octo-double |F| <= 1e-48, k* rc 0, ks gate change <= 1e-64, err_xcheck_M <= err_sum.
4. The log is read at twice the predicted time of each step. Nothing runs when MemAvailable is under 12 GB (checked at the start and at every read); the unit runs under MemoryMax=20G.
5. A failed 1 to 3 is reported as it is, with numbers; the series rows of D 260 to 390 are then not proposed for option C until t5 decides. A pass reports the diff, E, E + err_sum, the series row and the times
   against these predictions, and every miss of them.

## What the run files are

`D330.0/` has the layout of `check256/D256.5686101485725/` (guess, jump, rls, rls13, tail, kstar, run.log, job.log, pre.log, guard.log), `record.jsonl` (make_record_dh170.sh, ladder_record.py of d40a9c62)
and `grade.txt`. Raw output stays in this folder of the raw-data repository; nothing is written elsewhere.

## Change of the verdict (t5, hc after the launch; written 2026-12-05 12:49 UTC, while the solve is in its M 32 release, before any Delta of the final state)

t5's order: at D 330 the fit's E (2.18e-22) is below this recipe's own err_sum (3.64e-22 at D 256.57, 1.5e-21 at D 253.07), so `|direct - C| <= E` alone can fail on the solve's error, not the fit's.
Grade both. **The verdict is now |Delta_direct - C| <= E + err_sum**, err_sum of this run's record. The bar of the section "The pass bar, fixed now", `|diff| <= E`, is reported as written on a second line and does not set the exit status.
The prediction `|diff| <= 1e-22` stays as written. B2 (|F| <= 1e-48, k* rc 0, ks gate change <= 1e-64, err_xcheck_M <= err_sum) and stop rule 3 are as before, with B1 now this verdict.

Premise check, my error. The section "The pass bar" said err_sum is expected near 1.7e-25. That figure is from the ladder records of D 300 and D 360 (err_sum 1.67e-25 and 1.72e-25: M 32 finals at kfreeze 31 and 23,
err_xcheck_M 7.3e-26 and 4.8e-26). This recipe ends at M 48 after a kfree 13 release, and its err_xcheck_M includes the pending at release: at D 256.57 err_sum was 3.642e-22 (err_xcheck_M 2.729e-22,
err_resid 9.1e-23, err_tail 2.0e-25; check256/D256.5686101485725/record.jsonl). t5's reading is right and my 1.7e-25 is withdrawn.
Written before the result: err_sum of this run between 1e-22 and 1.5e-21 (this recipe's two values so far), so E + err_sum between 3.2e-22 and 1.7e-21 (1.5 to 8 E).
The E-only line can therefore fail at a diff my prediction (<= 1e-22) allows only above 2.18e-22; a diff in 2.18e-22 .. E + err_sum reads FAIL on the second line and PASS on the verdict, and I report it so.

`grade_330.py` is changed to this verdict. Controls, run at this time: `--selftest` exits 0 (11 planted cases: C +-0.5 E pass both lines; C +-1.5 E pass the verdict and fail the E-only line at err_sum 3.6e-22;
+-1.05 (E + err_sum), +3 E, series + 2 err, a wrong D, |F| 1e-40 and err_xcheck_M above err_sum fail); with the verdict mutated to `bar = True` the selftest exits 1; with it mutated back to E alone the
selftest exits 1 (the two +-1.5 E cases read WRONG); a planted record at C + 1.5 E exits 0 and with `--mutate=shiftC` (now C + 3 (E + err_sum), so it fires at any err_sum) exits 1.

Observed before this change was written (not used by it): the jump converged from the guess at 12:48:07 UTC. Guess less jump Delta -1.9769e-8 (`guess_dist.log`), against the written -1.9768e-8 (held; stop 1.98e-7, inside).
The ks gate chose ks 790, not the 990 or 1090 written under "Predicted times" (a miss; check256 had 810), so the cost per step is likely nearer 1.0 than 1.3 times check256's. The times above stay as written, and I report the
measured ones against them.
