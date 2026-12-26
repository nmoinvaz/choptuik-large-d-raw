# I89-lemmas-sprite: logs and tables of far_weighted_quad.py (Lemmas G and D of the weighted norm, #89)

Machine: Fly sprite (x86-64 Linux, 8 cores, shared). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Written by solver/inner_conv/far_weighted_quad.py (proof/A_far_weighted_lemmas.md), states of I89-low-dh370/states, columns of I89-weighted-sprite/K_D100_r04.npz.

- `check_plain.log`, `check_<mutation>.log`, `check_exits.log`: `check` and its six mutations (K, one, strip, sg, lemma9, schur); exit codes in check_exits.log.
- `price3.log`, `far_weighted_quad.csv`: `price` (the table of weights, the residual ratio, K, the two-channel model and dsec); the CSV is data/far_weighted_quad.csv of the repository.
- `dsec_J90.log`: `dsec` on the computed section; `bound_ref.log`: far_weighted.py bound, the reference 0.6114.
- `block.log`: the log of the scratch regeneration of B_D100_r04.npz (far_weighted.py block, 34 minutes); that file (171 MB) is over the 90 MB limit and is not here.
- `forecast.md`: the forecasts written before the runs, and their score.
- `phiabs91_b.log`, `phiabs27_b.log`: `phiabs` (the sums of Phi^abs of D2 at nu1 91 and 27; their rows are in the CSV).
- `rerun/`: far_weighted.py and far_weighted_quad.py after the change of the share of omega, `check` with every mutation (exits.txt), and the
  old and new `z2` rows of data/far_weighted.csv (z2_rows_old_new.txt).
