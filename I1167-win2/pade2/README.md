# I1167-win2/pade2: why win2 and macOS disagreed on the peak stage, and the fix (t5's order of 4 Dec 2026, #1167)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167. Branch `wip/pade-duals` of choptuik-large-d,
head f65fdb71 (7 commits from origin/main 0e744d5c, not merged, no PR). venv-i1167fa: Python 3.14.10, numpy 2.5.4, mpmath 1.3.0, multidouble 6.7.0,
scipy 1.18.1. t5's Mac run of the previous head 61639afd is in the raw repository's `I1167-mac/pade_peak` (raw e55124ae7); `mac_inputs/` holds copies of its log and
compare.out. The requote of notes/PADE_FAR_END.md that 61639afd carried is off the branch (side branch `wip/pade-duals-requote`) until a Mac comparison exits 0.

## The finding (diagnosis/)

The two machines did not take a different branch. They solved slightly different problems.

- `diagnosis/mac_vs_win2_logs.txt` (`tools/diag_logs.py`): of the 36 optimizations, 0 differ in rank, 0 in Newton step counts (not at any stage), 0 in stage count, 0 in
  threshold; 1 differs in which of the last three stages gave the dual. tau differs from stage 1 on (3.1e-13) and reaches 7.2e-12: the central points differ because the data do.
- `diagnosis/mac_vs_win2_fields.txt` (`tools/diag_fields.py`): the inputs already differ: the error model's intercept (8e-16), slope (3.9e-15), tail residual (4.3e-13),
  rel_30 (1.2e-14), and chord2's own peak (6e-14).
- `diagnosis/rel_noise_1e-15_case_wf0.99_n23_chord2_at_61639afd.txt` (`tools/relnoise_case.py`): the same case with the error model's list moved by 1e-15 relative per
  entry: P_lo moves by up to 8.9e-7 (Mac against win2 on the case: 4e-7), P_hi by 2.7e-12 (8.9e-11), tau by 3.2e-12 (7.3e-12). P_lo moves a billion times its data.
- `diagnosis/svd_noise_1e-16_case_wf0.99_n23_chord2_at_61639afd.txt` (`tools/svd_noise_case.py`): the whitening SVD's singular vectors moved by 1e-16 absolute: P_lo moves by 6.7e-16.
  The SVD is not what separated the machines on P_lo's third digits, though it moves it at 1e-13 (below).
- `diagnosis/plantfit_probe_at_61639afd.txt` (`tools/plantfit_probe.py`): the plant fit's 26 x 12 real system (cond 1.2e4 to 2e4) solved by numpy's lstsq and by la.lstsq
  differs by 2e-13 to 1.4e-12 in x, in digits that depend on LAPACK.

Platform-dependent float64 steps feeding the minimisation, found and fixed: `pade_geometry.Plant.fit` (numpy lstsq), `pade_twin_count.err_model` (numpy log10, polyfit, libm pow),
and the whitening basis of `ipm` (numpy SVD; moved P_lo by up to 3.6e-13 relative between OpenBLAS kernels on win2). Now la.lstsq, la.flog/la.polyfit/la.fpow and
multidouble's dd_eigh, whose bits do not depend on the machine.

## What the fix does, measured here

- `selftest/`: `selftest_clean.txt` exit 0, and `radius`, `noproj`, `dual`, `f64data`, `floatdata` each exit 1 (`*.exit.txt`). Margins: separable 3.3e-10, Chebyshev 3.3e-11,
  8-term bracket 3.3e-6; whitening basis moved by 1e-16: P_lo 2.2e-16; the data fingerprints are unchanged when numpy's lstsq, polyfit and log10 move by 4e-16 (n = 23 and 31).
- `cases/`: `case_all18_data_only.txt` (the data fingerprints of the 18 cases, `pade_twin_peak.py case --no-ipm`, 51 s) and `case_all18_data_only_floatdata.txt` (the old numpy paths);
  `case_wf0.99_n23_kindchord2_*.txt` and `case_wf0.99_n31_kindarcjump_*.txt` under OPENBLAS_CORETYPE default, Nehalem and Sandybridge: byte for byte equal.
- `new_default/`, `new_nehalem/`: the full `peak` stage (exit 0, 1541 s and 1542 s), `peak_plants.json`: `compare_default_vs_nehalem.txt`: zero floats differ except `seconds`
  (`tools/pade_peak_compare.py`, exit 0); the logs agree line for line apart from timings. `new_scale/`: `--mutate=scale`, exit 1, P/P_own 0.691-0.697.
  `compare_new_default_vs_mac_previous_commit.txt`: against the Mac's output of 61639afd the criterion fails (expected: that was the old code).
- `ci/run47363643932_f65fdb71/`: Bits run 47363643932 on the head, green on ubuntu, macOS and Windows. `cases_<os>.txt`: the two clean cases are byte for byte equal on the
  three runners, and equal to win2's `cases/` lines (apart from Windows' CRLF). `cases_floatdata_<os>.txt`: with the old numpy fits the runners differ from each other
  (P_lo by 1.5e-6 and 1.7e-6): the control. `selftest_step_<os>.txt`: the selftest passes and the five mutations fail on each runner. `compare_job_step.txt`: the compare job.

Not done: the Mac comparison of this head (t5). Commands in the #1167 post: `case --no-ipm` against `cases/case_all18_data_only.txt` (1 min), then `peak OUT` against `new_default/peak_plants.json`.
