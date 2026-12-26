# I361-361nk3: the forecast of the third solution's certificate at D = infinity, its sharp center, and the driver's checks

Machine: surface-laptop-4 (Windows 11, 8 threads, 31.8 GB), 25 to 26 December 2026. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/361
Code: solver/inner_conv/third_361_{run,check,columns}.py on branch wip/i361-nk-third; note proof/A_all_third.md.
python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4, multidouble 7.2.0, one BLAS thread a process.

The third solution is not certified here. The run that would certify it needs up to 55 GB; the commands are in the note's
section 5 and use `center/third_56.json`.

- `center/`: `third_56.json` (nk_second.py's center at rho 1/56, grid 2^-192), `third_56_128.json` (the same on 2^-128,
  for the forecast; the final center), `pilot.*`, `sharp.*`, `sharp2.*`, `sharp3.*` (the four sharpen passes, `.exact.json`
  the integers on the 2^-192 grid), `ns56_start.json` (the unsharpened center of the early small-block runs).
- `states/`: ladder_newton.cpp states of solution 3 at M 49 and M 81, J 130, made by t5 (wip/i1326-rule).
- `logs/`: every log the note names, `forecast.md` (each forecast with its score), `ver_third60.json`.
- `logs/first/`: the driver run end to end on the first solution, with its two controls; `first_ns.json` is that center.
- `v/`: the weights of the block's rows from smaller blocks.
- `scripts/`: scratch programs behind `floors_*.log`, `fc*.log`, `col_*.log`, `fsplit.log`, `bymu_*.log` and the early
  `vprobe_*.log`; `bn.py` runs a script at below-normal priority with one BLAS thread and prints wall time and peak.
  They were run from the output folder, not from here.

The kept inverses are not stored.
- `mem/`: the in-place solve of `third_361_run.py inverse` and the peaks.  `memrun.py` (inverse then verify in one
  process, peak per phase), `new_*.log` with `new_*.json` (the new driver at (56,60,31), (60,31,30), (70,51,50)),
  `old_56.*` (the driver before, `third_361_run_before.py`), `first_*` (the four commands on solution 1),
  `compare.py`, `memfit.py`, `timefit.py`.  Their outputs: `logs/compare.log`, `logs/memfit.log`, `logs/timefit.log`.
