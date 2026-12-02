# I1108-mac: ladder_fit in the conformal variable w, planted and real runs, D 250 to 20000

Machine: the Mac (Apple silicon, macOS 27), one process at nice 10. Python 3.14.7, python-flint 0.9.0, mpmath 1.3.0,
numpy 2.5.4, scipy 1.18.1.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1108

Code: branch `wip/i1108-wfit` of the main repository (`hp/ladder_fit.py`, `hp/i1108/`; its README lists the commands).
Inputs: `I1098-mac-a/ladder_records/D*/direct_s.jsonl` of this repository, read at 0e8daa638 (the 20 points D 250 to
8000, and D 10000 and 20000 for the 22-point ladder).

| folder | what it holds |
|---|---|
| `predict/` | the prediction's inputs and outputs (geometry and gain only, no fit): `rho.txt`, `predict.json`, `gain_r*.json` |
| `planted_X_s20/` | `planted` at 20 seeds on the 20-point ladder X: `e`, `w` (r 0.055), `ew`, and `w_r*` (the r scan) |
| `planted_X_s40/` | the same at 40 seeds, `e` and `w` only (the sensitivity of F_w to the number of seeds) |
| `planted_X22_s20/`, `planted_X22_s40/` | `planted` on the 22-point ladder (X22) |
| `real20_F20/` | real fits on the 20 points with F from `planted_X_s20` |
| `real20_F40/` | real fits on the 20 points with F from `planted_X_s40` |
| `real22_Fx/`, `real22_Fx22/` | real fits on the 22 points, with F of X and with X22's own F |
| `regress/` | `--vars=e` on the 20 points: Δ∞ and bar equal `I1098-mac-a/fit20` |
| `criteria.txt` | `hp/i1108/criteria.py` on this folder: the posted pass criteria (exit 1: two fail as posted) |
| `compare_prediction.txt` | `hp/i1108/compare_prediction.py` on `predict/predict.json` and `planted_X_s20/` |
| `pilot_2seeds/` | a 2-seed pilot of w, not a measurement |

Each ± is F × max(h, s): a spread over fit choices (h) and a propagated data error (s) times a factor calibrated on
T1 to T4. It is not an enclosure. `python3 hp/i1108/collate_csv.py <this folder>` rebuilds `wfit.csv`.
