# I89-macm3: certificates of the echoing solution at D = 300, 1000, 10000 and 100000

Machine macm3 (Apple M3), 2026-12-24. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Note and code: branch wip/i89-finite-d of choptuik-large-d (proof/A_finite_D.md,
solver/inner_conv/nk_box_second.py and nk_box_second_point.py).

| folder or file | holds |
|---|---|
| `centre/` | the second program's centers, `e_D` at e = 1/(D - 2) and `off_D` at e (1 + 1e-6) for the control |
| `box/D/` | the second program's certificate record at one D |
| `in/` | the first program's starting centers, copied from `I361-modes/single_D/in` |
| `nkp/` | the first program's centers as saved by `--save` |
| `logs/` | every run, with `time -l` and the exit code; `point_*.log` is the comparison and its controls, `rc_*.log` the repository checks |
| `*.sh`, `box_parts.txt` | the drivers, with the paths they had on the machine |
| `forecast.md` | written before the runs, then scored |

To check the table from these folders, see section 4 of proof/A_finite_D.md.
