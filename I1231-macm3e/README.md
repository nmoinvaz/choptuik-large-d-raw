# I1231-macm3e: the left-over failed lifts of #1231 with the node-0.9 recipe (M 96: D 7.5-7.877930; M 160: D 4.25, 4.5; M 192: D 3.6)

Machine macm3 (MacBook Air M3, 8 cores, 24 GB, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231. Order: t5, 2026-12-10 13:36 UTC (hc relay).
Recipe (t5, 13:36 UTC): lift from the converged lower-M state with a node added at 0.9 (the last node being 0.8 or less), ks 600, f64 above M 128 and dd at or below it, `--renode_h=0.001`;
a start whose last node is above 0.8 keeps its nodes. Predictions in `desk/` before each start; stop rules: a call cutting |F| by less than 10x while |F| > 1e-25, 2x the wall prediction, memory over 12 GB.
Code: `highm_check.py lift` of main d43e1ef5 (M 96: worktree choptuik-i1231m3b, venv-macm3-i1231b, kernel built 2026-12-09; M 160 and 192: choptuik-i1153m3, venv-macm3-i1153, kernel built 2026-12-05).
`tools/run_point.py` (the stop rules) is I1231-macm3d's; `tools/e_point.sh` runs one lift. Tag `lift1231e` (no stored checkpoint of another run resumes).
Layout: `inputs/` (start states, SHA256SUMS), `desk/` (predictions, then results), `out/` (jsonl), `logs/`, `states/`.
Start states: the M 64 states of D 7.5, 7.559265, 7.75, 7.87793 are I1231-dh170b's `inputs/m64_D*.npz` (nodes 0.02..0.7, kc 60, ks 100, |F| 5e-31 to 1e-30); D 4.25 M 128 is I1231-macm3d's converged state
(|F| 2.2e-30, nodes 0.01..0.7, kc 80, ks 300); D 4.5 M 128 is I1231-macm3b's (|F| 7.2e-31, same nodes, kc 80, ks 200); D 3.6 M 160 is I1231-macm3's (= I1231-dh170c's copy, cmp; nodes 0.005..0.8, kc 100, ks 250).
Nodes of every run: the failed run's list plus 0.9. For M 96 that is dh170b's `0.01,...,0.7` (they added 0.01 to the start's 0.02..0.7), kc 80, so the only changes against their failed lifts are the node 0.9, ks 600 and
the Jacobian (dd, as theirs was).
