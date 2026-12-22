# I1128-sprite2: a D-uniform bound for form S's slaving solve, checked on nine states (#1128, question 1)

Machine: a Fly sprite (x86-64 Linux, 8 cores), 2026-12-22 02:16-03:17 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1128
Code: solver/lit_gaps_dss/slaving_bound.py; the note is notes/SLAVING_BOUND.md.
States: I1098-mac-a/ladder_records/D<D>/release_ls_h<h>_D<D>.0000.npz of this repository.

- `REPORT.md`: every command with its exit code and decisive line. `forecast.md`: the forecast and its score.
- `final_run.log`: the run the note quotes. `run1.log` to `run3.log`: earlier runs, whose failures REPORT.md explains.
- `mut_*.log`, `mut_exit.txt`: the four controls, all exit 1. `einstein.log`: the check against the Einstein tensor.
- `mac/`: the same check on the nine states and its controls on an arm64 Mac (`--fast=1`).
