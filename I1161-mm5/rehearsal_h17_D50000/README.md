# I1161-mm5/rehearsal_h17_D50000: the two-hat chain (HATS_K=15,17) rehearsed at D 50000

Machine: mm5 (Mac mini M5 Pro, 10 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1161 (order 4, D 100000 hats).
Written 2026-12-05 11:52 UTC, before any step below ran. Code: `wip/i1161-hats` (hp/patch_hats.py, hats_resid.py, hats_reconverge.py), hp 16166226,
site_A_d50k. Order (t5): "option 3, the h17 rehearsal at D 50000, go", with the bars, the stop rule and the decision rule below.
Rehearsal 1 (h15 alone) is `../rehearsal_D50000/`; its 5c stays recorded as a miss (pending 2.5342e-26 against 6.81e-27 predicted),
and gate 1 is not re-fit.

## What is rehearsed

D 50000's h13 end state (`I1098-mm5/ladder/D50000/tail/release_ls_h13_D50000.0000.npz`) gets the held-out hats of h15 and h17
(`refit_h17_D50000.csv`, kind heldout, target_D 50000; made by `refit_h17_D50000.py`, its k 15 row equal to refit_d100000.csv's).
Then `run_h17.sh` does the real plan's chain: `patch_hats.py --k=15,17 --kind=heldout`, `hats_resid.py`, `hats_reconverge.py` K=15
(holds h15..h23), the gate (|F| <= 1e-48), `release_ls --harm 15,17` (same options as rehearsal 1). `stop_rule.py` runs beside it.

The h17 row is the refit's held-out figure for D 50000 from a pool of D <= 8000 only (the ladder; D 50000 itself is the truth, and
no h17 row exists between 8000 and 50000): the hat extrapolates 6.25x in D. The D 100000 hat extrapolates 2x (pool top 50000).

## Predictions and bars (fixed now; a number outside its bar is reported as a miss, not re-fit)

`predict_h17.py` computes 6a to 6c from stored files (output `predict_h17.out`; its two planted faults fail: `predict_h17_truth17.out`,
`predict_h17_scale.out`). `dh` is |held - target| in the logs' unscaled units (truth_err x |c|, checked against rehearsal 1's posted 4.81389e-20).

| id | quantity | prediction | bar |
|---|---|---|---|
| 6a | the h17 hat against k* h17 (the hat is what stage 17 starts from; scored on the re-converged state) | 2.99214e-6 = 1.256 eps (CSV truth_err; eps 2.38147e-6). The plain patch is 8.17969e-7 = 0.343 eps: the hat is 3.66 times worse | HIT within eps; WATCH within 3 eps; else MISS. **Predicted WATCH, before the run** |
| 6b | dh of stage 17 outer 0 ("harmonic-17 step") | 3.672e-18 (hat distance x \|c17\| = 4.1845e-18, times the median 0.8775 of the three measured ratios dh / distance: old h15 1.019, old h17 0.686, rehearsal 1 h15 0.8775) | 2.871e-18 to 4.263e-18 (the range of those three ratios) |
| 6c | own pending of stage 17 outer 0: abs(dDelta_full(17, 0)) - abs(dDelta_full(15, final)), both negative | 9.17e-26 (the old tail's own 4.971e-26 at dh 7.849e-19, scaled by (dh ratio)^(1-p), p = 0.603 from h15's two secants 1.41e-7 and 6.64e-7) | 4.59e-26 to 1.14e-24 (half the central, up to G17 x 4.241 x the high dh, where 4.241 = rehearsal 1's small-dh secant 6.00e-7 over the old outer 0's 1.41e-7). The band straddles the 1e-25 cap: stage 17 releases at outer 0 if the whole dDelta_full is under it, else it takes a step; no call on which |
| 15 | dh of stage 15 outer 0 | 4.22427e-20 (rehearsal 1's, the same hat) | within 15% |
| 15 | target \|F\| at stage 15 outer 0 | 6.13e-59 (rehearsal 1's) | within a factor 10 |
| 15 | pending of stage 15 outer 0 | none: h17's hat error (4.18e-18, 3.7 times the plain patch's 1.14e-18) enters it with an unknown sign | recorded, no bar |
| 3 | re-converge | 2 NK steps, each cutting |F| by far more than 10x, held harmonics moved <= 1e-40 | the stop rule; <= 1e-40 |
| 4 | |F| after the re-converge | <= 1e-48 | the gate |

The G secants attribute the whole pending to one harmonic; the pending also carries the other held harmonics' errors (the old tail's
stage 17 own 4.97e-26 and stage 19 own 4.11e-26 are of the size of rehearsal 1's whole 2.53e-26). They are secants, not derivatives, and the
5c miss (3.72 times) is of the size of their spread. 6c's band is that spread.

## Predicted times (rehearsal 1's seconds at 10 threads; stage 17's are the old tail's over f = 1.874) and the stop rule

| step | predicted | stop at (twice) |
|---|---|---|
| re-converge, NK step 0 and 1 | 3530.5 s, 3846.1 s | 7700 s a step |
| gate (resid + start of the stage) | 263 s | 600 s |
| stage 15 outer 0, target solve | 5261.4 s (20 products) | 10523 s |
| stage 17 outer 0, Jacobian + target solve | 13220 s | 26440 s |
| stage 17 outer 0, the step if it is taken | 17327 s | 34700 s |

Stop rule (t5): a step at twice its predicted time, or a re-converge that cuts |F| < 10x per NK step. `stop_rule.py JOBDIR PID` reads
the jsonl logs each minute, writes `STOPPED` and kills the job's tree on a violation. `stop_rule_selftest.out`: 12 of 12 (each rule fires on
its planted fault and not on a healthy log; the kill ends a process). The result is read from the logs at 6b and 6c's predicted time:
start + 0.1 h + 7644 s + 263 s + 5525 s + 13220 s, about 7.4 h, so about 19:30 UTC.

