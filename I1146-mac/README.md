# I1146-mac: per-harmonic Delta shifts of the far points' releases, a stop rule for the M 48 tail, and its controls

Machine: Mac (t5d). Desk work on stored logs: no solver run.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1146

## Input

The release logs (`release_ls.jsonl`, `rls.log`) of the folders named in `make_tables.sh` and `run_stop_rule.sh`, at
this repository's commit `34731316f`. The far points' logs grow, so a later commit gives later stages.

## Reproduce

Python 3, standard library only. Python 3.13.15 and 3.14.5 give identical files.

```
git -C <raw clone> worktree add --detach <dir> 34731316f
bash make_tables.sh <dir>          # far_shifts.csv, ladder_shifts.csv, node_model.out, table_md.out
bash run_stop_rule.sh <dir>        # stop_rule_D*.log, control_*_D*.log, stop_rule_exits.txt
python3 forecast.py <dir> far_shifts.csv > forecast.out
```

## Files

| file | what it holds |
|---|---|
| `release_shifts.py` | per-stage rows from a chain of release folders: steps, outcome, taken, pending, carried, own shift |
| `far_shifts.csv` | the far points D 10000-100000, M 32 and M 48 kept apart |
| `ladder_shifts.csv` | the ladder points D 622-8000, M 48 tail |
| `node_model.py`, `.out` | the patch-error model s_n(D) = A_n w(D) and the pre-registered D 50000 h17 prediction |
| `table_md.py`, `.out` | the Markdown tables posted on the issue |
| `stop_rule.py` | the stop rule and its three controls (`--mutate=slow`, `planted`, `drop_last`); its docstring states the rule |
| `run_stop_rule.sh` | the rule and the controls on each far point with an M 48 tail past h13 |
| `stop_rule_D*.log`, `control_*_D*.log`, `stop_rule_exits.txt` | their output and exit codes |
| `forecast.py`, `.out` | rule (b) at h17 and the cost of dropped stages, for the far points without a completed h17 |

## Results at 34731316f

The bar is 2.1e-25, the lowest planted bar in `I1098-mac-a/far_calib`, so bar/10 is 2.1e-26. The `ddelta` is 1e-25, the
far points' release setting.

| far point | verdict | stages droppable | time saved |
|---|---|---|---|
| D 10000 | stop after h17 | h19-h23 | 4.2 h measured |
| D 20000 | stop after h19 ((b) fails at h17) | h21-h23 | 0.9 h measured |
| D 50000 | continue (h17 running) | | |

Every control fired:

| control | D 10000 | D 20000 | D 50000 |
|---|---|---|---|
| slow (one decade per two harmonics from h13): continue through h23 | fired | fired | fired |
| planted (measured ratio): stop after h21 in closed form | fired | fired | fired |
| drop_last: the verdict changes or the spread widens | fired (stop after h17 to continue) | fired (stop after h19 to continue) | not applicable: no completed h17 |
