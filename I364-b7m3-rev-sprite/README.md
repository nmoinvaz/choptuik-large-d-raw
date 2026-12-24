# I364-b7m3-rev-sprite: records of the second reader of B7(3) (chi by a forward variational solve, assembly runs, reruns of b7_M3.py, the second H2 program on the u* chain, a label flow from z1 = 1e-4)

Machine: Fly sprite (x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0), agent for t5, 2026-12-23 to 2026-12-24.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Code: solver/proof/b7_M3_check.py (branch wip/i364-b7m3-review); report proof/B7_M3_review.md.

| file | what |
|---|---|
| chi_M3_u0.00855.json, chi_M3_prelim.json | chi (2 x 13) at sqrt(0.00855) from the forward variational solve (N 60, tol 1e-85; the preliminary one N 60, tol 1e-70) |
| chi_M1_chainC_xi0.114.json | the same at M = 1, chain C |
| chi_corners.* | chi at complex corners of the polydisc against the record's balls |
| kframe_V_ref_M3.json | column phases of j1_labelflow_M3_rev.eigen_frame (the frame of the stored I + R~) |
| b7_check_* | b7_M3_check.py b7 runs: as claimed, with the tail, repaired; both chains |
| planted_M1_chainC.log | the planted M = 1 run against b1_ustar_C_ift.json |
| bridge_lin_* | homogeneous label-frame growth from t0 to u* (lower estimate of C_E) |
| h2_second_Tustar_lnn100.json | j1_h2_second.py chain at ln n = 100, targets 0.0033, 0.0048, 0.00855 |
| rerun_* | reruns of b7_M3.py (box, adjoint, check, E, ell, b7, controls), region and close of the u* chain |
| flow_M3_u0.00855_z1_1e-4.json, eps_z1_1e-4.json, flow_z1_1e-4.log.gz, p4_5e-4_vs_1e-4.log | label flow from z1 = 1e-4, its Groenwall record, its log, and the label change between the starts 5e-4 and 1e-4 (0.0251 against the bound 0.0824) |
| forecast.md | forecasts written before the long runs, scored |
