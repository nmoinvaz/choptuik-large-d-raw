# desk/predict_diag3020: jac_diag --w 16 on the D 3.020 M 384 seed with the harmonic report (#1153, t5's C1'; written 2026-12-10 04:03 UTC, before the run)

Machine macm3. Code: hp rev cb6c9ab9 (hp build) plus hp/i1153/jac_diag.py from main dd683f9c (Python only; near_null.py unchanged). State: I1153-macm3/rn/seed384_from320_D3.0200.npz (1889 steps), A 1.45e-3, --gmres 0, 8 threads.

Predictions
1. The 16 smallest sigma reproduce the first 8 of the earlier run (1.55e-15, 3.00e-15, 7.16e-13, 1.14e-12, 2.63e-11, 3.06e-11, 5.32e-10, 5.57e-10) to 3 digits (90 percent; the f64 LU and the subspace iteration are the same), and add 8 more between 5.6e-10 and 2e-7 (central: pairs near 6e-9, 2e-8, 8e-8, 2e-7), rising monotonically.
2. All 16 have centre mass above 0.99 (85 percent); one or more with node 0 or the horizon above 0.05: 15 percent.
3. Top harmonic of each of the 16: in p1 (odd k) at k 270 to 383 for the sigma below 1e-10 (the first six), 90 percent; the pairs share a harmonic or are adjacent odd k. The sigma between 1e-10 and 1e-7 sit at k 230 to 330 (70 percent). The top harmonic falls with rising sigma, as in dh610's M 320 states (k 305, 243, 229, 237 for the weakest). A c0 (even k) top harmonic among the six weakest: 15 percent.
4. Wall: the f64 step 3733 s plus the subspace at w 16 (8 iterations of two solves each, about twice the w 8 time of 3864 s total): 4000 to 4800 s. Peak memory 3 GiB.
5. H is refuted if the weakest direction's top harmonic is below 200 or in c0 (t5's test).
Cap 2 h from the start, then stop and report.
