| mutation | what | review (old file) | selftest --quick | enclose θ_s=100 | enclose θ_s=1000 | enclose --plant |
|---|---|---|---|---|---|---|
| m01 | E_norm × 0.1 | WRONG ENCLOSURE PASSES | FAIL S7 | FAIL: F6 tail P_s+P_0 G | FAIL: F6 tail P_s+P_0 G | FAIL: F6 tail P_s+P_0 G |
| m02 | E_norm without its first term | SILENT | PASS | FAIL: F6 tail P_s+P_0 | FAIL: F6 tail P_s+P_0 | FAIL: F6 tail P_0 |
| m03 | M_tail × 0.1 | WRONG ENCLOSURE PASSES | FAIL S5,S7 | FAIL: M_tail vs ‖(j0 μ−J)⁻¹‖ | FAIL: M_tail vs ‖(j0 μ−J)⁻¹‖ | FAIL: M_tail vs ‖(j0 μ−J)⁻¹‖ |
| m04 | ‖J‖_θ × 0.1 (in M) | SILENT | PASS | FAIL: M_tail vs ‖(j0 μ−J)⁻¹‖ | FAIL: M_tail vs ‖(j0 μ−J)⁻¹‖ | FAIL: M_tail vs ‖(j0 μ−J)⁻¹‖ |
| m05 | δ × 0.1 | WRONG ENCLOSURE PASSES | FAIL S7 | FAIL: contraction (δ radius / κ) | FAIL: contraction (δ radius / κ) | FAIL: contraction (δ radius / κ) |
| m06 | δ × 0.7 | SILENT | PASS | PASS w 3.90e-59, r* in | PASS w 6.00e-60, r* in | PASS (z_0 in: True) |
| m07 | L × 0.1 | caught by selftest/plant only | FAIL S5 | FAIL: F6 tail P_s | PASS w 9.00e-60, r* in | PASS (z_0 in: True) |
| m08 | n1, n2 × 0.1 (in L) | caught by selftest/plant only | FAIL S5 | FAIL: F6 tail P_s | PASS w 9.00e-60, r* in | PASS (z_0 in: True) |
| m09 | R = 0.99 u_m | WRONG ENCLOSURE PASSES | FAIL S2c,S3 | FAIL: |u|≤R assertion (P_s) | FAIL: |u|≤R assertion (P_s) | FAIL: |u|≤R assertion (P_s) |
| m10 | R = 0.9 u_m | WRONG ENCLOSURE PASSES | FAIL S2c,S3 | FAIL: |u|≤R assertion (P_s) | FAIL: |u|≤R assertion (P_s) | FAIL: |u|≤R assertion (P_s) |
| m11 | P_0 radius 0.9 R_s | SILENT | FAIL S2c,S3 | FAIL: |u|≤R assertion (P_0) | FAIL: |u|≤R assertion (P_0) | FAIL: |u|≤R assertion (P_0) |
| m12 | B_1 without 1/q term | caught by selftest/plant only | PASS | FAIL: F6 G | FAIL: F6 G | FAIL: F6 G |
| m13 | B_1 slow term δ_s/θ_s | caught by selftest/plant only | PASS | FAIL: F6 G | FAIL: F6 G | FAIL: F6 G |
| m15 | B_2 slow term × 0.1 | SILENT | PASS | PASS w 8.00e-60, r* in | PASS w 3.00e-60, r* in | PASS (z_0 in: True) |
| m17 | B × 0.1 | WRONG ENCLOSURE PASSES | PASS | FAIL: F6 G | FAIL: F6 G | FAIL: F6 G |
| m18 | Krawczyk A[−B,B] × 0.1 | WRONG ENCLOSURE PASSES | FAIL S8 | FAIL: planted Krawczyk | FAIL: planted Krawczyk | FAIL: planted Krawczyk |
| m19 | DG0(Z) − DG0(z_c) × 0.1 | SILENT | PASS | PASS w 5.50e-59, r* in | PASS w 9.00e-60, r* in | PASS (z_0 in: True) |
| m20 | d√x × 1.5 | caught by selftest/plant only | FAIL S3 | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences |
| m21 | d(x−y) = dx + dy | WRONG ENCLOSURE PASSES | FAIL S3 | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences |
| m22 | d(x+y) = dx + 0.9 dy | caught by selftest/plant only | FAIL S3 | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences |
| m23 | d(xy) = 0.9 x dy + y dx | caught by selftest/plant only | FAIL S3 | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences |
| m24 | P_0 s-derivative × 0.5 | caught by selftest/plant only | FAIL S2c,S3 | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences | FAIL: Jacobian vs finite differences |
| x01 | R = 1.002 u_m (control: must pass) | - | - | PASS w 1.83e-58, r* in | - | - |
| base | no mutation | - | PASS | PASS w 5.50e-59, r* in | PASS w 9.00e-60, r* in | PASS (z_0 in: True) |
