# I1201-mm5: the #1200 law-of-Delta pipeline rerun with rows down to D 3.020, and the blind check of its prediction

Machine: Mac mini M5 Pro (mm5), `~/venv-md680` (numpy, scipy, multidouble), nice 19 beside the #1231 lifts.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1201 (order from t5, 2026-12-09 01:28 UTC).
Code: branch `wip/i1201` of the main repository, `solver/lowd_law/` (`fitlib.py`, `part2.py` = raw I1200-sprite scripts with the
paths changed only; `build_table.py`, `blind_check.py`, `run_all.sh`).

Bar, written before the run:
- Control 1: `build_table.py --mode sprite` returns the report's `delta_table.csv` byte for byte, and `part2.py real` on it gives the
  report's `real_{R,C,S}.json` (verdict, K, theta, predictions at 3.02/3.01/3 to 1e-9).
- Control 2: `build_table.py --mutate series` (series scaled by 1.001) fails its check; `blind_check.py --mutate shift` raises |z|.
- Rules unchanged from PROTOCOL.md: LOO-hat score, finite if LOO_F <= 0.5 LOO_P, power if LOO_P <= 0.5 LOO_F, else undecided;
  a real verdict needs the same class in >= 2/3 of the 15 cells (R,C,S x 5 windows) and planted identification >= 90 %.
- Error models: R = max(|change from lower M|, 1e-10); C (primary) = max(R, 0.01 |Delta - Delta_series|); S = max(R, |Delta - Delta_series|).
  A row with no lower M gets R = 1e-10.  Delta_series: the M 512 series at D0 3.0475, k <= 8, `hp/i1153/series_at.py`.
- Every verdict beside the old one; a control that fires stops the work.

Contents: `RESULTS.md` (the answers, and what each number is), `tables/` (the three Delta tables: `delta_table_added.csv` is the
primary one, the report's rows plus the new rows; `delta_table_current.csv` is the sensitivity table with the current best rows;
`delta_table_sprite_control.csv` is the report's table rebuilt), `results/added/` and `results/current/` (the pipeline's json and logs,
`summary.md`), `results/blind_check.{txt,json}`, `audit/` (fit_audit logs and the f64 against dd comparison), `logs/`.
Two inputs came from this repository's main by `git cat-file`: `I1067-dh610/series_D3.0475_M512_N12.npz` and
`I1153-mac/p3/pilot_predictions.csv` (the series' controls); the report's results from `I1200-sprite/` at 37f3fb7e0.

Follow-up (t5's order of 2026-12-09, `controls2/`): `CRITERIA.md` (registered at b96bf562f before any run), `RESULTS2.md`, `report.md`, `A/` (weighting scan),
`B_<truth>_s<seed>/` (the verdict-flip controls). Code `wip/i1201-controls`.
