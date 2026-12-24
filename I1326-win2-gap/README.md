# I1326-win2-gap: the D = infinity zero counts for solutions off the ladder (points, records, logs)

Machine: win2 (desktop-pc, hostname NATHAN-PC, Windows 11).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: `solver/inner_stokes/gap_count.py` and `gap_count_m5.py` (docstrings first) with `third_zero.py`, branch
`wip/i1326-gapcount` at 7fb88a4be. Each grid is a `g_grid.jsonl` with its point records in `pts/`.

| folder | what it holds |
|---|---|
| `gap1/` | M = 3, A 1.65-3.95 x w/w_inf 1.05-1.80, xi1 0.12: grid, records, the located zero, re-tunes at 192 bits |
| `gap2/` | M = 3, A 5.45-7.05 x w/w_inf 1.00-2.20, xi1 0.15: the same; `follow/` is an unfinished M = 5 start |
| `gap2_r012/` | gap 2's base grid at xi1 0.12, for the two-radius comparison (`gap_count.py radii`) |
| `known/`, `known015/` | M = 3, the box around the second zero at xi1 0.12 and 0.15 (`gap_count.py known`) |
| `anchor/` | the known zero of M = 3, located from a gap record (`gap_count.py join`) |
| `m5box1/` | M = 5, the box around the fifth zero, xi1 0.12 |
| `m5box2/` | M = 5, the box around the M = 3 zero of gap 2, xi1 0.10 |
| `m5box2_r012/` | the same box up to w/w_inf 1.68 at xi1 0.12 |
| `m5pilot/` | the stuck M = 5 point (5.63, 1.71) at xi1 0.10 and 0.15 |
| `pilot/` | 30 points of gap 1 with `third_zero.py` at two radii and `argcount.py` at two |
| `diag/` | the radius probes at gap 2's large A |
| `check/` | the outputs of the checks (`checks.sh`) |

`forecast.md` has each forecast, written before its run, and its score. The `*.sh`, `*.py` and `limit.ps1` files are the
commands as run; `env.sh` holds the machine's paths and the tune options. Paths in them are this machine's. The record
paths in the `jsonl` files use forward slashes, and the commands find a record beside its grid after a move.

Two inputs are copies of other folders of this repository and are not here: `I1326-mm5/zeros7/final/full` (the stored
M = 3 count, `join --stored`) and `I1326-dh370/ladder/grid2` (seeds of the M = 5 boxes).
