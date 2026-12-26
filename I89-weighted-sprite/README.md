# I89-weighted-sprite: far-operator matrices and logs of the weighted mean-square norm study (#89)

Machine: Fly sprite (x86-64 Linux, 8 cores, shared). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Written by solver/inner_conv/far_weighted.py (proof/A_far_weighted.md), from the states of I89-low-dh370/states.

- `K_D<D>_r<04|055>.npz`: columns of d Phi at unit vectors at powers 92 to 150, harmonics 1 to 13 (`far_weighted.py matrix`, N 151, L 14, J 90).
- `B_D<D>_r04.npz`: columns of d Phi at the block (p <= 90, mu <= 13) and next to it (`far_weighted.py block`, N 151, L 27).
- `*.log`: the logs of those runs and of the controls (`far_weighted.py check`, with each --mutate).
- `table.log`, `check.log`: the output of `far_weighted.py table` and of `check` with each `--mutate` (exit codes in the log).

`B_D100_r04.npz` (171 MB, over the 90 MB limit of AGENTS.md) is not here: `far_weighted.py block` makes it in about 45 minutes. Its numbers are in
`solver/inner_conv/data/far_weighted.csv` (kinds `block` and `next`).
- `run*.sh`, `runblock.log`, `runmat.log`, `mat_D100.log`, `sigma.log`, `table_a.log`, `far_weighted_sigma.csv`: the scripts and logs of the matrix, block and strip runs. `forecast.md`: the forecasts written before them.
