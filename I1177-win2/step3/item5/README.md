# I1177-win2/step3/item5: the check at D 245.6366 (mm5's pilot 1), the 8 rows of D 246-250, and dh170's D 330 on wip/i1177-series

predict.py of main on the 22 records (D 250 to 20000), 40 seeds: `p1.*` the target D 245.6366177558899 alone, `b9.*` that D and the 8 weak-pivot rows (exit 0, coverage check passes at all nine,
controls tight and shift fire). Direct 1.685676920135983106925320333861601737127 (mm5, err_sum 2.56e-20) minus C 1.685676920135983106927146075649542633067 = -1.826e-21, 0.0066 of E = 2.78e-19.
Gate logs of the branch head: `cn_p1_*.log` (check_numbers default, --full, --selftest), `mut6_*.log` (export_delta_all --verify --mutate=...), `errc6.log`, `audit_selftest2.log`, `jsc*.log` (jump.py series_check and its control).
README diff of the whole branch: `../readme_series_below250_330.diff`.
