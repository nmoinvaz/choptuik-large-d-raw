# I1087-mm5: #1087's full solves at D 263, 265.08 and 267, the held-system control, and the chain base's diagnostics
Machine: mm5 (Mac mini, M5 Pro, hc name macmini-m5-pro), t5n's session. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1087

Kernel and scripts: choptuik-large-d d40a9c62 with ks_gate.py 3b3bfc60 (`~/Source/choptuik-1087/hp`), site
`~/Source/fastmul7-site`, Python `~/venv-314`. The #1087 scripts are `hp/i1087/` of branch `wip/i1087-1080`.

- `predict/`: `i1087/predict.py`'s Delta at D 263, 265.08, 267 with its bar, posted before any run (the Mac's run gave
  the same digits).
- `tools/`: the drivers `run_point.sh` (ladder_new.sh at one D) and `run_control.sh` (held_control.py), and the ladder
  scripts they run, copied by blob from `I1098-mac-a/tools/`.
- `inputs/`: the source states D250_h31, D300_h31, D360_h23 (I1098 ladder) and the chain's base
  `chain_anm_pin3_D263.5987.npz` (I966-dh370 ks_chain3b leg 15).
- `control/`: arm U of `i1087/held_control.py` (form S, the u horizon at ks 293, the chain's 23-step plan, the chain's
  held values): converged at the chain's base; stopped at D 264.3 with a NaN in form S's slaving on the chain's plan
  (`diag/arm_U_start.log`: the same at D 263.7 from a finite start).
- `diag/`: `i1087/diag_map.py` (5743db1b) on the chain's base: per-block residuals in form A and form S, the junction
  mismatch by harmonic (`diag_map_full.log`) and by horizon order 200-350 (`diag_map_ks.log`).
- `control_test/`: arm M at D0 only (the first check: Delta 1.682857740511191044, 3e-19 from arm U).
- `control_M/`: arm M of `i1087/held_control.py` (form S, Moebius a 8, ks 1.5n + 20, a new plan at each D, the chain's held
  values), ten D from 263.5987 to 265.2, all converged (`control_M.csv`, one row per D with Delta, gain, the 4 weakest
  sigma, their Delta shares and harmonics; `control_M.jsonl`, every Newton step; `held_M_D*.npz`, the states;
  `run_M.log`, rc 0 at 17:18 UTC).
  - `armM_vs_pred.csv`: Delta minus the ladder fit's prediction at each D (`i1087/chain_vs_ladder.py` d04cb964 on
    `I1087-mac/predict/pred_grid.csv`): +6.67e-12 at the base to +6.80e-12 at 265.2.
  - `foldfit.txt`: `held_control.py foldfit` on the last four and three D (its planted test passed first).
- `D263/`, `D265.08/`, `D267/`: the three full solves by `tools/run_point.sh` (ladder_new.sh, ladder_point2.sh e0cf5880,
  kstar_stage.sh v4, kmax_rule.py v2; fastmul7 kernel, Python d40a9c62, Moebius a 8, M 32 then the M 48 tail to kmax 23).
  Each has `jump/`, `rls/` (h5-h11), `rls13/`, `tail/` (M 48, h13-h23), `kstar/` (the k* stage: kstar.json, its
  re-converge), `sv/` and `run.log`. `record.jsonl` (= `direct_s.jsonl`, the file `export_delta_all.py` reads) is the
  point's record from `hp/i1087/make_records.sh` (ladder_record.py's fields: Delta, per-harmonic changes, err_resid,
  err_tail, err_xcheck_M, err_sum). `D265.08/job_blobcheck_fail.log` is a first launch that the tool pin refused.
- `sv/` (in each D): `hp/i1087/sv.py` (blob c9cf9248) on the tail's final state. `sv.csv`, `sv.log`: the state's own
  kfreeze 23 (the posted criteria's system). `sv_kf3.csv`, `sv_kf3.log`: the same state as the held system of kfreeze 3
  (harmonics 5-13 at its values, 15 and up at zero), the system of the control. `D265.08/sv/sv_empty_state_start.log` is
  a launch with an empty state (sv.py then returned 0; fixed in 1c0a679b).
- `delta_direct.csv`: per D, Delta (40 digits), the prediction and its bar E, the difference, the record's error terms, the
  k* stage's gain, F and rc (`hp/i1087/direct_csv.py`). `sv.csv`: all singular-value rows, both kfreeze values.
- `verdict.txt`, `verdict.csv`, `verdict_controls.txt`: `hp/i1087/verdict.py` on this folder (the posted criteria, OK or
  BAD each) and its six mutation controls, each of which must report BAD.
- `i1087_offsets.svg`, `i1087_conditioning.svg`, `plot_control.txt`: the graphs of the verdict post and the numbers they draw
  (`hp/i1087/plot_control.py`): |Delta - prediction| along D for the chain, arm M and the full solves, and the gain and
  sigma_Delta of the held system along D with the chain's wall marked.
