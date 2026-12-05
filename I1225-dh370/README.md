# I1225-dh370: pilot solves of the DSS critical solution at complex D (dss_c.py) against the cut formula's continuation

Machine: dh370 (Linux, float64 numpy, 2 threads, nice 10).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1225
Code: branch wip/i1225-complexd of nmoinvaz/choptuik-large-d, `solver/complexd/` (commit at the last post of the issue).

- `states/`  converged real-axis states at D = 10 (`base_N<N>_D10.npz`: z, D, N, Delta) and the marched complex states
  (`march_*_D<re>_<im>.npz`)
- `logs/`    stdout of every run (step 2 `step2*`, step 3 `step3*`, baseline continuation, diagnostics `diag*`)
- `march/`   the march's per-point records (`march_*.jsonl`) and logs
