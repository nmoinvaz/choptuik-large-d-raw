# I1153-mm5 h22/planchk: the walk states' max|F| on their stored plan and on a fresh plan

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 18 cores, 48 GB, macOS). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 m393, 2026-12-16 03:2x UTC).

What: for the converged M 320 states of W40, W41 and W42 (walk points n41, n42, n43), the state's max|F| from `hp/i1274/rii.py --check_only` on the plan the walk solved on (`--plan stored`, 2431 tilted steps) and on a fresh plan (`--plan own`). The walk records give own_plan_steps 2382, 2385 and 2473 against 2431 stored.

Code: worktree ~/Source/choptuik-i1294 at 55e8acb2e8506dc50fb3cba836d447a431c90599, interpreter ~/Source/venv-1294, commands as in t5's m393 item 2 (`--sigma 7 --tilt --match valley --check_only --threads 6`). `run_planchk.sh` runs them: the three stored runs first, then `check_stored.py` (each |F| within a factor of 2 of the walk record's final |F|, else the chart is wrong and the script stops), then the three own runs.

Files: `forecast.md` (written before the runs), `<Wn>_<plan>.log` (stdout, with the |F| line), `<Wn>_<plan>.time` (/usr/bin/time -l), `commands.txt`, `results.md`. rii.py with --check_only returns before it writes any row, so the `<Wn>_<plan>.jsonl` paths named in the command are never created; the .log files hold the numbers. rii.py prints no step count either: the own-plan step counts are the walk records' `own_plan_steps`.

The first run, `run_planchk.sh` (`--match valley`), stopped at its stored-plan check (ratios 75, 179, 413 against the walk records; `results.md`). `run_planchk2.sh` is t5's m397 follow-up: W40-W42 with `--match out` on the stored plan (factor 10 against the records), then on a fresh plan (`own_gate.py` checks every |F| at most 1e-20), then W38 and W39 on the valley and outward layouts, stored plan. Its files are `<Wn>_<match>_<plan>.log/.time` and `commands2.txt`, `P2.txt`, `run_planchk2.out`.
