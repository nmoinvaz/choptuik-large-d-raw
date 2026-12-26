# I1326-echofree-rates-sprite: the drift rates of the solutions without an echo at D = infinity, numbers 40 to 100,000

Machine: choptuik-sprite3 (8 vCPUs, x86-64 Linux), python-flint 0.9.0; `review/` choptuik-sprite2.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `all.csv`, `all.log`: every number from 40 to 100,000 (99,961 rows, 5120 s), r^2 to 26 digits, the relative error of r by
  the first rule, by four numbers beta rounded to ten digits and by seven, and by how much the angle misses its multiple of
  pi. Made by `ef_all.py 40 100000 1 PROCS all.csv` with `ef_ode.py` beside it, the first version of
  solver/newmath/no_echo_phase.py. Read by `no_echo_phase.py summary`.
- `ef_z2.txt`: r^2 to 240 digits at 65 numbers, from the recursion of no_echo_infinity.py (no_echo_rates.csv).
- `review/`: the independent review of notes/NO_ECHO_FORMULA.md: its report, the outputs of
  solver/newmath/no_echo_formula_review.py with its controls (`final/`), and the author's commands rerun (`author_out/`).
