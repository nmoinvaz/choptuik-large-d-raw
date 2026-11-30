# I1126-mac: form S's horizon series against the derived fast factor S0, band 0's order and the join with A_0

Machine: Nathan's Mac (macOS, Apple silicon), shared with other helpers; runs at nice 10, at most 2 processes.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1126

Code: branch `wip/i1126-factored` of choptuik-large-d, `solver/factored_s/`; mobius_mp.py (the mpmath reference of
form_s.rs horizon_mob) from `wip/large-d-inner` 326ed1a9. States, all from this repository:

| D | state |
|---|---|
| 250 | `I1098-mac-a/ladder_records/D250/release_ls_h31_D250.0000.npz` |
| 1000 | `I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz` |
| 2000 | `I1098-mac-a/ladder_records/D2000/release_ls_h25_D2000.0000.npz` |
| 4000 | `I1098-mac-a/ladder_records/D4000/release_ls_h23_D4000.0000.npz` |
| 8000 | `I1098-mac-a/ladder_records/D8000/release_ls_h23_D8000.0000.npz` |
| 10000 | `I1088-mac-a/form_s/ks_scan/D10000_converged_step.npz` |
| 20000 | `I1098-mm5/ladder/D20000/tail/h13_M48.npz` |
| 20000 | `I1098-mm5/ladder/D20000/tail/release_ls_h13_D20000.0000_step.npz` (`D20000s`) |
| 100000 | `I1098-win2/ladder/D100000/jump/jump_ks100600.npz` and its held patch `jump_ks100600_ph.npz` |
| 100000 | hp residual parts `I1124-dh370/base/base8_ks100600.npz` (#1124's timing run) |

- `profiles/`: `profile_s.py` on D 250 (the state's own Moebius variable, ks 422) and D 1000 (Moebius a = 8, ks 900,
  `_a8_`) at two precisions (log10 norms per order, the local exponent against n S0', its controls), with the
  coefficients (`_coef.npz`) and the job logs. jobA and jobB (D 1000 at ks 1250) were stopped unfinished for the
  shorter a = 8 runs (jobG100, jobG140).
- `band0/`: `band0_s.py`, the series at Moebius a = 1 to K 230, 80 digits (`D20000s` the step state): per field k_0
  for the bar 1e-64, the decay per order rho, the last term, the tails (json), A_0's coefficients (`_coef.npz`),
  jobC.log.
- `join/`: `join_s.py` at D 250 (`D250_A0_vs_a0`: A_0, a = 1 orders below N, against the full series at a = 0, ks 422,
  140 digits), at D 1e3 to 1e4 (`_ff`: A_0 alone against the state's recorded converged residual, `--fref`;
  `D10000_ff_xl` its control), and at D 1e5, A_0's join at the last node against hp's horizon rows in base8; `_held`
  with p's harmonics 5:13 projected out of both, `_block` and `_xl` the controls. `pdiff_D100000.log` is
  `tools/pdiff.py`'s row-by-row diagnosis: hp's p rows hold p1's harmonics 5-13 in place of the join there.
  `pdiff2_D100000.log` (`tools/pdiff2.py`) compares the gated start, the guess and the held patch row by row.
  `D10000_hp80.json` is A_0's join at D 1e4 with every m row (m misses by 10^-21.08) and `D10000_hp80_heldm` with m's
  harmonics 5:31 projected out as p's (`--held_m 1`, not hp's residual). `heldm_D10000*.log` (`heldm.py` of the code
  branch): that mismatch by harmonic, dm/dp = -1 (the slow vector) at the held harmonics; `_plant_fast` and
  `_plant_slow` its controls (FAIL and PASS).
- The constants of the step-4 runs, by suffix, in `band0/` (A_0's series) and `join/` (its join): `_hp80`, `_hp120`
  hp's double-double 2 pi and hp's d/dtheta matrices at 80 and 120 digits, the step-4 verdicts (`join/jobHP.log`);
  `_dd80`, `_dd120` the double-double 2 pi with exact matrices (`join/jobDD.log`); `_ff` and no suffix exact 2 pi and
  exact matrices; `_pi` exact 2 pi with Delta moved by -eps Delta (`join/D1000_pi.log`). `_X_vs_Y` compares two series
  at the last node. `band0/D250_a0_dd100` and `join/D250_dd_vs_exact`: D 250 at a = 0, K 422.
- `perturb/`: `band0_s.py --dDelta` at D 250 (a = 1, K 230): the band of orders >= N at the last node against Delta's
  offset 1e-16 to 1e-30 (jobD.log), and `band1_dir.py`'s signed test from the pair +-1e-30 (`D250_band1_dir.json`,
  jobF.log): the band at the state is a shift of Delta by -1.606e-33.
- `perturb/dd2pi_shift.log`: `dd2pi_shift.py` compares D 250's delta* with -eps Delta, the shift hp's double-double
  2 pi makes (ratio 0.999999999998), and its control (2 pi as one double, FAIL).
- `profiles/D1000_a0_dps100*`, `_dps140*`, `jobH.log`, `jobH140.log`: D 1000 at a = 0 (z = infinity at t = -infinity),
  ks 900, at 100 and 140 digits; `D1000_a0_judged.*` the two compared: none dropped, PASS, every order at j = 1.
- `profiles/D1000_a8_growth.log`: `tools/growth.py`, the a = 8 series' growth per order against 1/|t| = 8 of z =
  infinity's image t = -1/8, with its control.
- `interior/` (step 6): `interior_s.py` on D 1e3 to 1e5 (`D*.json`, `D*.log`: F0's centre series against the nodes,
  F0's and F1's rows, the radii, the step counts at 1e-64 and 1e-40 with and without hmax 0.05, the seed law of today's
  steps, one centre series to x_l), the planted check and its control, the controls at D 1000 (`D1000_mutate_*.log`),
  jobJ.log (exit codes). `cost_s.py`'s table and its control (`cost.json`, `cost.log`, `cost_mutate_today.log`).
  `f1rows_diag.log` (`tools/f1rows.py`): D 2e4's F1 rows by x, K and cancellation. `run1_rows_nan/`: the first run,
  whose F1 rows were NaN from E's powers in float64 and hidden by max(); superseded by the run above.
- `tools/`: `pdiff.py`, `pdiff2.py` (the D 1e5 rows, join/), `f1rows.py`, `growth.py`.
- `derive/derive_s.log`: `derive_s.py`'s 14 checks and its controls (`--mutate=sign`, 1, 4, 8, 9, 12, 13, 14), with
  exit codes.
