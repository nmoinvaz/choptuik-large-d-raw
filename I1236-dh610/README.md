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

Phase 2 (Delta(D) at complex D against the formulas; branch tip in REPORT_1236b.md):

* `ofa/cdelta_D4_M32.csv`, `cdelta_D5_M32.csv`, `cdelta_D5_M40.csv`: one row per point. Columns D_re, D_im, M, Delta_re, Delta_im, F, step,
  formula57 (hp/data/delta_formula.json), readme (the rational formula), then ref57 (the Chebyshev series), newton_steps and seconds.
  The D 5 M 32 rows y = 1/4 and 1/2 were rebuilt by `complexd_delta.py rebuild` from their saved states (a file replace dropped
  the run's own rows), their step, newton_steps and seconds taken from `d5m32b.log`; the header of that CSV was added by hand.
* `ofa/states/`: the states of every row (`cstate_*.npz`) and the real states the legs start from (`real_D*_M*.npz`).
* `ofa/real_deriv_*.json`: real solver's central derivative of Delta in D; `ofa/conj_*.json`: the conjugate solves.
* `ofa/*.log`: runs (`d4m32*.log`, `d5m32*.log`, `d5m40.log`, `real*.log`), `chain*.sh`: the job chains (chain 5 and 6 were stopped by hand).
* `ofa/formulas.py`, `partA.py`, `partA.txt`: the formulas at D 4 and 5 + iy before any solve; `formula_slopes.py`, `.log`: slopes of the formulas against the solver's.
* `forecast.md` has the phase-2 forecasts and their scores.
