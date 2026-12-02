# I356-dh610: real-axis scan of the D = infinity perturbation map S(lambda) at M = 3 and 5 (#356, GAMMA.md 6.1)

Machine: dh610 (dh610-fedora, i7-12700), at most 4 processes at nice 10, OMP and OpenBLAS threads 1.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/356. Code under test: `solver/inner_pert/first_order_hier.py`
`sch_lam` of choptuik-large-d at d029e318 (wip/old-tasks-3, on main 1d2e1a2a), venv-i1050 (python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4).

| file | holds |
|---|---|
| `lam_scan.py` | the driver: pilot, eval, refine, controls, report (docstring) |
| `logs/pilot_tol1e-6.log`, `logs/pilot_mutate_xi1.log` | the pilot at its first tolerance, and its xi1 mutation (must fail) |
| `logs/repeat_check_t1.log`, `_t4.log` | the M 5 evaluation twice at 1 and 4 threads: bit-identical |
