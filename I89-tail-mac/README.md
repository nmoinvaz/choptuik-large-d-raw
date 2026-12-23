# I89-tail-mac: binomial tail evaluation and weight checks

Machine: macbook-air-m5, macOS arm64.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Check the tail term in the horizon weights at the stored point in I89-weight-sprite.
Before the run, require agreement with exact rational cases to relative error 1e-12,
refusal of non-admissible weights and a failure when the first tail order is shifted.
Compare tail_sup, kappa, admissibility and Z1 on both stored grids at their printed precision.
This tests the weight scan, not a certificate for the critical solution.

Code at 7bc59f189 in choptuik-large-d, base 24e33b980. Python 3.13.15, NumPy on
macOS 27.0.1, python-flint 0.9.0 and FLINT 3.6.0. One process per run.

- before.txt holds small probes on the base, including a synthetic row. probe.log
  checks s = 1/2 at the stored point with replay.py --probe on the base.
- check.log and control.log are the plain and shifted-order CLI checks without
  the stored point. Exit codes 0 and 1 respectively.
- replay.py regenerates the response in memory from I89-weight-sprite/point.npz.
  Run from solver/factored_s with the path to this script. replay.log gives the
  row counts. Compare stored_620.csv with new_620.csv and stored_1000.csv with
  new_1000.csv using cmp. Both pairs match. Each contains the eight listed
  columns, rounded as in the input grids. Curvature was not recomputed.
- controls.py uses the same point, checks the nearest floats around 0.51,
  and calls the script's run_check with the same response in memory. Run from
  solver/factored_s in a clone with the base commit. controls.log records the
  results. The check_*.log files give each case. The weight mutation triggers
  its deliberate ValueError after reporting the failing inequality.

Both stored grids start at nu = 0.51. Below it the old scan reported finite
values for unbounded tails, but the separate nu gate already rejected those
rows. The old grid accepted s = 1/2 at nu = 0.54 for both centre cutoffs.
That shape occurs in neither table. No result in section 13.10 changes.
