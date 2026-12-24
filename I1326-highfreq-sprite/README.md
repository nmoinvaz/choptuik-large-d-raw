# I1326-highfreq-sprite: tuned points, records and logs of the high-frequency count (areas 7, 8, 9), the small-A series rows, the large-w chains and the path and singularity runs

Machine: a Fly sprite (x86-64 Linux, 8 cores), `~/venv/bin/python` with python-flint 0.9.0 (FLINT 3.6.0), mpmath 1.3.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch `wip/i1326-highfreq` of choptuik-large-d (`solver/inner_stokes/`: `gap_count.py`, `hf_points.py`, `gap_loop.sh`,
`hf_series.py`, `hf_arc_sing.py`, `path_check.py`; note `notes/HIGH_FREQUENCY.md`).

Each point folder holds `g_grid.jsonl` (one line per point, the last line of a point counts), `pts/` (one `.json` record, `.log`
and `.stdout` per point), `list.txt` (the points asked for) and `no_value_*.jsonl`: records of points that ended at the CPU limit,
taken out of `g_grid.jsonl` and recomputed from a better start (the name says the setting they ran at).

| folder | what |
|---|---|
| `gap7/` `gap8/` `gap9/` | areas 7 (A 0.25-1.65), 8 (1.65-3.95), 9 (3.95-7.05) x w/w_inf 2.55-3.55; the base grid and the plant check's midpoints; `noise/` the 192-bit re-tunes |
| `series/` | r1 at the exact w/w_inf 0.5, 1, 2, 2.5, 3, 3.5, 4 and A 0.05-1.6 (`hf_series.py series`) |
| `chainA/` `chainU/` `chainB/` | A = 0.25 along w/w_inf (0.5-1.0 and 2.0; 3.0 to 4.4) and the A = 1.0 / 1.05 column (to 3.95; 4.05 did not converge) |
| `seed3/` | the earlier tuned rows (A 0.25-1.65, w/w_inf 1.05-2.85, by third_zero.py points): start values only |
| `pc/` | `path_check.py` runs: r1 at the stored tuned point on other paths (start radius, angle, arc radius, precision) |
| `diag/` | `hf_arc_sing.py trace` runs: the first-evaluation traces (`trc_*`, `tr_*`) and the tuned solutions' singularity estimates (`tuned_*`) |
| `e/` | the single tunes of notes section 1: rate rules (`e1`-`e4`), 256 bits at (0.25, 4.5) (`e5`), linear start with the rule off (`e6`) |
| `ctl/`, `final_controls.txt` | the controls: each run once, with its exit code (`run/final_controls.sh` writes the file) |
| `run/` | the launch scripts and the runner logs, `forecast.md` with the scores |

Settings of every point: M = 3, xi1 = 0.12, 128 bits, Taylor order 20, local tolerance 1e-22 (`third_zero.py tune`), started from
`hf_points.py`'s Hermite prediction of B3, C3 (`--p`), `--num_rate` 200 to 1e12 as in each record's `command`. The scripts of
`run/` use paths of this machine and are the record of the commands, not part of the repository.
