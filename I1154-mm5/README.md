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
- sheet/: PLAN_XI.md amendment 5 (a), run by stored/achain.sh at 5d64225e. loop_D4000_r0.15.* and loop_D2000_r0.107.*
  are the half loops about s (0.0024 in xi) with their judge lines; path010_D*.log are path_diag.py --xi1=0.10
  --locate=40 at D 1000, 2000 and 4000. stored/start_M8_D2000.json is the D 2000 start (stored_start.py on
  I1098-mac-a/ladder_records/D2000/release_ls_h25_D2000.0000.npz).
- nested/: amendment 5 (b), the nested solves (b2_newton.py --levels=4) at xi1 0.10 (stored/bjob.sh for D 1000,
  achain.sh's last step for D 4000).

- hp8/: amendment 6 (c), hp's form S at M 8 on the ladder's layout. build8.sh and build8b.sh build hp at aefece8b (main's
  hp) and at 6415a52e (form S with M 8) on mm5 into ~/Source/i1154c/site and site_m8 (build_*_exits.txt);
  bits.sh runs fs_bits.py with both (bits_before/after.{json,log}, bits_compare.txt, bits_sites.txt: kernels and crate
  versions). cjob.sh runs hp8_delta.py at each D (hp8_D*.{json,log}); diag.sh runs hp8_diag.py (diag_D*.log; diag_D1000_run1.log
  stopped at the SVD on the Jacobian's return format, fixed in c1dbb328); its inputs (the ladder states and records of
  I1098-mac-a/ladder_records, and I1088-dh610/rls1000h13q's M 32 state for the bit check) are listed in
  inputs_SHA256SUMS.

- m16/: (d)'s pilot, B2 at M 16, D 1000, xi1 0.10. start_M16_D1000.json is stored_start.py --M=16 on the D 1000
  ladder state; pilot16.sh times one evaluation at M 16 (pilot_M16.log: the path's step matrix is singular) and at
  M 8 (pilot_M8.*, 45 s); path_M16.log and path_M16_eta075.log are path_diag.py at M 16 with the path's step eta 0.15
  and 0.075 (pathdiag16*.sh). pilot_M16_eta075.log (pilot16c.sh) is the M 16 evaluation at eta 0.075: it also stops
  on a singular step matrix, after 7 min.
  Option (1), why the M 16 path fails (ho_sing.py, one slot): hs_A (path step 0.075, with the step matrix's singular
  values), hs_B (0.15) and hs_C (0.075 with arc chords 0.0375) by hsing.sh; hs_T (Newton with a fresh Jacobian at arc
  steps 20, 22, 24) by htrace.sh; locate_M16_eta075.log (path_diag.py --locate=40, the Taylor series' radius along
  the arc) by hloc.sh. The M 8 baseline is I1154-mac/hsing.

The judges' outputs and the graphs are in I1154-mac/verdicts and I1154-mac/graphs.
