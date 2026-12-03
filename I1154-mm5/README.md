# I1154-mm5: B2 started from the stored ladder solves (step 0), the singular point near the ray, and (1)'s xi_move runs

Machine: macmini-m5-pro (Apple M5 Pro), at nice 10 beside D 50000's far point, worked by helper t5m from the
coordinator's Mac. Files relayed from mm5's raw clone on this Mac.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1154
Code: choptuik-large-d, branch wip/i1154-xi, hp/trackb2/ (mm5 worktree ~/Source/choptuik-i1154); the commit of each
run is on its log's second line. Terms: hp/trackb2/PLAN_STORED.md (step 0) and PLAN_XI.md (1), with their amendments.

- stored/: step 0 and the monodromy check.
  - start_M8_D1000.json, start_M8_D4000.json: stored_start.py's starts, #1098's ladder states resampled to M 8.
  - pilot_D4000.log: the first pilot, stopped by a singular step matrix (amendment 1's cause). pilot2_D4000.*: the
    pilot again on path_tp's Taylor-series starts (passes).
  - tp_*.json/log: tp_check.py, amendment 1's check (rows and Jacobians new against old, D 4000 real converges).
  - b2n_D1000.*, b2n_D4000.*: stage A, plain Newton at xi1 0.10 (the registered runs). b2n_D1000_run1_stopped.log and
    b2n_D4000_run1_Bfailed.log are the first attempts (stopped by hand; B's crash at xi1 0.2 lost A's record, fixed in
    87438c72).
  - diag_D4000_xi20_tp.log, locate_D*_xi20.log: path_diag.py on the path to xi1 0.2, which stops past the singular
    point s; locate prints the Domb-Sykes estimate of s along the ray.
  - loop_free*.{json,log}: the planted free-model loops (full, then half loops). loop_D1000*.{json,log},
    loop_D4000*.{json,log}: the real loops. loop_D1000.* and loop_D4000.* are the registered half loops (amendment
    4); the others are the stopped loops of amendments 1-3 (radius 1.20, 0.556, the full loop of radius 0.15) and
    D 4000's stopped attempts.
  - *.sh: the job scripts.
- xi_move/: xi_move.py at T2's X* (D 1000, M 8, 282 bits) at xi1 0.10, 0.15 and 0.2.

The judges' outputs and the graphs are in I1154-mac/verdicts and I1154-mac/graphs.
