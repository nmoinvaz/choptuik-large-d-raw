# I1326-s89low-surface: echoing solutions 8 and 9 below D 46 by the double-double series solver

Machine: surface-laptop-4 (Windows, 3 solver threads, below-normal priority). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-s89-low` of choptuik-large-d (`solver/inner_conv/series_low_a.py`); the solver is
`ladder_newton_n.cpp` with `ladder_dd.h` of branch `wip/i1326-lowd-speed` (ae7351cab), built with clang and -DDDNUM against
the GMP and MPFR of a venv's gmpy2. The start states come from `I1326-ninth-mm5/newton/low89/`. Numerical evidence.

| path | what it holds |
|---|---|
| `walk8/`, `walk9/` | `walk.jsonl` (one line a point), `rejected.jsonl`, `solver.log`, the value's state of each D (gzip) |
| `walk8.log`, `walk9.log` | the walks' lines |
| `ctl/` | the control at D 46 from the D 50 state |
| `forecast.md` | forecasts, written before the runs, and their scores |
| `inc/win_shim.h` | what the Windows build adds |
