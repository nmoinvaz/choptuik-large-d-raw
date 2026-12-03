# I1154-mac: B2's start, gate 1 (epsilon predictor against the level basins) and gate 2 (level basins at smaller readout radii)

Machine: macOS laptop (Apple silicon), coordinator's Mac, worked by helper t5m.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1154
Code: choptuik-large-d, branch wip/i1154-b2start, hp/trackb2/gate1_eps.py and hp/trackb2/t2b_probe.py; the
criteria are hp/trackb2/PLAN_START.md.

- gate1/: gate1_eps.py's log and JSON.
- gate2/: t2b_probe.py at D 1000, 282 bits, xi1 0.10, 0.125, 0.15 and 0.175 (logs and JSON).
- stored_diag/: step 0's pilot stop, taken apart on this Mac (branch wip/i1154-xi, hp/trackb2/path_diag.py,
  path_tp.py and tp_check.py; terms hp/trackb2/PLAN_STORED.md amendment 1). diag_D4000.log is the real path at
  D 4000 from the stored start with path.run's start, stopped by hand after three unconverged steps; diag_D1000_real.log
  the same at D 1000, which converges; diag_D4000_star.log the manufactured X* at D 4000 (stopped by hand after three
  converged steps). trace*.log take the first step apart (eta 0.15 and 0.10; trace2 adds the Taylor-series start).
  tp_smoke_D4000.* is a development run of path_tp at D 4000 (its control row was not run); the registered check is
  in I1154-mm5/stored.
- verdicts/: the judges run on this Mac over I1154-mm5's records: b2_newton.py --judge (step 0), loop_mono.py
  --judge (the monodromy check) and xi_move.py --judge ((1) at X*).
- graphs/: stored_newton.svg (hp/trackb2/plot_stored.py: step 0's max|G| and Delta_8 drift) and xi_plane.svg
  (plot_xi_plane.py: B2's paths in the xi plane, the singular point s and where each loop stopped), drawn on this Mac
  from I1154-mm5/stored at choptuik-large-d 2a6438e7.
- locate/: loc_check.py at 5d64225e, the planted check of the Domb-Sykes locator (free model from x 0.85) and its
  control (lambda 0.8 judged against 0.3, must fail).
- radius_prec/: radius_prec.py (committed as run at choptuik-large-d cb7731fc; the logs' header says 5d64225e+draft)
  at the ray's first points at D 4000 and 2000: the same reading at 282 and 564 bits, and the e^(lam x) fingerprint.
- verdicts/judge_sheet.txt: sheet_verdict.py over amendment 4's D 1000 loop and I1154-mm5/sheet.
- graphs/sheet_vs_D.svg: plot_sheet.py, s against D.
- verdicts/judge_nested.txt: b2_newton.py --judge --nested over I1154-mm5/nested (amendment 5 (b)).
- graphs/nested_vs_plain.svg: plot_nested.py at choptuik-large-d a5bea170, the nested solves against step 0's
  plain Newton.
- verdicts/judge_hp8.txt: hp8_delta.py judge over I1154-mm5/hp8 and the nested records (amendment 6 (c)).
- graphs/hp8_m8.svg: plot_hp8.py at choptuik-large-d 83e59132, (c)'s M 8 solves and the Jacobian's singular values.
- verdicts/m_decay_D1000.txt: m_decay.py on the D 1000 ladder state, the harmonic decay and (d)'s predicted offsets.
- graphs/m16_estimate.svg: (d)'s estimate, the harmonic decay and the Newton iterations per path step at M 8 and M 16 (hp/trackb2/plot_m16.py).
- hsing/: ho_sing.py at M 8 (path step 0.15) on this Mac, the baseline for I1154-mm5/m16's hs_* runs.
- graphs/m16_hsing.svg: why the M 16 path fails (hp/trackb2/plot_hsing.py).
