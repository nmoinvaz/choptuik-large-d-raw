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
