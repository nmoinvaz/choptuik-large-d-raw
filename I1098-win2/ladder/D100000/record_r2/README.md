# I1098-win2/ladder/D100000/record_r2: D 100000's ladder record with h15's change taken to its re-converged Delta

Made on the coordinator's Mac (single process, nice 10) from the raw files of win2's D 100000 run, with no new solve.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098. Code: choptuik-large-d main a541c3ab
(`hp/ladder_record.py`, `hp/ladder_record_check.py`, unchanged). Written before the record was made.

## Why

`../record_r/` takes err_tail's geometric remainder from h15's change, -2.19e-24 (the tail's first h15 step, which
ended at a Delta floor), and h17's, +1.136e-24. h17's step started from that floor state, so it also made h15's pending
move: the k* re-converge (`../kstar_r/`, same commit 16166226, od residual, kmax 23 and environment as the tail) moved
h15's Delta by +1.185e-24 from the same state. Both final systems are converged: their last Newton steps move Delta by
2.4e-45 (h15, `kstar_r/release_ls.jsonl`) and 1.6e-45 (h17, `tail_r2/release_ls.jsonl`). So the difference of their
Delta values is h17's own change, and this is the "h17 re-measure" asked for on #1098, without a run.

## The record

`make_record.sh` is `../record_r/make_record.sh` with one change: the logs are read as tail/, tail_r2/ lines 1-4
(h13, and h15 to its floor record), kstar_r/ (h15 from that floor state to its release), tail_r2/ lines 5-9 (h17-h23).
It checks that the two parts rejoin to tail_r2's log blob. The final state, start, gain and kstar.json are
`../record_r/`'s.

## Forecasts and bars (from the stored Delta strings, mpmath at 50 digits)

| quantity | `../record_r/` | forecast here | stop if |
|---|---|---|---|
| Delta | 1.643997495140069416806709667938901419842 | the same | it differs |
| h15's change | -2.186e-24 + (h17's step) | -1.0014e-24 | other than this |
| h17's change | +1.136e-24 | -4.926e-26 | other than this |
| geometric remainder | 1.2286e-24 | 2.548e-27 (r 0.0492) | other than this |
| steps not taken | 5.4381e-26 | the same (h19-h23, one group) | other than this |
| err_tail | 1.2830e-24 | 5.693e-26 | other than this |
| err_resid | 1.1854e-24 | the same | it differs |
| err_sum | 2.4684e-24 | 1.2423e-24 | other than this |
| checker | 5 of 6 pass | 5 of 6 pass: err_tail still fails its 2e-26 bar, now by the steps not taken alone | any other check fails |

Error-bar kinds: err_resid is a bound times a measured shift (kstar.json), err_tail an estimator (the pending
first-order dDelta and a geometric remainder), as in `../record_r/`.

## Result (2026-12-21, read by the coordinator)

Every forecast holds (`record.log`, `check.log`): Delta unchanged, h15's change -1.001e-24, h17's -4.926e-26, r 0.0492,
remainder 2.5483e-27, steps not taken 5.4381e-26, err_tail 5.692973e-26, err_resid 1.185415e-24, err_sum 1.242346e-24.
The checker passes 5 of 6; the err_tail bar fails at 5.6930e-26 against 2e-26. `../record_r/make_record.sh`, run with the
same checkout and Python (`/Users/nathan/Source/venv-i1239o`), remakes `../record_r/direct_s.jsonl` ("same"), so the
tools reproduce the stored record. `direct_s.jsonl` is copied to `../record/direct_s.jsonl`.

What is left for the 2e-26 bar: h19's step, not taken at release (its pending dDelta -5.41e-26 is under --ddelta
1e-25). h17's change (-4.93e-26) and h19's pending one (-5.41e-26) are about the same size, so the tail does not decay
geometrically past h15. Taking h19's step from the tail's h17 state would measure it.
