# I360-simple-macm3: checks of the multipliers' Jacobian at M = 1 and 3, run and control logs

Machine: macm3 (macbook-air-m3, Apple M3, 24 GB, macOS), one thread, python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360

Code and table: `solver/inner_conv/simple_zero_check.py` and `solver/inner_conv/data/simple_zero.csv`, branch
`wip/i360-simple-zero`, tip aab6923db; note `proof/A_simple_zero.md`.

| file | what it holds |
|---|---|
| `run.log` | the full run (all criteria pass) |
| `mutate_{leading,sign,moved,column,deep}.log` | the five controls (each exits 1) |
| `jump_step_scan.py`, `.log` | the difference step at xi = 0.3, M = 3, against the certified box |
| `jump_point_scan.py`, `.log` | the jump's Jacobian at xi = 0.3 to 0.13, and `lateral_np.jump` at its default r1 = 0.3 |
| `jacobian_conditioning.py`, `.log` | singular values of the certified M = 3 Jacobian in both charts |
| `forecast.md` | written before the runs |

The three scan scripts take the checkout's path from their second line.
