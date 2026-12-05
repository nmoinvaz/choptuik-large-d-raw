# I1177-dh170: a second held-out check of option C at D 256.5686101485725 (#1177)

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1177

- `check256/criteria.md`: written before the run. C and E at this D, the pass bar, the guess distance, the stop rules.
- `check256/m32_guard.py`: the M = 32 guard on the three seed states, with its control (an M 48 state must be refused).
- `check256/`: the run's files (D<D>/ as the layout of `I1177-win2/rerun/D<D>/`), logs and the result.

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
