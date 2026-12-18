# I366-mac: lever estimates for Theorem B(1)'s threshold ln n0 (double precision, numerical evidence)

Machine: MacBook Air (Apple M5), macOS 27.0.1. Python 3.14.7, numpy 2.5.4, mpmath 1.3.0, python-flint 0.9.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366

Nothing here is a bound or a certificate. The scripts are in the main repository's `solver/proof/`, and the results are
written up in `notes/P7_scope.md` 4.4.

| File | What it holds |
|---|---|
| `n0_levers_repro.log` | `n0_levers.py`: the term-by-term reproduction of ln n0 = 89.75, and its three controls (`--mutate=xphi`, `ustar`, `minbd`) with their exit codes |
| `n0_inner_check.log`, `n0_inner_check_mut_sign.log` | `n0_inner.py check`: Y_in against the series, Z1 against the exact model at n = 1e8, the label distortion against `b5_label_check.log`, the real-axis Y_in; and its control |
| `inner_numeric.json`, `.log`; `inner_numeric_b.json`, `.log` | `n0_inner.py --z0=1e-3 --z2`: Y_in, Z1, Z2's forced part and the label distortion r at each u* |
| `inner_z0.json`, `.log`; `inner_z0_z2.json`, `.log` | `n0_inner.py --z0=2e-3` (and with `--z2` at u* = 0.0081, 0.04): the same quantities from another start point, the spread quoted |
| `inner_label.log` | `n0_inner.py label`: the direct label of Z1 and Z2 against the chain's bound of it |
| `levers.json`, `levers.log` | `n0_levers.py levers`: the lever table, and its control `--mutate=lever_ustar` |

The logs name commits of the branch `wip/i366-levers` before one commit title was reworded. The trees are the same:
d12834c6 is 2eb0c8f8 and 46d0e518 is b0275b89 after the reword; 2f713cd2 is unchanged.
