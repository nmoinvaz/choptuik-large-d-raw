# Pilot 2: D 4.25 at M 96 with --kc=80 --ks=200 and D 4.0's 11 nodes; written 2026-12-09 20:10 UTC, before the run

t5's control on its machine (4 threads, main's kernel): same options converged, |F| 4.1e-30, 76 s, Delta 3.3982728527670973, change from M 64 -8.2e-11. Pilot 1's failure is reproduced there as is, and with kc/ks alone it still fails (start |F| 2.4e-6).
Code: main d43e1ef53 (Python only; hp/src and Cargo.toml unchanged since b99932915, so the build of 19:57 UTC is the same kernel). tools/lowd_lift.sh edit (ordered): "--no_dtau_timing)" to "--no_dtau_timing $LIFT_ARGS)" (the original kept as tools/lowd_lift.sh.orig); run_pilot2.sh exports LIFT_ARGS. Pilot 1's files moved to out/pilot1_*; claim/D4.25 cleared.

## Predictions
- Converges, final |F| below 1e-25 (t5's 4.1e-30 as a guide), 'failed' absent.
- Delta hi equal to 3.3982728527670973 (pass bar: within 1e-20 of it; the reference gives hi only, so I can check hi to 1 ulp and give lo; t5's lo unknown to me). Change from M 64 (3.3982728528492485): about -8.2e-11, between -8.3e-11 and -8.1e-11.
- Wall for the lift: 60 to 100 s at THREADS 6 (t5: 76 s at 4 threads, the macm3 ran 1.6-2.2x D 4.0's walls at 4 threads earlier; 6 threads against 4 may or may not help). Peak RSS below 1.5 GB.

## Result (written 2026-12-09 20:12 UTC; run 20:10:59 to 20:11:44 UTC, run.log, out/lift_D4.25.jsonl)
PASS. D 4.25 M 96 converged: |F| 4.118408593077665e-30 (t5's 4.1e-30), Delta hi 3.3982728527670973 equal to t5's hi, lo -1.2273168116550826e-16 (t5's lo not given, so the 1e-20 bar is checked on hi only), 160 steps (pass 1 255), re-node 0.02..0.7 (10) -> 0.01..0.7 (11), kc 80 ks 200, tails 7.2e-58 / 3.3e-31, wall 44.7 s, peak RSS 846.5 MB, THREADS 6.
- Change from M 64 (3.3982728528492485 - 5.6445e-17): -8.2151e-11 (predicted -8.1e-11 to -8.3e-11: hit).
- Wall predicted 60 to 100 s: WRONG, 44.7 s (macm3 at 6 threads is faster than D 4.0's recorded host at its M 96, 65.8 s).

## Predictions for the full run (written 2026-12-09 20:12 UTC, before it), LANES 2 THREADS 3, kc 80 ks 200, the 11 nodes, M 96, 128, 160
Scale: pilot 44.7 s against D 4.0's 65.8 s for M 96 gives 0.68. D 4.0's M 128 (135 s) and M 160 (307 s) at 6 threads then give about 92 s and 210 s; at THREADS 3 about 1.5x that: M 96 ~65 s, M 128 ~140 s, M 160 ~320 s (range 0.6x to 2x), about 9 min a D, the six in about 30 min over two lanes.
Change in Delta from the lower M, scaling D 4.0's changes (M 96 to 128: 9e-14, 128 to 160: 2.8e-18) by D 4.25's ratio to D 4.0 and by the M 48 to 64 changes of delta_dd_lowD.csv relative to D 4.25's (4.5: 0.9, 4.75: 0.058, 5.25: 7.8e-4, 5.5: 3.4e-4, 5.75: 5.8e-5):
| D | M 64 to 96 | M 96 to 128 | M 128 to 160 |
| 4.25 | -8.2e-11 (measured) | -4e-15 | -1e-19 |
| 4.5 | -7e-11 | -4e-15 | -1e-19 |
| 4.75 | -5e-12 | -2e-16 | -6e-21 |
| 5.25 | -6e-14 | -3e-18 | -1e-22 |
| 5.5 | -3e-14 | -1e-18 | -5e-23 |
| 5.75 | -5e-15 | -2e-19 | -1e-23 |
These are one-D extrapolations, good to a factor of 10 at best (the rate of the M convergence may change with D); the last three D may end at M 128 or 160 by the 1e-25 rule. Not error bars.
D 4.25's M 96 is already in out/lift_D4.25.jsonl: the lift should log "already in" (after re-noding the M 64 start once) and the script go on to M 128 from the M 96 state.

## Result of the six-D run (written 2026-12-09 22:07 UTC; run 20:12:31 to 22:06:16 UTC, run.log, main.exit rc 0, LANES 2 THREADS 3)
Converged to |F| below 1e-25: M 96 for all six D, M 128 for D 4.5 only. Every M 128 solve of the other five ended at its 14-iteration limit (not "no decrease"): D 4.25 at 6.7e-21 (pass 2; start 2.5e-18), D 4.75 1.1e-10, D 5.25 1.3e-13, D 5.5 7.4e-13, D 5.75 1.5e-16 (pass 2 after pass 1 reached 9.0e-15). D 4.5 M 160 ended at "no decrease along the Newton step", start |F| 3.9 after the M 128 to 160 resample (7681 unknowns, 335 steps, 276 s; D 4.0's resample gave a start that converged): by t5's rule that ends D 4.5's ladder, no retry. No ladder reached M 160 otherwise.

| D | M 96 |F| | M 96 wall s (threads) | change M 64 to 96 | predicted | change M 96 to 128 | predicted | M 128 |F| / its / wall s |
| 4.25 | 4.1e-30 | 44.7 (6) | -8.2151e-11 | -8.2e-11 (after t5's control) | -2.6e-15 (not converged, Newton error about 1e-18, an extrapolation) | -4e-15 | 6.7e-21 / 14 / 574 (pass 2) |
| 4.5 | 4.1e-30 | 86.7 (3) | -5.1083e-12 | -7e-11 | -3.4742e-17 | -4e-15 | 7.2e-31 / 14 / 1797 |
| 4.75 | 1.8e-30 | 107.3 (3) | -4.8401e-14 | -5e-12 | none | -2e-16 | 1.1e-10 / 14 / 659 |
| 5.25 | 2.0e-30 | 130.4 (3) | -1.4397e-15 | -6e-14 | none | -3e-18 | 1.3e-13 / 14 / 2466 |
| 5.5 | 2.6e-30 | 122.7 (3) | +1.0004e-16 | -3e-14 | none | -1e-18 | 7.4e-13 / 14 / 2377 |
| 5.75 | 3.3e-30 | 137.3 (3) | -7.2235e-18 | -5e-15 | none | -2e-19 | 1.5e-16 / 14 / 1241 (pass 2) |
Changes are Delta hi+lo differences from the stored M 64 value (delta_dd_lowD.csv) and the M 96 solve; each M 96 is a Newton fixed point at |F| 1e-30, so the change is the difference of two converged solutions of different M (an M-truncation change, not a Newton error).
- Predictions that failed: every M 64 to 96 change other than D 4.25's (it had been calibrated by t5's control) was too large, by 14x (4.5), 100x (4.75), 40x (5.25), and D 5.5 has the opposite sign; my scaling of D 4.0's changes by the M 48 to 64 step ratios overstated them; the M convergence speeds up with D faster than those ratios say, so the M 64 starts at D 4.75 and above are already within 5e-14 of the M 96 values. M 128 time (predicted 140 s at THREADS 3) was wrong by 4 to 40x: D 4.5 took 14 Newton calls (D 4.0: 2) at about 130 s each. M 96 times (predicted ~65 s, range 0.6-2x = 39-130 s): D 4.5 87 s, D 4.75 107 s, D 5.25 130 s, D 5.5 123 s inside; D 5.75 137 s just above. M 96 peak RSS 790-850 MB; M 128 1.4 GB.
- The 14-iteration stops are slow convergence, not a floor: at D 4.75-5.5 pass 1 at M 128 had |F| 2.8e-10, 7.8e-12, 1.6e-12 at the start and 1.1e-10, 1.3e-13, 7.4e-13 after 14 calls (a fixed 14, the lift's default --it_max). D 4.5 and D 5.75 pass 2 show the same slow cut (D 4.5 converged in the 14th call). The lift takes --it_max (highm_check.py: opts.get("it_max", 14)); a rerun resumes from the _ckpt.npz states in states/. Not run: t5's rule covers only "no decrease".

## Run 2: continue the five M 128 solves with --it_max 40 (predictions written 2026-12-09 22:10 UTC, before the run, t5's order)
Setup: inputs/list2.txt (D, converged M 96 state, M 128 only); the wrapper reads inputs/list.txt, so list.txt is now list2.txt (run 1's list is list_full.txt). Claims of 4.25, 4.75, 5.25, 5.5, 5.75 cleared (rmdir); 4.5 kept. LIFT_ARGS as run 1 plus --it_max=40. LANES 2, THREADS 3, HOURS 5 (no lift starts later), per-lift cap 21600 s.
Resume, read from the code (lowD_dd.solve_point, highm_check.lift): the start (resampled M 96 state, same plan) gives the same fingerprint as in run 1, so each solve resumes from its *_ckpt.npz. A pass whose converged state exists is skipped (D 4.25 and D 5.75 pass 1). The loop restarts at call 1 of at most 40, so each D gets up to 40 more calls on top of the 14 done. It must log "resuming from checkpoint ... (iteration N)"; if it logs "set aside as ..._stale", it restarted from the resample.
Measured cut per call in run 1 (geometric mean of |F| over the last calls, from out/lift_D*.log; the line-search factor lam is often 0.002-0.1, so many calls are nearly stalled):
| D | pass at the stop | |F| at the stop | cut per call | s per call (run 1) | calls to 1e-25 | reached within 40 calls |
| 4.25 | 2 | 6.7e-21 | 1.4 (last 6), 1.56 (last 13) | 41 | 25-34 (1.56 to 1.38) | 50% |
| 4.75 | 1 (tol 1e-14) | 1.1e-10 | 1.0 (last 6), 1.07 (last 13) | 47 | more than 500 (also pass 2 after it) | 2% |
| 5.25 | 1 | 1.3e-13 | 1.03 (last 6) | 176 | about 900 | 2% |
| 5.5 | 1 | 7.4e-13 | 1.1 (last 6), 1.05 (last 13) | 170 | about 400 | 2% |
| 5.75 | 2 | 1.5e-16 | 1.36 (last 6 and 13) | 89 | about 70 | 10%; at 1.36 per call |F| after 40 calls is 6e-22 |
D 4.25 is the only one whose cut would take it below 1e-25 inside the cap; the others I expect to end at it_max 40 above 1e-25 (4.75 near 7e-12 at best, 5.25 and 5.5 near 1e-13 to 1e-14, 5.75 near 6e-22), and then end by rule 4 with no retry. Predicted wall at 40 calls: 4.25 about 30 min (fewer if it converges), 4.75 31 min, 5.25 2.0 h, 5.5 1.9 h, 5.75 1.0 h; two lanes finish in about 3 h. These cuts are noisy (the line search wanders in the weak directions), so each range is wide; the sign of the call count for 4.25 is the one number I would stake, and the 5.75 estimate follows its pass-2 history.

## Run 2, D 4.25 end (2026-12-09 22:44 UTC)
Resumed at iteration 14 (|F| 6.7e-21), 40 calls (1788 s, 45 s per call), ended NOT converged at |F| 2.1e-23 (above 1e-25): by t5's rule 4 D 4.25 ends, no retry. Cut per call: 1.156 (last 20 and 39), 1.136 (last 10); lam 0.5 or 1.0 throughout, with no sign of a floor. My prediction (25-34 calls at 1.4 per call, 50% within 40) was wrong: the cut was 1.16 per call, not 1.4 (the run-1 rate over its last 6 calls was 1.38), so 2.1e-23 needs about 17 further calls to 1e-25 at that rate (not run). Delta M 128 minus M 96: -2.6302e-15 at |F| 2.5e-18, -2.6280e-15 at 6.7e-21, -2.6280e-15 at 2.1e-23 (a Newton-limited extrapolation moving 2e-18 over the last 26 calls, so about 2.6280e-15 to the digits shown).

## Run 3: D 4.25 M 128, --it_max=25, single lift beside the two lanes, THREADS 2 (prediction written 2026-12-09 22:45 UTC, before the start)
Start: checkpoint at |F| 2.1e-23 (resume iteration 40 of run 2). Calls to 1e-25 at the measured cut: ln(2.1e-23/1e-25) = ln 210 = 5.35; at 1.156 per call (last 20 and 39 calls of run 2) that is 37 calls, at 1.136 (last 10) 42, at 1.14-1.16 about 37-41. I said 17 in my last report: that was an arithmetic slip, 17 calls at 1.156 gives only a factor 12. With --it_max=25 I predict the lift ends NOT converged at |F| = 2.1e-23 / 1.156^25 = 5.6e-25 (range 3.5e-25 to 8e-25 for cuts 1.14-1.17), probability of reaching 1e-25 within 25 calls below 5%. A second resume (about 15 more calls) would be needed. Wall: 25 calls at 45-70 s (THREADS 2 beside 6 busy threads) = 19-30 min. Delta(M 128) - Delta(M 96) predicted -2.6280e-15 to five digits (it moved by 2e-18 over the last 26 calls of run 2).

t5's order (2026-12-09 22:46 UTC): let run 3 finish; if it ends NOT converged above 1e-25, resume once more at once with --it_max=25 (run 4, same settings), no asking; report after the run that converges, or after run 4 if neither does.

## Run 3 end and run 4 prediction (2026-12-09 23:20 UTC)
Run 3 (resumed at iteration 40, |F| 2.1e-23): 25 calls, NOT converged, |F| 5.3e-25 (predicted 5.6e-25, range 3.5e-25 to 8e-25: inside), 2084 s (83 s per call beside two busy lanes, predicted 45-70 s: slower), cut per call (2.1e-23/5.3e-25)^(1/25) = 1.159, as in run 2. t5's order: resume once more at once, --it_max=25, same settings (THREADS 2; run_d425_run4.sh).
Run 4 prediction: 5.3e-25 to 1e-25 is a factor 5.3 = ln 1.67; at 1.14-1.16 per call that is 11-13 calls (12 central). The converge test is |F| < 1e-25 with the floor stop (cut by less than 10x while below 1e-25), so the solve ends at call 12-13 with |F| about 8e-26 to 1e-25, converged, probability 75% within 25 calls (the cut has been steady for 54 calls). Wall: the lanes stopped, 45 s per call at THREADS 2 beside nothing else big, 10-12 min. Delta(M 128) - Delta(M 96) -2.6280e-15 to five digits.

## Run 4 end, D 4.25 M 128 CONVERGED (2026-12-09 23:29 UTC)
Resumed at iteration 25 (|F| 5.3e-25): 12 calls (predicted 11-13, central 12), 449 s (37 s per call at THREADS 2 with the lanes stopped; predicted 45 s), |F| 8.1e-26 (below 1e-25, reason: no longer falling at the residual floor, 1.1e-25 -> 9.1e-26, the lift's floor_ratio rule). Cut per call 1.14-1.2, as measured. Total calls 14 + 40 + 25 + 12 = 91 (runs 1-4). Delta(M 128) hi 3.3982728527670947, lo -8.62e-17; Delta(M 128) - Delta(M 96) = -2.628002e-15 (predicted -2.6280e-15), unchanged at the digits shown since |F| 6.7e-21. Change M 64 to 96 -8.2151e-11, so M 96's error was 8.2e-11 (an M-truncation change between converged solutions of the neighbouring M, not an enclosure; M 128 has no M 160 neighbour here, and D 4.5's M 96 to 128 change is -3.47e-17, so M 128's own truncation is below about 1e-16 only if D 4.25 behaves like D 4.5; not shown). State: states/lift1231_D4.2500_M128.npz (and lift1231_p1_D4.2500_M128.npz, pass 1), record out/lift_D4.25.jsonl (last row, tag lift1231).
