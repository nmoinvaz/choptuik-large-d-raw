# I364-tubebox-sprite: lemma S's tube over a parameter box at M = 3 (and M = 1), and the label flow over the box with it

Machine: Fly sprite (x86-64 Linux, 8 cores), headless run for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Code: `solver/proof/lemma6_tube_box.py` and `j1_labelflow_M3_rev.py` on branch `wip/i364-tubebox` (python-flint 0.9.0, FLINT 3.6.0);
note: proof/J1_tube_box.md. Scripts that made the files: `run_tubes.sh`, `run_flow.sh`, `run_checks.sh` (from `solver/proof/` of that branch).

- `tube_M3_<b>.json|log`: `tube --M=3 --box=<b>` (K = 2 at 1e-9 and 1e-8, K = 3 at 1e-7 and 1e-6), lemma S's own rho at 24 points of the box.
  `tubes_M3_K3.json|log`: rho_box for b = 1e-12 ... 1e-6 at K = 3. `tube_M3_1e-9_sumabs.log`: the looser first-degree part (`--corners=0`).
- `flow_M3_u0.00855_box<b>.json|log`: the label flow over the box with the proved tube (`--tubefac` 5781 and 578000), compared with the author's.
- `orders_M3_1e-9.log`: Part 1, the orders, the series' and the residual's wrapping. `check_*.log`: the Taylor models against point runs.
- `mut_*.log`: `--mutate=jet|half|series`; `tube_M1_2e-6.*`, `mut_*_M1_2e-6.log`: the M = 1 control against `b5_path_review_lemmaS.json`.
- `exit_codes.txt` (tubes: the first two blocks are the same commands run twice, before and after `lemma_S_at` took the centre's N; flows),
  `exit_codes_checks.txt` (the rest): each line is a command and its exit code. `forecast.md`: forecasts and their scores.
