# I1236-dh610: logs and diagnostics of #1236 S16 step 2 (complex-D port on main, dd staircase factor, ND runs)

Machine dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1236
Code: branch wip/i1236-main of choptuik-large-d (tip in REPORT_1236.md there).

* `forecast.md`: every forecast written before a run, with its score.
* `build2.log`, `build3.log`: hp builds (build3 with the real-first factor); `p1b_m32.log`, `p1c_m32.log`: P1 at M 32 before and after it.
* `nd96/`, `nd80/`, `nd80b/`, `nd80c/`: ND at D 3.5 (M 96 at Im D 1/16, M 80 at 1/16, M 80 at 1/32 in one leg, M 80 in three legs).
* `nd_m32_*.log`: ND at M 32 (D 4) after the port and its three mutations.
* `s32/`, `s32d/`: the S checks R, A, B, C, D, D2, KD2 (with gdefect and lo controls), DB at M 32; D's dmut control.
* `diag_*.py`, `diag_*.log`: the diagnostics (pivot ties in `lutest/`, residual blow-up scans, Jacobian consistency, cr, real solver control).
  The control of t5's order (`diag_real.py`, `diag_blocks*.py`): main's real solver against the doubled system at M 32.
* `rc_probe*.py`, `run_real.sh`: the runs stopped by another job's SIGSTOP (a codecbench pause; bash reports exit 147).
* No states (npz) are stored; the stored M 80 and M 96 inputs are in the code repository's hp/data/lowD_states.
