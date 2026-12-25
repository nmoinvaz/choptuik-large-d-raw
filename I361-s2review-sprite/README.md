# I361-s2review-sprite: logs and results of the review of the second solution's modes (mode_s2_check.py)

Machine: Fly sprite (x86-64 Linux, 8 cores, at most 4 processes), 2026-12-24 22:12 to 2026-12-25 02:30 UTC.
https://github.com/nmoinvaz/choptuik-large-d/issues/361 (also #1326). Branch `wip/i361-modes-s2-review` from 70b6a49bd.

Program: `solver/inner_conv/mode_s2_check.py`, note `proof/A_all_modes_s2_review.md`. Centres: `I361-second-dh370/s2/centre_36_big.json`
(sha256 2ca8109c...) and `I361-modes/center/inf130.json` (b8c874d4...) of the raw-data repository, read as they are.

- `logs/NAME.log`: each run's output. `s2_J_M_*` are zeros of the second solution, `f1_*` of the first, `count_*` winding counts,
  `check_mut_*`, `zeros_mut_*`, `count_mut_*` the planted faults (`*_exits.txt` hold the exit codes), `vector_*`, `limit.log`,
  `float64_*.log`, `moments_*.log`, `author_tail_second.log` (the note's `tail` rerun).
- `res/count_*.json`: the counts' moments and zeros from the moments.
- `forecast.md`, `runmut.sh`, `runzm.sh`: forecasts and the two loops of the mutation runs.
