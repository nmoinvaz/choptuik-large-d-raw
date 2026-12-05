# I1177-dh170/check256: the held-out check of option C at D 256.5686101485725, written before the run

Written 2026-12-05 10:50 UTC, per t5's order (#1198 closed, #1177 next): the 135 weak rows of D 253 to 260 take the ladder fit's value C with err = its E. win2 checks C at the low end (D 253.068,
`I1177-win2/step3/pilot253_criteria.md`, the model of this file). This solve checks it at the band's middle, at the row farthest from any direct solve once D 253.068 is done. Nothing of a
solve at this D has been seen.

## C's value and E at this D

From `I1177-win2/step3/band_C.csv` row 33 (`hp/i1087/predict.py`'s run of `band_C.log`, 140 targets, the 22 records D 250 to 20000; the same run reproduces the rerun's D 259.0 and 259.903):

| | |
|---|---|
| D | 256.5686101485725 (the label `256.5686101` in `band_C.csv` is `mp.nstr(D, 10)`; predict.py parses the full string, `TARGETS = [mp.mpf(t) ...]`, and band_plan.csv row 33 gives the same 30 digits at the full D) |
| C, the ladder fit's Delta | **1.683914577329118418177525857633199519693** |
| E = F_t max(h, s) | **9.837876637130702e-20** (F_t 1.00; h 9.8379e-20, the candidates' half range; s 3.6314e-22, the central fit's data error); central fit 1/D, D_min level 0 (D0 250), 12 of 12 candidates |
| what E is | an estimator error, planted-calibrated (T1 to T3 cover 100% of their n 20, 19, 20 plants), not an enclosure; the candidates' range is -4.12e-20 to +1.56e-19 about C |
| the row's value now | chain_fit, err 9.0e-4 (weak pivot) |

## The pass bar, fixed now

