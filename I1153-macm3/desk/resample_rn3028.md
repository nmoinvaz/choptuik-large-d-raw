# desk/resample_rn3028: the re-noded M 320 -> M 384 seed at D 3.028 (#1153, t5's option (b), 2026-12-08 19:40 UTC, nothing run on the solver)

Machine macm3. Input: raw I1153-dh610/march/mq_D3.0280_M320.npz (converged, tol, |F| 1.42e-15, Delta 2.2929411656406281688, 20 nodes
(no 0.01), valley [0.005, 0.02], designed h (eps0 5e-4, kmax 80), A 1.45e-3, 2142 tilted steps, own plan 1855, margin 5.483e-4;
3 calls |F| 1.00e-2, 1.64e-5, 2.06e-8, 1.42e-15, 27 to 33 min each at 10 threads). Code: main cb6c9ab96 (hp rev), venv-macm3-i1153b.
The seed keeps dh610's nodes, valley, h, hp and plan; only the theta grid changes (resample_z exact, K 20, 84 blocks of M + Delta).
The chart has no valley index iv (designed h), so nothing in it depends on the grid but the unknowns.

Tails of block 0 (p1, odd), |c_k| at k = 193 / 241 / 289 / 313 of the M 320 states (desk/tails.py):
- 3.04315 (x chart): 6.4e-2 / 1.4e-2 / 2.0e-3 / 6.0e-4.  Delta(M 384) - Delta(M 320) there: -1.008e-10 (the pair in I945-win2).
- 3.030 (old chart):  2.1e-1 / 5.8e-2 / 9.6e-3 / 2.4e-3.
- 3.028 (re-noded):   2.6e-1 / 7.5e-2 / 1.3e-2 / 3.1e-3.  Ratio to 3.04315: 4.0 / 5.5 / 6.3 / 5.2; to 3.030: 1.23 / 1.29 / 1.31 / 1.30.

Predictions, written before any solver run:
1. Delta(M 384) - Delta(M 320) at D 3.028: -(4 to 7)e-10, central -5.5e-10 (the pair at 3.04315, -1.0e-10, times the tail growth 5 to 6.3
   at k 241 to 313). The registered model3x sigma 9.52e-9 is 3 x 3.17e-9: its model value is 6 x larger than mine. Sign: negative as at
   3.04315; if the change is nonlinear in the tail the sign could differ, so the range is stated for the magnitude only.
2. Start |F| of the resampled seed on dh610's plan (the probe, one residual): central 1.5e-3, range 1e-4 to 3e-2. Basis: the old-chart
   D 3.030 seed measured 1.11e-3 against a desk central of 3e-3 (factor 0.37, one sample); the tails grow 1.3 from 3.030 to 3.028.
   F per unit of the state change differs between charts, which is why the range is wide. |F| <= 1e-5 is not expected (under 5 percent).
3. Time per Newton call at M 384, 8 threads: 2142 steps x 0.040 to 0.046 min = 86 to 99 min (old chart: 108 min at 2391 steps). The 6 h budget
   (start 19:36 UTC 8 Dec, ends 01:36 UTC 9 Dec) fits the probe and three calls at most.

Result of the probe (2026-12-08 19:47 UTC, rn/rn384p_D3.0280_M384.*): |F| 1.25e-04 against the central 1.5e-3 (range 1e-4 to 3e-2): at the low edge, 12 x
the 1e-5 bar. Margin 5.481e-04, 2142 tilted steps, end rel 5.60e-06. The seed's h and hp are dh610's, resampled by zero-padded FFT.
