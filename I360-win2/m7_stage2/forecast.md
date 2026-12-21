# Stage 2 forecast, written before the runs (t5, 2026-12-21)

From solver/proof at main 53991f84 (M = 7 settings: R0_38 0.07, lemma S rp 0.08), venv-i1274, one BLAS thread.

| run | pass | forecast | range | basis |
|---|---|---|---|---|
| `fixed_point_M.py --table --Ms=7` | TABLE True (every recommended row holds, every control fails) | True | | stage 1 held at r0 0.07 |
| `fixed_point_M.py --data-table --Ms=7` | runs; value radius at h 1e-9 | 7e-10 | 3e-10 to 3e-9 | 7.4e-10 and 3.9e-10 at M = 5 |
| `lemma6_sector_M.py --M=7 --rp=0.08 --k=20 --box=1e-6 --Z=0.004489` | ALL CHECKS PASS (M = 7): True | True | | the scan held at 0.08, k 20 |
| `lemma6_jump_M.py --M=7 --box=A_M2_6a_M7.json` (lemma 6a(7) on the M = 7 certificate's exported state box, raw I360-dh610/ord28/data) | rho6a < 1 | 0.15 | 0.05 to 0.6 | 0.034 at M = 3, 0.079 at M = 5 |
| wall time | | 3 h | 1 to 12 h | 6a dominates |

Stop: a recommended table row that fails, lemma S or 6b0 failing, or 6a's backward integration failing (step-size
underflow) or G_slow not proved invertible. Each is reported on #360 before anything else runs.
