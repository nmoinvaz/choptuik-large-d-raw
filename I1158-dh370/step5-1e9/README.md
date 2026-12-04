# I1158-dh370/step5-1e9: the h = 1e-9 box's new step 5 steps, each run once

Machine: dh370-fedora (Fedora, i7-8700, `nice -n 10` under `step5_run.py`, one BLAS thread). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158

Code under test: `wip/i1158-step5` at d989658741dfa5003e2006c26e987734f974d36b (origin/main 1be4f911 plus the six steps of `step5_inventory.py` below), run from a `git archive` of that commit.
Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0. Run 2026-12-04 (UTC).

- `exits.tsv`, `step_logs/`, `data/`, `logs/`: `step5_run.py 2 --only=c1kr_M3_1e-9,c1ctl_M3_1e-9,c1hier_M3_1e-9,c1hier_M3_1e-9_mut,c1rc_M3_1e-9,sc_M3_1e-9_rerun --with-deps`
  (the dependency is `c1box_1e-9`, the box about `A_M_refine_M3_a`). `logs/A_M_box_M3_1e-9.log` is the box's own log; the other logs of the six steps
  are `step_logs/<id>.log`, whose first line is the command.
- `scripts/`: the run script and the comparison of each step log (first line removed) with the committed `solver/proof/logs/` file.
