# AC23c-sprite1: Keller-Segel profile 2 continued past D = 9.75 in ln z to D = 9.993, and its modes there

Machine: Fly sprite (Linux x86-64, python-flint 0.9.0, numpy), 2026-12-11 13:34 to 15:15 UTC, code at main dc8bc520 with
`solver/harmony/brownian/ks_arc.py` and `ks_eig_scan.py` (new), merged into main afterwards. Numerical evidence.

- `grid_p2.jsonl`: profile 2 on a grid in u = ln z (`ks_arc.py grid`), D and A at two precisions per row.
- `atD_p2.jsonl`: rows at fixed D, 9.775 to 9.993 (`ks_arc.py atD`); `ks_continuation_ext.csv` is `ks_arc.py csv` of it
  (main's `solver/harmony/brownian/data/ks_continuation_ext.csv`); `_pairs` and `_grid` CSVs hold every precision pair.
- `eig2/`: the `ks_det.py` tables at the 14 D, 9.75 to 9.993, with the step tolerance 2^-(62 + ceil(1.7 log2 z)), and
  `eig_runs.jsonl`; `ks_eig_D.csv` (main's `data/ks_eig_D.csv`) is `ks_eig_scan.py`'s table of them.
- `eig/`, `checks/`: the first pass at step tolerance 2^-80. `checks2/`: every check and control log of the final pass,
  each ending with its exit code; `d_D9.95_first_attempt_unequal_steptol.log` is the match-point check that failed
  (3e-8) when the tables were built with unequal step tolerances.
- `step1/`: the reproduction of the fixed-D step's failure at D = 10 (`repro_fail*.py`, `repro_trace*.py`).
- `alpha_scan_D{10,10.5,11}.jsonl`: alpha(z) - 2 at those D (`alpha_scan.py`).
- `analysis.py`, `analysis_final.log`: the fits of 1/sqrt(10 - D) in ln z, of the end point and of the eigenvalue's slope.
- `fold_control.py`, `planted_D_solve.py`, `acb_sign.py`, `profile_shape.py`, `tangent.py`: the fold indicator and its
  control, the planted test of the fixed-D solve (and its mutation), the ball-arithmetic sign of Delta beside the
  eigenvalue, the profile's shape against 2/x^2, the branch tangent.
- `logs/`, `tables_d*/`, `run_*.sh`: run logs, the match-point tables, the batches.