**|Delta_direct - C| <= E = 9.837876637130702e-20**, Delta_direct the `ladder_record.py` Delta of the final state (octo-double |F| <= 1e-48). I also report the difference against E + err_sum
(err_sum 2.9e-21 at D 259.0, 6e-21 expected near D 253; I expect 3e-21 to 6e-21 here) and in units of E.
`grade_256.py RECORD.jsonl` computes it (exit 0 iff the bar, the D string, |F| <= 1e-48 and err_xcheck_M <= err_sum hold). Its planted selftest (`--selftest`: +-0.5 E pass; +-2 E, a wrong D, |F| 1e-40
and err_xcheck_M above err_sum fail) exits 0, and with the bar mutated to `True` it exits 1 (both run before this run). `--mutate=shiftC` moves C by +3 E: the real record must then fail.
**Expected size, from the seven earlier checks** (D 259.0, 259.903, 255.055, 258.068, 259.8994 and the three of #1087): |Delta_direct - C| <= 1e-21, 100 times inside E. A miss of that
expectation inside the bar is reported as a miss, not as a pass.

## The run (dh170, nothing to build)

| item | here | win2's rerun |
|---|---|---|
| tools | `I1177-mm5/tools` copied to `~/Source/i1177-run/tools`: ladder_new.sh 3039e5b9, ladder_point2.sh e0cf5880, kstar_stage.sh c524e441, kmax_rule.py ea7e4776 (blobs checked by the driver; no PYTHONPATH edit, Linux) | the same blobs, ladder_point2.sh and kstar_stage.sh with the Windows PYTHONPATH separator |
| HP | worktree `~/Source/choptuik-1177` at d40a9c62, `hp/ks_gate.py` of 3b3bfc60 (blob a91c7363) | the same |
| kernel | `~/Source/site_A170`, the build of worktree `i1098-hpA` (f91c9c1e, cmp-identical to its target/release .so, 29 Nov): hp/src and the Python driver are d40a9c62's; the only change is the multidouble patch 09f1118 -> 1613695a (the #1122 variant A) | `site_d100k` = #1122 build A, the same source; built on Windows |
| Python | `~/Source/choptuik-large-d-1058b/.venv` (numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, python-flint 0.9.0, python multidouble 8c4360ac = d40a9c62's pyproject pin) | venv-i1177 |
| env | HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 (set by ladder_point2.sh) | the same |
| call | `ladder_new.sh 256.5686101485725 146 6 OUT SEEDS 0.7 48 23`; KS 402, A 8.0, KS0 310 (the tool's own formulas), KSBAR 1e-64, INNER_CHORD 0 | threads 3 |
| threads | 6 (up to 6 allowed; 4 cores, 8 threads), `nice -n 10`, idle machine at start (load 0.1) | 3, BelowNormal, beside D 100000 |
| output | `~/Source/choptuik-large-d-raw/I1177-dh170/check256/D256.5686101485725` (a task folder of the raw clone; hp/raw_out.py refuses others) | `I1177-win2/rerun/D<D>` |

Disclosed differences: the kernel binary is a native Linux build (AVX2, no AVX-512 dispatch on this CPU), not win2's; I have not rerun the bit checks on this exact binary (the #1157 checks passed for main's
build here; the #1122 builds were bit-checked on other machines). The pinned form_s_lastnode.py of d40a9c62 has no M = 32 guard; `m32_guard.py` applies main's (8f52b7ec) rule to the seeds first.

Seeds (the three nearest stored M 32 states, 1.499, 1.514 and 2.431 away; D 259.8994 is 3.33 away): the guard `m32_guard.py` read all three as M 32 (577 unknowns) and refused the M 48 control (865 unknowns),
rc 0:

| state | blob |
|---|---|
| release_ls_h13_D258.0680.npz (I1177-mm5, pilot) | 2dd8ec5dcde46ec2702458ffffd7ba8cc881616d |
| release_ls_h13_D255.0550.npz (I1177-mm5, pilot) | 6a144742cd0df8ad792c1c4fcd3949f9911f65cb |
| release_ls_h13_D259.0000.npz (I1177-win2 rerun, rls13) | 9614a22e2456435b2c1d9973da928dca348b0cbe |

Predicted guess distance in Delta (degree 2 in 1/n through those three, less C; `band_plan.csv` row 33, the pool of seven stored direct solves, which picks the same three): **+6.794e-12**.

## Predicted times

win2's rerun actuals (3 threads, beside D 100000; 90 to 99 min for a whole job) times 1.7 for this machine at 6 threads: an i7-7700 has 4 cores, AVX2 only, and no measurement of this recipe exists here
(mm5 took 133 min at 3 threads). The log is read at twice the figure in brackets. The factor 1.7 is a guess with a range of 1.0 to 2.5, so the whole job is 1.6 to 4 h.

| step | win2 actual | predicted here (read at) |
|---|---|---|
| guess + jump | 15 s | 30 s (2 min) |
| M 32 release h5 to h11 | 8 to 11 min | 17 min (34) |
| h13 at M 32 | 9.6 to 13 min | 19 min (38) |
| M 48 tail h13 to h23 | 62 to 65 min | 108 min (216) |
| k* stage | 10 min | 17 min (34) |
| whole job | 90 to 99 min | 160 min = 2.7 h (320) |

**Cost gate (t5: nothing more is posted before the word if the cost exceeds 3 h):** the first four steps are 36 min of the 160. If the job's elapsed time at the end of h13 at M 32 exceeds 40 min
(projected 4.5 times that, over 3 h; win2's ratios were 5.0 and 4.1), I stop the job, report the measured times, and wait for t5's word before the M 48 tail.

## Stop rules (step3_plan.md section 4), fixed before the run

1. Every Newton stage stops at its floor (a step that cuts max|F| by less than 10x); no stage is restarted with other settings.
2. The guess's Delta off the converged jump's Delta (at once) or the final Delta (at the end) by more than 6.8e-11 (ten times the prediction), or the jump not converging from the guess, ends the run and the plan:
   the predictor is wrong; reported with the numbers.
3. B1: |Delta_direct - C| <= E + err_sum; B2: final octo-double |F| <= 1e-48, k* rc 0, ks gate change <= 1e-64, err_xcheck_M <= err_sum.
4. The log is read at twice the predicted time of each step. Linux has no commit limit that binds here (overcommit heuristic; CommitLimit 24.8 GB, Committed_AS 17.6 GB at the start), so the plan's
   "commit headroom 12 GB" is read as MemAvailable >= 12 GB (24.0 GB at the start), checked at the start and at every read; the unit runs under MemoryMax=20G.
5. A failed 1 to 3 is reported as it is; the band's rows at D 255 to 258 are then not proposed for option C until t5 decides.

## What the run files are

`D256.5686101485725/` has the layout of `I1177-win2/rerun/D<D>/` (guess, jump, rls, rls13, tail, kstar, run.log, job.log), `record.jsonl` (make_record_dh170.sh, ladder_record.py of d40a9c62) and `grade.txt`.
The sv.py kfreeze 3 row is not part of this check and is not run.