## Decision rule (t5, fixed before the run)

If the h17 hat passes its bars, arm both hats (recompute gate 4's table with the measured h17 numbers first; arm only if the worst case
stays positive). If it misses, plain tail; nothing armed, and win2 does not run `test_kill_win2.sh`. The merge of `wip/i1161-hats` and
win2's dry run wait for that result. One message with the result.

## What the bars can and cannot show (written before the run)

6a is predicted WATCH from the refit alone: the run cannot change the hat's value, and a stage that starts from it carries that error
exactly. The reason is the distance, 6.25x here against 2x at D 100000, so a WATCH or MISS in 6a is not evidence about the D 100000 hat.
If the D 100000 hat's error is 1.26 eps of its own eps (8.18e-7), it is 1.03e-6, between the two break-even start errors of gate 4 (1.05e-6
with the 0.253 B carry, 1.40e-6 on the posted model). Read literally, the decision rule is therefore decided now (plain tail). What the
run adds: 6b and 6c (G17 at a large dh, the carry from stage 15), the two-harmonic patch and re-converge, and the stage 15 outcome with
h17 held at the hat. The run is free: win2's boundary (h13, 2026-12-06 22:09 UTC) is not on mm5's path.

## Files

`run_h17.sh`, `stop_rule.py`, `stop_rule_selftest.out`, `predict_h17.py` and its three outputs, `refit_h17_D50000.py`, `.csv`, `.log`,
`_mutate.log` (the planted fault flips b of the h17 truth; it reads MISS at 4.85e5 eps). `refit_h17_D50000.csv` blob d582a69c4377b0077e8dd4ba5cafcae01b60bc55.

## Result: stopped on t5's order (2026-12-05 11:55 UTC); no bar 6b or 6c was measured

t5 (hc, after the pre-run post): the decision rule stands as written, so plain tail at D 100000, nothing armed, and the rehearsal is to
stop. The job (`run_h17.sh`, started 11:52:34 UTC) and its watcher were killed at 11:55 UTC, 2 min in, during step 2 (`hats_resid` of the
patched state). `STOPPED` and `run.log` say so. Done: step 1 (`patch_hats --k=15,17`: both hats written, written hats vs the CSV
1.37e-134, other harmonics moved 3.41e-134, old-value check ok for both: rel(state, hat) 1.58964e-7 and 2.38147e-6). Not done: the
re-converge, the gate and both stages, so 6b, 6c and the stage 15 rows are unscored.

6a is scored from the patched state, which holds the hats to 1e-134 (`score_hats.py`, planted fault `--mutate=state` reads MISS; outputs
`score_hats_h15.patched.out`, `score_hats_h17.patched.out` and the `_mutate` pair): h15 state vs k* 1.98563e-9 = 0.152 eps (HIT); h17 state vs
k* 2.99214e-6 = 1.256 eps (WATCH), as predicted. A stage starting from that state carries this error exactly.
