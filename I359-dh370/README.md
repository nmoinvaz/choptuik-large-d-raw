# I359-dh370: #359 run A, expand.py's general-beta NNLO (gauge f = const) as the cross-check of expand_fast.py; timed out at 8 h

Machine: dh370-fedora (i7-8700), one process, `timeout 8h`, as the systemd user unit `i359-nnlo-sympy`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/359 (item 1).

The run is `solver/supercrit/expand.py 2 --norm=zero --fconst` at code commit 79ced89b (`nnlo_sympy/job.sh`). It is the
independent check of `expand_fast.py`'s general-beta NNLO (`solver/supercrit/logs/expand_K2_zero_fconst.pkl`), which the
cloud run of the same command did not reach within 90 min.

| path | what |
|---|---|
| `nnlo_sympy/job.sh` | the job |
| `nnlo_sympy/run_times.txt` | start 2026-12-02 15:47:54 UTC, end 23:47:54 UTC |
| `nnlo_sympy/logs/expand_K2_zero_fconst.log` | expand.py's output: the four order-1 lines, then `exit 124` (the 8 h timeout) |
| `nnlo_sympy/logs/expand_K2_zero_fconst.time` | `/usr/bin/time -v`: 28634 s user, 8:00:00 wall, 570316 kB peak resident, exit status 124 |
| `nnlo_sympy/compare_order1.sh`, `compare_order1.log` | its order-1 lines against `expand_fast.py`'s (identical) and, as the control, against the free-f run's (differ); PASS, exit 0 |

Result: the run did not finish order 2, so it wrote no pickle and the NNLO series could not be compared. Its order-1
lines equal `expand_fast.py`'s f = const log and the cloud run's line for line.
