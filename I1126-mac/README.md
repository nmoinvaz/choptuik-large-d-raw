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
| 100000 | `I1098-win2/ladder/D100000/jump/jump_ks100600.npz` and its held patch `jump_ks100600_ph.npz` |
| 100000 | hp residual parts `I1124-dh370/base/base8_ks100600.npz` (#1124's timing run) |

- `profiles/`: `profile_s.py` on D 250 and D 1000, the series in the state's own Moebius variable at two precisions
  (log10 norms per order, the local exponent against n S0', its controls), with the coefficients (`_coef.npz`) and
  the job logs (jobA, jobB).
- `band0/`: `band0_s.py`, the series at Moebius a = 1 to K 230 (and a = 0 to K 320), 80 digits: per field k_0 for the
  bar 1e-64, the decay per order rho, the last term, the tails (json), A_0's coefficients (`_coef.npz`), jobC.log.
- `join/`: `join_s.py` at D 1e5, A_0's join at the last node against hp's horizon rows in base8; `_held` with p's
  harmonics 5:13 projected out of both, `_block` and `_xl` the controls. `pdiff_D100000.log` is
  `tools/pdiff.py`'s row-by-row diagnosis: hp's p rows hold p1's harmonics 5-13 in place of the join there.
