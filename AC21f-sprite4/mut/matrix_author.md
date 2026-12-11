| mutation | selftest --quick | enclose --mutate (baseline centre, --rounds 2) | what fired in enclose | interval = baseline? |
|---|---|---|---|---|
| ode_c2 | exit 1 (S1a,S2a,S2c) | exit 1 |  | - |
| ode_c1 | exit 1 (S1a,S2a,S2c,S5) | exit 1 | an equilibrium formula does not give F = 0 at the centre (the model is inconsistent with the closed  | - |
| ode_c0 | exit 1 (S1a,S2a,S2c) | exit 1 |  | - |
| ode_Fq | exit 1 (S1a,S2a,S2c) | exit 1 |  | - |
| ode_FTa | exit 1 (S1a,S2c,S3,S7) | exit 1 | an equilibrium formula does not give F = 0 at the centre (the model is inconsistent with the closed  | - |
| ode_FTb | exit 1 (S1a,S2a,S2c) | exit 1 |  | - |
| chart_dp | exit 1 (S1a,S2a,S2c,S7,S6) | exit 1 | a contraction does not close | - |
| chart_Tinf | exit 1 (S2a,S2c) | exit 1 | an equilibrium formula does not give F = 0 at the centre (the model is inconsistent with the closed  | - |
| slowfast | exit 1 | exit 1 | P_s: eigenvalues (mu, nu) = ([2.1424 +/- 2.74e-5], [0.64471 +/- 4.93e-6]) are not in the required or | - |
| planted_c2 | exit 1 (S4) | exit 0 |  | other interval w 3.69e-31 |
| match_p | exit 1 (S2c) | exit 1 |  | - |
| side_minus | exit 1 (S2c) | exit 1 |  | - |
| mtail_x01 | exit 1 (S5,S7) | exit 1 | M_tail is below the norm of the tail operator at j0 = NT + 1 | - |
| lip_x01 | exit 1 (S5) | exit 1 | a bound is below the measured truncation error | - |
| delta_x1 | exit 1 (S7) | exit 1 | a contraction does not close | - |
| enorm_x01 | exit 1 (S7) | exit 1 | a bound is below the measured truncation error | - |
| b_drop_q | exit 0 | exit 1 | a bound is below the measured truncation error | - |
| k_noB | exit 1 (S8) | exit 1 | the Krawczyk step does not contain a planted zero | - |
| k_pointJ | exit 0 | exit 0 |  | same lo |
| dual_r | exit 1 (S3) | exit 1 | DG0 (dual numbers) disagrees with finite differences of G0 | - |
| dual_div | exit 1 (S3) | exit 1 | DG0 (dual numbers) disagrees with finite differences of G0 | - |
| skip_ztail | exit 0 | exit 0 |  | other interval w 3.69e-31 |
| jnorm_drop | exit 1 (S5) | exit 1 | M_tail is below the norm of the tail operator at j0 = NT + 1 | - |
| ps_root | exit 1 (S2c,S3,S7) | exit 1 | DG0 (dual numbers) disagrees with finite differences of G0 | - |
| evec_sign | exit 1 (S2a,S2c,S7) | exit 1 | a contraction does not close | - |
| k_sign | exit 1 (S8) | exit 1 | the Krawczyk step does not contain a planted zero | - |
| dat_j | exit 1 (S2a,S2c,S3) | exit 1 | DG0 (dual numbers) disagrees with finite differences of G0 | - |
