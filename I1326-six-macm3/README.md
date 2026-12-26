# I1326-six-macm3: solution 6 from D 46 to infinity with the center series

Machine: macm3
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/inner_conv/six_*.py and ladder_newton_n.cpp on branch wip/i1326-six of choptuik-large-d (solver built with
-DFL=4 -DIL=2).

- states/: one gzipped state for each of the 26 rows of solver/inner_conv/data/nodes_six.csv from D 46 up (20 nodes,
  held-out D 300, 100, 50, direct D 71.8419711486, 62.9734504976, 200), s6_D<D>_M<M>_J<J>_a<a>.txt.gz: "M J a", omega,
  then re and im of the harmonics. Delta = 2 pi / omega.
- solver.log.gz: every solve of this task up to the upload, one "== D .. M .. J .. a .." block each.
- walk.csv (M 17 walk down to D 45), precision.csv (M and J steps at D inf, 60, 46), forecast.md.
- Solves before 2026-12-26 02:04:46 UTC used the build with the older stop rule (branch wip/i1326-series-low), later ones
  e6704cab8 (wip/i1326-newton-stop). step_again.py gave stored states one more step with the new build:
  step_again_run2.log, step_again_M17.log.

## Below D 46

- states/: also one state for each row of kind low (D 42 to 14 so far).  Those rows are points, not nodes of a polynomial.
- From D 19 down the solver is the double-double build (ladder_newton_n.cpp and ladder_dd.h of commit ae7351cab, -DDDNUM),
  and the states have 35 digits.  low_run_dd.log (D 19 to 15) and low_run_dd2.log (D 14 down): two values of a, the J step and the M step at each D.
- low_run_a.log (D 34 to 26) and low_run_b.log (D 24, 22 and the M step at D 31): the two values of a at each D from 34 down.
  Their differences are in solver/inner_conv/data/low_six_a.csv.
- Superseded runs, kept for the record: low_run_a003.log (a = 0.03 below D 34, whose J step did not converge: D 31 and 28),
  low_run_a006.log (a = 0.06 at D 34 diverges), low_run_step001.log (a second a 0.01 below, itself unconverged at D 31).
- step_again_run2.log ends with its --mutate control ("1 states ... 2.18e-10, 1 fail"), which fails as it should.
