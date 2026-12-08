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

## What each outcome of dDelta = Delta(M 384) - Delta(M 320) means for model3x (added 2026-12-08 19:48 UTC, t5's request, before call 1)

The registered sigma at D 3.028 is 9.52e-9 = 3 x 3.17e-9 (I1206-mac/scripts/split_a9.py sigma_low: 3 exp(a + b D) through its values at D 3.031 and 3.0325). The
measured quantity is |dDelta| of the converged M 384 state (Delta of the last state, minus 2.2929411656406281688 at M 320).
- |dDelta| <= 3.17e-9: sigma holds at D 3.028; it overstates the change by the factor 9.52e-9 / |dDelta| (and the model's 1-sigma value 3.17e-9 by 3.17e-9 / |dDelta|).
  My prediction (4 to 7)e-10 falls here, which would mean an overstatement of 14 to 24 times.
- 3.17e-9 < |dDelta| <= 9.52e-9: inside the 3x bar, but the model's 1-sigma value is low by the factor |dDelta| / 3.17e-9 (1 to 3).
- |dDelta| > 9.52e-9: sigma is understated by the factor |dDelta| / 9.52e-9. That matters at once: march/delta_tilted.csv (dh610) uses model3x sigma below
  D 3.031 unchecked, at D 3.024 and 3.022 (the model's sigma there is larger still, 2.37e-8 at 3.024).
After call 2 the stated error of dDelta is the call-to-call change of Delta: |Delta(state 2) - Delta(state 1)|, an upper bound on what the next quadratic step moves it
(dh610's M 320 solve: the Delta steps were 8.0e-6, 6.5e-9, 8.1e-11, the last of 5e-17).

## Result (written 2026-12-08 22:04 UTC, numbers from rn/rn384_D3.0280_M384.jsonl and .json)

Re-noded M 384 at D 3.028 converged in 2 Newton calls (reason tol, |F| 1.084e-15, 2142 tilted steps, margin 5.4814e-4, end rel 1.0e-16),
Delta(M 384) = 2.2929411616664630018837 against dh610's Delta(M 320) = 2.2929411656406281688.
- dDelta = Delta(M 384) - Delta(M 320) = -3.97416517e-9. Call 1 moved Delta by -8.197e-10 (|F| 1.25e-4 to 2.12e-8), call 2 by -3.154e-9 (to 1.08e-15).
- Error of this dDelta from the Newton convergence, an extrapolation and not an enclosure: call 2 moved Delta by 0.149 per unit of its input |F|, so the
  step from the final |F| 1.08e-15 is about 1.6e-16; with the largest Delta/|F| sensitivity seen in this family (36, the M 320 lift of #1231) it is at most 4e-14.
  The call-to-call change (3.15e-9) is the step from an unconverged state and does not apply to the final one.
- The measured quantity is the resolution change M 320 to M 384, not an error bar on Delta(M 384); the truncation error of the M 384 value needs a third resolution.
- Bin (t5's list): 3.17e-9 < |dDelta| <= 9.52e-9. Inside the 3 sigma bar (|dDelta| / 9.52e-9 = 0.417; sigma overstates by 2.40), the model's 1 sigma 3.17e-9 is low by 1.254.
- Predictions scored: start |F| 1.25e-4 against central 1.5e-3 (range 1e-4 to 3e-2, inside, at its low edge); dDelta -3.97e-9 against -(4 to 7)e-10: wrong, 7.2 times the
  central value. The first step (-8.2e-10) matched only because state 1 was unconverged: the second step, with dz 2.8e-5, moved Delta by -3.15e-9 along the direction of
  the smallest pivot (4.18e-5, unchanged in both calls). Time per call 3899 s and 4147 s wall (expected 86 to 99 min).
- run_rn384.sh stopped after its call 3 by its own line-count check (a state that meets tol writes no jsonl line): rn384.exit says stop, the solve had converged.
