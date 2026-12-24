# I361-sprite-cs: raw output of the second program for the convergent series (series_second.py)

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB), 2026-12-24, 05:19 to 10:00 UTC, branch `wip/i361-series-second`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

The result is `proof/series_second.md` in the main repository; its programs are `solver/inner_conv/series_second*.py`.

- `states/`, `states_exc2/`, `states_exc3/`: converged coefficients (npy) at D = infinity for the first, second and third solution.
- `chain*`, `build46.csv`, `jtable.csv`, `exc*`: the chains in M and J. `finite_*.csv`: Delta at finite D. `basin_*`: the starts near a zero.
- `mut*.log`, `controls.log`, `mut_summary.log`: the checks and their controls. `jobs*.sh`, `jobs*.log`: how each run was started.
- `cmp_*`: the comparison with `conv.py`. `backward_*`, `pair_tail*`, `tail_long*`, `tails_d_*`: the tails of the maps of section 6.
