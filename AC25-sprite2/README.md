# AC25-sprite2: wave-map lambda_1(d) for 3 <= d < 7, raw output of the 2026-12-11 sprite run (choptuik-sprite2)

Machine: Fly sprite (8 cores, at most 4 processes, each under `nice -n 10`), t5's coordinator session. Code: the
uncommitted worktree ~/wac25 at main 20152ec2 (`solver/harmony/magnetism/wavemap_ss.py`, `wavemap_scan.py`,
`wavemap_ode_check.py`). Issue https://github.com/nmoinvaz/agent-comms/issues/25 (private tracker).

- `acc/`       d = 3 at the pilot's settings (60 digits N 170, 80 digits N 240), the acceptance runs
- `orig/`      the unmodified script (git show of 20152ec2) at the same settings: its output is the regression reference
- `scan30/`    30-digit continuation scans (seeds for the long runs; not results)
- `pilot/`     the hardest case (d = 6.984375) at 60/210 and 80/280, run before the sweeps
- `run80/`, `run60/`   the sweeps: 80 digits N 280 and 60 digits N 210, four and two chunks of d
- `controls/`  mutation controls, winding counts, the scipy shooting check; logs with exit codes
- `CRITERIA.md`  the pass criteria; `make_tables.py` prints the lambda_1 table from a sweep; `REPORT.md` the report
