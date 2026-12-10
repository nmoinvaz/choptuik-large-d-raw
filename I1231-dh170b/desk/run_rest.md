# The other 14 points at M 96; written 2026-12-10 04:08 UTC, before the run

Setup: inputs/list.txt = list_full.txt without D 5.0 (done), in order of D; LANES 2, THREADS 3, nice 10, HOURS 14 (no lift starts later), per-lift cap 21600 s; unit i1231b-rest.
Control: the D 4.25 reproduction of the pilot stands for the same build and script; each point also has its own pass test: |F| below 1e-25, no 'failed'.

## Predictions
- All 14 converge at |F| 1e-30 to 1e-29 (the pilot and macm3's six all did); probability 85% for all 14, 98% that no lift ends 'failed' at the 14-call limit for lack of a root (D 4.75-5.75 at M 128 stalled, M 96 never did).
- Wall per point 60-130 s at THREADS 3 (66 s at THREADS 6 for D 5.0 and D 4.25; macm3's 107-137 s at THREADS 3 on arm64); the 14 in about 12-25 min over two lanes. Peak RSS 0.4-0.5 GB.
- Change M 96 minus M 64: smaller in size than the M 48 to 64 change of delta_dd_lowD.csv (probability 85% each): D 6.0 below 3e-14, 6.25 below 7e-16, 6.5 below 5e-16, 6.75 below 1.2e-16, 7.0 below 1.8e-17,
  7.25 below 1.2e-18, 7.5 below 2.3e-19, 7.559265 below 2.1e-19, 7.75 below 8e-20, 7.87793 below 1.9e-20, 8.0 below 9.5e-21, 8.059375 below 1.6e-20, 8.1375 below 2.1e-20, 8.2 below 2.2e-20.
  Central guess, from D 5.0 to 5.25 (changes -5.2e-14, -1.4e-15, +1e-16, -7e-18 at 5.0, 5.25, 5.5, 5.75): sizes fall about 10x per 0.25 in D to 6.25, then to the float floor; I expect the change to be at or below the double-double resolution of the stored M 64 values (about 1e-30 in lo, but their F is 1e-30 to 1e-31, so differences under ~1e-28 are not distinguishable from Newton noise) from D 6.75 up.
  This is a guess from one D-profile, not an error bar. Where the change is under 1e-25 the M 64 row was already M-converged at the digits quoted.

## Events (2026-12-10 UTC)
- 04:12 and 04:13: D 7.0 and D 7.25 converged at |F| 5.9e-27 and 5.5e-27 (above the 1e-30 of D 5.0-6.75, below 1e-25; the floor stop of the lift). Not predicted: I said 1e-30 to 1e-29 for all 14 (a miss for 2 of 7 so far).
- 04:16: D 7.5 M 96 NOT converged: pass 1 reached 6.5e-20 in 2 calls (start 5.1e-12), pass 2 ended at the 14-call limit at |F| 8.9e-25 (last call 1.76e-24), cut about 2.1 per call (lam 1, 13 s per call), no floor: the same slow linear
  cut as macm3's M 128 solves. Delta (hi) 2.773476159484641 moves by under 2e-22 over the last calls. Prediction "no lift fails at the 14-call limit" (98%) is wrong. Rule: this is not 'no decrease', so, as with t5's order for D 4.25 in macm3b, resume
  from the checkpoint (states/lift1231_D7.5000_M96_ckpt.npz) with --it_max=40 once the queue has ended; about 4 calls needed to 1e-25 at this cut.
