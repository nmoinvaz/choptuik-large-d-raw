# desk/predict_diag3016_3018: jac_diag --w 4 at the M 384 seeds at D 3.016 and 3.018 (#1153, t5's order; written 2026-12-10 05:13 UTC, before either run)

Machine macm3. Code hp cb6c9ab9 + jac_diag of main dd683f9c. Seeds (exact M 320 -> 384 resample by desk/build_seed_rn.py, as at 3.020; the solve's own file, stored plan):
- 3.016: seeds/seed384_from320_D3.0160.npz from I1153-dh610/m317/D3.016/m317_D3.0160_M320.npz (converged, reason tol, 5 calls, margin 5.769e-4), 2381 plan steps.
- 3.018: seeds/seed384_from320_D3.0180.npz from I1153-dh610/m318b/m318b_D3.0180_M320.npz (converged, reason tol, 5 calls, margin 5.723e-4), 2534 plan steps.
Run: A 1.45e-3, --gmres 0, --w 4, 8 threads, nice 10. The 3.018 run starts only if the 3.016 run is done by 07:30 UTC; stop by 08:00 UTC.

Predictions. Basis: M 384 pivots at the seeds were 4.2e-5 (3.028) and 3.8e-5 (3.024), and 1.7e-8 at 3.020 (sigma_min 1.55e-15); the M 320 sigma_min is 2.1e-7 at 3.020 and 4.3e-7 at 3.016. The jump between 3.024 and 3.020 is abrupt, which a smooth growth with D would not give.
1. sigma_min at 3.016: about 1e-15 or below 1e-12: 40 percent (weakness is M 384's at every D at 3.020 and below); between 1e-12 and 1e-8: 25 percent; 1e-8 or above: 35 percent (the weakness grows with D toward 3.020, or is specific to the 3.020 seed). Central: 1e-13.
2. sigma_min at 3.018: more likely than not between those of 3.016 and 3.020; 1.5e-15 or below 1e-10: 50 percent.
3. The four weakest at 3.016 are p1 (share of the vector in p1 at least 0.99): 85 percent; c0 or node mass above 0.05: 15 percent.
4. Share of each direction's p1 weight above k 251: 0.7 to 0.95 (3.020: 0.74-0.94 for the weakest six); above k 329: 0.1 to 0.7 (3.020: 0.10-0.67).
5. Wall: the f64 step scales with steps: 3461 s x 2381/1889 = 4360 s (3.016), 3461 x 2534/1889 = 4640 s (3.018); w 4 adds about 30 s. 3.016 from 05:15 ends near 06:30 UTC; 3.018 from 06:30 ends near 07:50 UTC, before the 08:00 stop. The 2 h cap (120 min) is shorter than the two runs together (about 150 min): the 08:00 stop binds.
Reading: if sigma_min at 3.016 is about 1e-15 too, M 384 is weak at every D from 3.020 down and is not the resolution to use; if about 1e-7, the weakness grows with D toward 3.020 (t5's discriminator).
