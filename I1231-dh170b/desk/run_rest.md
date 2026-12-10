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

## Run 1 end (2026-12-10 04:31:44 UTC; 04:05:24 to 04:31:44, LANES 2 THREADS 3)
Converged to |F| below 1e-25 at M 96: D 5.0 (pilot), 6.0, 6.25, 6.5, 6.75, 7.0, 7.25 (7 of 15). Ended at the 14-call limit (not 'no decrease'): D 7.5, 7.559265, 7.75, 7.87793, 8.0, 8.059375, 8.1375, 8.2 (8 of 15).
The call cut slows with D (geometric mean over the last 6 calls of the last pass; lam in the line search shrinks below 0.1 from D 7.88):
| D | |F| at the stop | cut per call (last 6) | calls to 1e-25 at that cut | s per call |
| 7.5 | 1.8e-24 | 2.06 | 4 | 13 |
| 7.559265 | 1.1e-24 | 2.04 | 3 | 12 |
| 7.75 | 9.7e-22 | 1.41 | 27 | 14 |
| 7.87793 | 1.5e-19 | 1.11 | 137 | 14 |
| 8.0 | 4.7e-14 (pass 1 never finished: start 1.1e-12) | 1.03 | 813 | 16 |
| 8.059375 | 6.3e-19 | 1.13 | 124 | 16 |
| 8.1375 | 8.0e-19 | 1.03 | 615 | 16 |
| 8.2 | 8.9e-17 | 1.04 | 590 | 28 |
Wrong in my predictions: all 14 converge (7 of 14 did); wall 60-130 s (7 of 14 inside; D 7.0 154 s and D 7.25 182 s over, the failed ones 180-370 s over the 14 calls); |F| 1e-30 to 1e-29 (D 7.0, 7.25 ended at 5e-27, the stop of the floor rule).

## Run 2: resume the eight from their checkpoints with --it_max=40 (predictions written 2026-12-10 04:32 UTC, before the run), as t5 ordered for D 4.25 in macm3b
Setup: inputs/list.txt = the eight (start m64 files), claims of the eight cleared, LANES 2, THREADS 3, HOURS 4 (no lift starts later), LIFT_ARGS as run 1 plus --it_max=40. Each lift must log "resuming from checkpoint"; if it logs 'stale' it restarted from the resample.
Predictions (the cut measured above, kept for 40 more calls): D 7.5 and 7.559265 converge in 3-6 calls (probability 85%); D 7.75 converges in about 27 calls (60% within 40; the cut is noisy); D 7.87793 ends near 1.5e-19 / 1.11^40 = 2e-21 (not converged, 90%), D 8.059375 near 6e-19 / 1.13^40 = 4e-21 (not converged, 90%); D 8.0, 8.1375, 8.2 barely move (cut 1.03-1.04: 30% in |F|), not converged (97%). Wall: 40 calls at 13-28 s = 9-19 min each, total about 1.2 h over two lanes.
For a D that ends above 1e-25: Delta hi moves by 1e-20 or less over the last calls (D 7.5: 2e-22 per call), so a change M 96 - M 64 below that is known to that Newton error only, an extrapolation, not a converged value; I will quote it with |F|.
