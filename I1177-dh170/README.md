# I1177-dh170: held-out checks of option C at D 256.5686101485725 and D 330.0 (#1177)

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1177

- `check256/criteria.md`: written before the run. C and E at this D, the pass bar, the guess distance, the stop rules.
- `check256/m32_guard.py`: the M = 32 guard on the three seed states, with its control (an M 48 state must be refused).
- `check256/`: the run's files (D<D>/ as the layout of `I1177-win2/rerun/D<D>/`), logs and the result.
- `check330/criteria.md`: the third check (D 330.0, a series row's D), written before the run, with t5's change of the verdict appended before the solve ended.
- `check330/`: `predict/` (predict.py runs, one target each; `pred_2targets.*` is the run that exited 1), `grade_330.py`, `guess_dist.py`, `m32_guard.py`,
  `run_check330.sh`, `make_record_dh170.sh`, `D330.0/` (the run), `record.jsonl`, `grade.txt`, `guess_dist.log` and `guess_dist_final.log`.

## Result (12:37 UTC 5 Dec)

check256 PASSES the bar written in `check256/criteria.md` before the run.

| | |
|---|---|
| Delta_direct (D 256.5686101485725) | 1.683914577329118418177341172910066547051 |
| C (ladder fit) | 1.683914577329118418177525857633199519693 |
| Delta_direct - C | -1.847e-22 = -0.0019 E (E 9.8379e-20); bar \|diff\| <= E: PASS |
| against E + err_sum (9.874e-20; err_sum 3.642e-22) | inside, 0.0019 of it; \|diff\| = 0.51 err_sum |
| final octo-double \|F\| | 1.73e-58 (bar 1e-48) |
| k* | rc 0, re-converged, shift 9.1e-32 |
| ks gate change | 6.67e-71 (bar 1e-64) |
| err_xcheck_M | 2.73e-22 <= err_sum |
| guess - C | +6.7943e-12 (predicted +6.794e-12; stop at 6.8e-11) |
| control | `grade_256.py --mutate=shiftC` (C + 3E) fails this record: -3.00 E, exit 1 |

`check256/D256.5686101485725/grade.txt` is the grader's output, `record.jsonl` the `ladder_record.py` record. The run took 105.8 min
(10:51:02 to 12:36:52 UTC, 6 threads, nice 10) against 160 predicted.

## check330 result (14:46 UTC 5 Dec)

check330 PASSES the verdict of `check330/criteria.md` (|diff| <= E + err_sum, t5's change of 12:49 UTC) and the bar as first written (|diff| <= E), which is printed as the second line.

| | |
|---|---|
| Delta_direct (D 330.0) | 1.675079635756543475633478912683135235370 |
| C (ladder fit) | 1.675079635756543475633497355074948683781 |
| Delta_direct - C | -1.844e-23 = -0.0846 E (E 2.1808e-22) |
| bar as first written, \|diff\| <= E | PASS; the prediction \|diff\| <= 1e-22 held |
| verdict, \|diff\| <= E + err_sum = 1.8995e-20 (87.1 E) | PASS, 0.00097 of it |
| err_sum | 1.8777e-20 = 86.1 E |
| Delta_direct - series row (1.67507963577397, err 1.69e-10) | -1.743e-11 = -0.103 of its err: inside |
| final octo-double \|F\| | 9.61e-57 (bar 1e-48) |
| k* | 15, rc 0 |
| ks gate | 790; 790 -> 890 changes the octo-double residual by 3.15e-69 (bar 1e-64) |
| guess - Delta (jump, then final) | -1.9769e-8, -1.9768e-8 (predicted -1.9768e-8; stop 1.98e-7) |
| controls | `grade_330.py --selftest` exit 0 (11 cases); `--mutate=shiftC` (C + 3 (E + err_sum)) fails this record, exit 1 |

`check330/grade.txt` is the grader's output, `check330/record.jsonl` the `ladder_record.py` record.

The solve's own error is larger than E here, which the verdict line cannot show:

| part of err_sum | value | in E |
|---|---|---|
| err_xcheck_M (the h13 re-converge at M 48 moved Delta by this; at D 256.57 it was 2.73e-22, 67 times less) | 1.8393e-20 | 84.3 |
| err_resid (first-order bound at kfree 15, gain 1.2255e28) | 3.839e-22 | 1.76 |
| err_tail (estimator) | 1.39e-25 | 0.0006 |

- The verdict line cannot fail below 87 E, and the solve's bound err_resid alone exceeds E, so this solve cannot certify E by its own bounds. The E-only line carries the test: the M 32 ladder fit and
  the M 48 solve agree to 0.085 E. That is an agreement of two computations, not a bound.
- The M 32 and M 48 states at kfree 13 differ by 1.84e-20 (err_xcheck_M), and the M 32 ladder fit and the M 48 final agree to 1.8e-23: Delta_direct - C is 1.0e-3 of err_xcheck_M (ratio -1.0027e-3).
  I have no mechanism for that and make no claim from the ratio; err_xcheck_M measures the kfree 13 shift only.

Misses of what `criteria.md` wrote before the run:
- err_sum between 1e-22 and 1.5e-21 (so E + err_sum between 3.2e-22 and 1.7e-21): missed, 1.88e-20, from err_xcheck_M.
- The ks gate was written as 990 or 1090: it chose 790 (check256: 810).
- Times (below): guess + jump took 0.9 min against 0.5 predicted (inside the 1 min read point); every later step was under its figure, whole job 118.8 min against 137 (range 106 to 180 written; hc 3205 said 106 to 230, a typo of mine).

| step | check256 (min) | predicted (min) | measured (min) |
|---|---|---|---|
| guess + jump (12:47:27 to 12:48:23) | 0.3 | 0.5 | 0.9 (pre.log, guard, ks gate) |
| M 32 release h5 to h11 (to 13:03:10) | 11.4 | 15 | 14.8 |
| h13 at M 32 (to 13:15:36) | 14.4 | 19 | 12.4 |
| M 48 tail h13 to h23 (to 14:33:47) | 68.7 | 89 | 78.2 |
| k* stage (to 14:46:14) | 10.7 | 14 | 12.4 |
| whole job | 105.8 | 137 | 118.8 |

Disclosures, as in `criteria.md`: the kernel binary (`site_A170`) has had no bit check on this recipe; the pinned `form_s_lastnode.py` has no M 32 guard (`guard.log`: the three seeds M 32, the M 48 control refused);
D 300 and D 360 are two of the 22 records the fit uses (the final Delta does not depend on the guess); D 330 is an interpolation between them. predict.py with two targets exits 1 (`predict/pred_2targets.log`);
run singly both exit 0, and the shift control fires thinly at D 330 (1.15 E).
