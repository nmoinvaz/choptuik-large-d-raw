# forecast (2026-12-23 21:3x UTC)
Run 1: chain_E7.sh rerun once, 1 core, nice 10, about 75 min (first agent: 19:05-20:19 = 74 min).
Forecast: every exit code as done.txt of the first agent; ift line `n0 = e^62.40, C7 = e^41.112`; flow audit max ratio 1.0405; r_tot 0.8622.
Records equal to stored ones to 1e-12 except times and paths.
Note 21:45: first start loaded the repo's OLD b5_path_review_lemmaS_rp0.139.json (symlink) -> F' would use the old eta tube.
Restarted with that file absent, so lemma_s_make regenerates it with the patched b5_bounds (as the first agent's run must have done).
Run 2 (22:00): b1_ustar_E7_check.py flow (my assignment) on the K_f box, ~9 min: forecast Sigma x_Phi = 29472.5 (stored flow_Kf.json) to 6 digits, row check and |T| deviation as stored (6.7e-4).
Scores: run 1 (chain rerun, 21:20 to 22:32 = 72 min): exit codes identical to done.txt, records bit-equal (25 compared; the 2 jump files differ only in a path string); ift e^62.40, C7 e^41.112: as forecast.
Run 2 (my flow, K_f): 29472.464222 against stored 29472.464213 (3e-10): as forecast; box 29607.940290 against 29607.940280.
Not forecast, found: eta/1024 -> 29463.1 passes; cells x 0.7 -> 21195 passes.
