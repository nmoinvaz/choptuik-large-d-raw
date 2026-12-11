| mutation | what | selftest --quick | enclose θ_s=100 | enclose θ_s=1000 | enclose --plant | outcome | note | pending |
|---|---|---|---|---|---|---|---|---|
| m01_E_x0.1 | E_norm × 0.1 | FAIL S7 | PASS, w 7.00e-60, r* in | PASS, w 1.00e-60, **r* OUT** | FAIL (B<eps_meas) | CAUGHT: selftest S7; --plant | WRONG ENCLOSURE PASSES at θ=1000 |  |
| m02_E_skipfirst | E_norm without its first term j = NT+1 | PASS | PASS, w 4.50e-59, r* in | PASS, w 7.00e-60, r* in | PASS | SILENT |  |  |
| m03_M_x0.1 | M_tail × 0.1 | FAIL S5,S7 | PASS, w 7.00e-60, r* in | PASS, w 1.00e-60, **r* OUT** | FAIL (B<eps_meas) | CAUGHT: selftest S5,S7; --plant | WRONG ENCLOSURE PASSES at θ=1000 |  |
| m04_JN_x0.1 | ‖J‖_θ × 0.1 (inside M) | PASS | PASS, w 5.50e-59, r* in | PASS, w 8.00e-60, r* in | PASS | SILENT |  |  |
| m05_delta_x0.1 | δ × 0.1 (δ = 0.2 M E) | FAIL S7 | PASS, w 7.00e-60, r* in | PASS, w 1.00e-60, **r* OUT** | FAIL (B<eps_meas) | CAUGHT: selftest S7; --plant | WRONG ENCLOSURE PASSES at θ=1000 |  |
| m06_delta_x0.7 | δ × 0.7 (δ = 1.4 M E) | PASS | PASS, w 3.90e-59, r* in | PASS, w 6.00e-60, r* in | PASS | SILENT |  |  |
| m07_L_x0.1 | Lipschitz L × 0.1 | FAIL S5 | PASS, w 5.50e-59, r* in | PASS, w 9.00e-60, r* in | PASS | CAUGHT: selftest S5 |  |  |
| m08_n_x0.1 | norms n1, n2 of P × 0.1 (inside L) | FAIL S5 | PASS, w 5.50e-59, r* in | PASS, w 9.00e-60, r* in | PASS | CAUGHT: selftest S5 |  |  |
| m09_R_x0.99 | norm radius R = 0.99 u_m, point evaluated at u_m | PASS | PASS, w 1.00e-60, **r* OUT** | PASS, w 1.00e-60, **r* OUT** | FAIL (B<eps_meas) | CAUGHT: --plant | WRONG ENCLOSURE PASSES at θ=100,θ=1000 |  |
| m10_R_x0.9 | norm radius R = 0.9 u_m, point evaluated at u_m | PASS | PASS, w 1.00e-60, **r* OUT** | PASS, w 1.00e-60, **r* OUT** | FAIL (B<eps_meas) | CAUGHT: --plant | WRONG ENCLOSURE PASSES at θ=100,θ=1000 |  |
| m11_R0_x0.9 | P_0 norm radius 0.9 R_s (s_c = 0.99 R_s lies outside) | PASS | PASS, w 5.50e-59, r* in | PASS, w 9.00e-60, r* in | PASS | SILENT |  |  |
| m12_q_term_off | B_1 without the 1/q term | PASS | PASS, w 5.30e-59, r* in | PASS, w 7.00e-60, r* in | FAIL (B<eps_meas) | CAUGHT: --plant |  |  |
| m13_B1_slow_over_theta | B_1 slow term δ_s/θ_s instead of δ_s | PASS | PASS, w 5.30e-59, r* in | PASS, w 7.00e-60, r* in | FAIL (B<eps_meas) | CAUGHT: --plant |  |  |
| m15_B2s_x0.1 | B_2 slow term × 0.1 | PASS | PASS, w 8.00e-60, r* in | PASS, w 3.00e-60, r* in | PASS | SILENT |  |  |
| m17_B_x0.1 | B_1, B_2 × 0.1 | PASS | PASS, w 7.00e-60, r* in | PASS, w 1.00e-60, **r* OUT** | FAIL (B<eps_meas) | CAUGHT: --plant | WRONG ENCLOSURE PASSES at θ=1000 |  |
| m18_AB_x0.1 | Krawczyk term A[−B,B] × 0.1 | PASS | PASS, w 7.00e-60, r* in | PASS, w 1.00e-60, **r* OUT** | PASS | SILENT | WRONG ENCLOSURE PASSES at θ=1000 |  |
| m19_JZ_x0.1 | DG0(Z) − DG0(z_c) × 0.1 (variation over Z shrunk) | PASS | PASS, w 5.50e-59, r* in | PASS, w 9.00e-60, r* in | PASS | SILENT |  |  |
| m20_dsqrt_x1.5 | dual number: d sqrt(x) × 1.5 | FAIL S3 | PASS, w 2.70e-59, r* in | PASS, w 5.00e-60, r* in | FAIL | CAUGHT: selftest S3; --plant |  |  |
| m21_dsub_sign | dual number: d(x − y) = dx + dy | FAIL S3 | PASS, w 1.00e-60, **r* OUT** | PASS, w 1.00e-60, **r* OUT** | FAIL | CAUGHT: selftest S3; --plant | WRONG ENCLOSURE PASSES at θ=100,θ=1000 |  |
| m22_dadd_x0.9 | dual number: d(x + y) = dx + 0.9 dy | FAIL S3 | PASS, w 5.10e-59, r* in | PASS, w 7.00e-60, r* in | FAIL | CAUGHT: selftest S3; --plant |  |  |
| m23_dmul_x0.9 | dual number: d(xy) = 0.9 x dy + y dx | FAIL S3 | PASS, w 1.23e-58, r* in | PASS, w 1.70e-59, r* in | FAIL | CAUGHT: selftest S3; --plant |  |  |
| m24_dat_x0.5 | s-derivative of the P_0 series × 0.5 | FAIL S2c,S3 | PASS, w 5.50e-59, r* in | PASS, w 9.00e-60, r* in | FAIL | CAUGHT: selftest S2c,S3; --plant |  |  |
