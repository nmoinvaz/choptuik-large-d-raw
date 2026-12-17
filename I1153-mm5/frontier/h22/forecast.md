# Forecast, written before the runs (2026-12-14, 2026-12-14 02:04 UTC)

Basis: t5's forecasts (C: block between 1e-18 (1e-20 to 1e-16), one call to the floor, |dDelta| below 1e-16; F: call 1 max|F| 1e-5 (1e-7 to 1e-3), converged in 4 calls (3 to 6), |dDelta| 1e-4 (1e-6 to 3e-3));
dh610's 3.016 row (3 calls, 3367 s on 10 threads, 1619 tilted steps, F 5.26e-28 at its floor); q's calls (2321 s at 2431 tilted steps with the gamma job on the other 10 threads); cg's converged path from 3.5e-2 (6 calls).
Where mine differs from t5's, the row says why.

## C (D 3.016)

| quantity | forecast | range |
|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | |
| block between the new node and x0 | 1e-18 | 1e-20 to 1e-16 (t5's) |
| node_half time | 2 min | 1 to 8 (a plan of one segment and two residuals) |
| max abs F of the new state | 1e-18 | 1e-20 to 1e-16 |
| calls to converge | 1 | P(1) 0.7, P(2) 0.25 |
| pilot call time | 20 min | 14 to 35 (dh610: 1100 s a call on 10 threads, 1619 tilted steps; the gamma job's 10 threads share the machine) |
| max abs F after call 1 | 5e-28 | 1e-28 to 3e-27 (the floor of the 21-node row was 5.3e-28) |
| \|Delta22 - Delta21\| | 3e-17 | 1e-18 to 1e-14 (t5: below 1e-16) |
| pass (converged and \|dDelta\| <= 1e-14) | P 0.8 | |
| C ends | about 02:35 | 02:20 to 03:05 |

## F (D 3.01090625)

At the 21-node state the block between the new node and x0 is 7.369e-03 (t5's run on his Mac); the horizon series at u0 has a last term of 1.3e-2 there, so the 21-node solution is wrong near the horizon at a relative 1e-2.
That error enters the solve through the horizon block, and the weak direction (smallest pivot 2e-5) carries it into Delta, so I put dDelta above t5's.

| quantity | forecast | range |
|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | |
| block between, to the printed digits | 7.369e-03 | P(same digits) 0.85 (same arm64 build as his, a different libm or thread count could move the last) |
| max abs F of the new state | 7.4e-3 | 7.3e-3 to 1e-2 |
| max abs F after call 1 | 3e-4 | 1e-6 to 1e-2 (t5: 1e-5) |
| calls with lam 1 | P(call 1 at lam 1) 0.5 | |
| calls to converge (|F| below 1e-26) | 5 | 4 to 7 (t5: 4, 3 to 6) |
| P(passes the gate: |F| below 1e-3 after call 3) | 0.75 | |
| P(converges within 8 calls) | 0.7 | |
| Delta22 - Delta21 | 3e-4, sign open | magnitude 1e-6 to 1e-2 (t5: 1e-4 (1e-6 to 3e-3)) |
| P(|dDelta| <= 1e-10, the frontier rows stand) | 0.03 | |
| call time | 39 min | 33 to 48 (q's call 3: 2321 s; one more node and segment, about +4%) |
| F ends | about 05:30 | 04:55 to 06:45 (4 calls to 7) |
| peak memory | 2.9 GB | 2.5 to 3.5 |

## Scored as the runs end

C node_half (02:05 UTC, read from `run_C_nh.out`; exit 0, 43.0 s, 557 MB peak):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| N1, N2, N3 pass, exit 0 | P 0.9 | all pass (N1 and N3 bit for bit; N2 8.168e-16 against 1e-12 x 4.4) | hit |
| block between the new node and x0 | 1e-18 (1e-20 to 1e-16), t5's and mine | 8.168e-16 (fields p m a c: 1.31e-17, 9.19e-17, 8.17e-16, 5.53e-17) | miss, 8x above the range |
| max abs F of the new state | 1e-18 (1e-20 to 1e-16) | 8.168e-16 (it is the block between) | miss, 8x above the range |
| node_half time | 2 min (1 to 8) | 43 s | miss, below the range |

Reading: at D 3.016 the 21-node series misses the horizon at x 0.9875 by 8e-16 in field a, not 1e-18. The pilot's one call still has to remove it; the converged-Delta rule is the test.

C pilot (02:23 UTC, read from `run_C.out`, `C/nh3160h22_D3.0160_M320.json`, `.jsonl` and the chain's Decimal check in `probe_stop.txt`; call 1 ran 02:06:02 to 02:23:15, 1072 s, 1.67 GB peak, rc 0):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| calls to converge | 1 (P 0.7) | 1 (reason tol, F 5.56e-28 below 1e-26) | hit |
| pilot call time | 20 min (14 to 35) | 17.9 min (1072 s, whole run) | hit |
| max abs F after call 1 | 5e-28 (1e-28 to 3e-27) | 5.565e-28 | hit |
| \|Delta22 - Delta21\| | 3e-17 (1e-18 to 1e-14); t5: below 1e-16 | 7.492e-23 | miss, below my range; inside t5's bound |
| pass (converged and \|dDelta\| <= 1e-14) | P 0.8 | pass | hit |
| C ends | about 02:35 (02:20 to 03:05) | 02:23:27 | hit |

Delta22 = 2.1522138118427589401712396995261506220218657180598; Delta21 = 2.1522138118427589401711647786727944500936712308618.
Per-call triple (call 1): max abs F 8.17e-16 to 5.56e-28, max abs dz 8.17e-16, lam 1, dDelta +7.49e-23; pivots 2.6e-5 to 2.5e+1; the Newton step took 1007.6 s.

F node_half (02:24 UTC, read from `run_F_nh.out`; exit 0, 61.0 s, 544 MB peak, plan of the new segment 324 steps):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| N1, N2, N3 pass, exit 0 | P 0.9 | all pass (N1 and N3 bit for bit; N2 8.310e-16 against 1e-12 x 5.262) | hit |
| block between, to the printed digits | 7.369e-03 (P same digits 0.85) | 7.369e-03 (fields p m a c: 4.35e-05, 6.20e-04, 7.37e-03, 5.05e-06) | hit, same digits as t5's run |
| max abs F of the new state | 7.4e-3 (7.3e-3 to 1e-2) | 7.369e-03 (6.269e-29 -> 7.369e-03) | hit |

F pilot, call 1 (03:03 UTC, read from `run_F.out` and `F/nh31090625h22_D3.010906_M320.jsonl`; call 1 ran 02:25:09 to 03:02:13, Newton step 2184.7 s):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 1 | mine 3e-4 (1e-6 to 1e-2); t5's 1e-5 (1e-7 to 1e-3) | 8.991e-08 (from 7.369e-03) | miss for both, below both ranges: the horizon node removed most of it in one full step |
| call 1 at lam 1 | P 0.5 | lam 1, max abs dz 2.71e-01, dDelta -1.25e-06, pivots 2.0e-5 to 1.8e+1 | hit |
| call time | 39 min (33 to 48) | 37.1 min (call), 2184.7 s (step) | hit |
| Delta after call 1 minus Delta21 | mine 3e-4 (1e-6 to 1e-2); t5's 1e-4 (1e-6 to 3e-3) | -1.2524e-06 (Delta 2.0788489948840337524816553659308835905437563125305) | hit at the low edge of both |

Interim, not the answer: the run has not converged. |F1|/|F0|^2 = 1.66e-3, so the step is deep in the quadratic regime (AGENTS.md: a cut of 8e4 is not a floor).

Written at 03:03 UTC, before call 2 ends (about 03:40):

| quantity | forecast | range |
|---|---|---|
| max abs F after call 2 | 1e-16 | 1e-19 to 1e-12 (quadratic: 1.7e-3 x F1^2 = 1.3e-17; the f64 Jacobian error, about 1e-10 of the step, sets the other end) |
| calls to converge (|F| below 1e-26) | 3 | 3 to 4 (my 5, 4 to 7, was before call 1) |
| change of Delta over calls 2 and later | below 1e-10 | 1e-16 to 1e-9 (call 1 moved it 1.25e-6 for a step of 0.27; call 2's step is 9e-8, so about 4e-13) |
| Delta22 - Delta21 at the end | -1.2524e-06 | -1.2527e-6 to -1.2521e-6 |
| F ends | about 04:15 | 04:10 to 04:55 |

## Queue 2 forecasts (written 2026-12-14 03:05 UTC, before R1 starts; F is on call 2)

Basis: F's call 1 (block between 7.369e-03 with the stored horizon tail at u0 1.3e-2: the ratio is 0.57; Delta22 - Delta21 -1.2524e-6, 1e-4 x the tail); t5's tails at u0: 2.1e-3 at D 3.011 and 1.3e-2 at 3.01090625, so about 7e-3 at 3.0109375 (geometric between them: 2.1e-3 x (1.3e-2/2.1e-3)^0.67).
Steps: R1 2366, R2 2013, F 2431; a call took 37.1 min at 2431 steps, so about 36 min at R1 and 31 min at R2.

| quantity | R1 (3.0109375) | R2 (3.011) |
|---|---|---|
| node_half exit 0, N1 to N3 pass | P 0.93 | P 0.93 |
| block between x 0.975 and 0.9875 | 4e-3 (2e-3 to 6e-3) | 1.2e-3 (5e-4 to 2e-3) |
| max abs F after call 1 | 2e-8 (2e-9 to 2e-7) (F: 9e-8 from 7.4e-3) | 3e-9 (3e-10 to 5e-8) |
| calls to converge | 3 (P 0.7; 2 calls P 0.2; 4 or more P 0.1) | 3 (P 0.6; 2 calls P 0.35) |
| Delta22 - Delta21 | -7e-7 (-3e-7 to -1.5e-6); t5's -6e-7 (-2e-7 to -1.5e-6) | -2.1e-7 (-8e-8 to -6e-7); t5's -2e-7 (-5e-8 to -8e-7) |
| call time | 36 min (30 to 45) | 31 min (26 to 40) |
| ends | about 06:10 (05:50 to 06:50) if F ends 04:15 | about 07:50 (07:15 to 08:50) |
| peak memory | 1.7 GB | 1.5 GB |

Both signs negative (as F). The three 22-node shifts against D: F -1.25e-6, R1 -7e-7, R2 -2e-7; they fall by a factor 6 over 9.4e-5 in D.

Walk to D 3.010875 (after R2, about 07:50; it writes its Delta0 into the README first):

| quantity | forecast | range |
|---|---|---|
| |F| at the copy start (state 0) | 2e-2 | 5e-3 to 1e-1 (c: 1.5e-2 to 2.5e-2 at h 3.125e-5 on 21 nodes) |
| passes the gate (|F| below 1e-3 after call 3) | P 0.65 (t5: converges within the gate P 0.6) | q's 21-node path hit |F| 5.6e-3 at call 3 with the residual in the horizon block, which the 22nd node removes |
| calls to converge | 5 | 3 to 8 |
| |Delta - Delta0| | 3e-7 | 5e-8 to 3e-6 (cg: 1.6e-7 at the same h with a 21-node parabola) |
| P(|Delta - Delta0| <= 1e-6 at convergence) | 0.75 | |
| call time | 37 min (30 to 45) | |
| ends | about 11:00 | 09:30 to 13:00 (3 to 8 calls) |

F pilot, call 2 (03:39 UTC; call 2 ran 03:02:13 to 03:38:59, Newton step 2168.5 s):

| quantity | forecast (written 03:03) | actual | verdict |
|---|---|---|---|
| max abs F after call 2 | 1e-16 (1e-19 to 1e-12) | 9.771e-13 | at the top edge of the range, 4 orders above the point |
| call time | 37 min | 36.8 min | hit |
| change of Delta in call 2 | below 1e-10 (1e-16 to 1e-9), point 4e-13 | +6.38e-10 (Delta22 - Delta21 now -1.251736e-6) | inside the range, 3 orders above the point |
| Delta22 - Delta21 at the end | -1.2524e-6 (-1.2527e-6 to -1.2521e-6) | -1.251736e-6 so far | outside my range already (high by 6.4e-10) |

Reading: the contraction per call is 1.22e-5 (call 1) and 1.09e-5 (call 2): linear, not quadratic. |F2|/|F1|^2 = 121 against |F1|/|F0|^2 = 1.7e-3. The f64 Jacobian leaves about 1e-5 of the weak-direction residual (pivots 2.0e-5 to 1.8e+1) in each call; I took call 1's ratio for a quadratic constant, and call 2 shows it was the linear rate.

Revised at 03:39 UTC, before call 3 ends (about 04:16), at 1.1e-5 a call:

| quantity | forecast | range |
|---|---|---|
| max abs F after call 3 | 1e-17 | 3e-18 to 1e-16 |
| max abs F after call 4 | 1e-22 | 3e-23 to 1e-21 |
| max abs F after call 5 | 1e-27 (below tol 1e-26: converged) | 3e-28 to 1e-26; P(converged at call 5) 0.65, call 6 0.3 |
| change of Delta in call 3 | +7e-15 | 1e-15 to 1e-13 (call 2's dz 1.65e-3 gave 6.4e-10; call 3's dz is 1.1e-5 times it) |
| Delta22 - Delta21 at the end | -1.251735e-6 | -1.251737e-6 to -1.251733e-6 |
| F ends | about 05:30 | 05:15 to 06:10 |

Queue 2 (R1, R2) under the same rate: R1 starts at the F |F| 4e-3, so call 1 about 3e-8, then 3e-13, 3e-18, 3e-23, 3e-28: 5 calls (P 0.6; 4 calls P 0.3), about 3 h, ends about 08:35. R2 (block between 1.2e-3): 2.4e-9, 2.6e-14, 3e-19, 3e-24, 3e-28: 4 to 5 calls (P(5) 0.55), about 2.4 h, ends about 11:00. The walk then ends about 14:30 (3 to 8 calls at 37 min).
This supersedes the calls rows of the queue 2 table above (3 calls for each); the Delta22 - Delta21 rows stand, since the call-1 Delta shift is what carries the answer (F: call 1 -1.2524e-6, the later calls +6.4e-10 and less).

## Queue 2 revised forecasts (written 2026-12-14 03:41 UTC, before R1 starts; t5's 03:40 order, --it_max 2)

Rate: 1.1e-5 of |F| per call after the first call (F: 1.22e-5, 1.09e-5); the first call gives about c|F0| with c = 1.7e-3 (F). The last call's dDelta scales with the |F| before it: F's 6.4e-10 followed 9.0e-8, so R1 about 2e-10 (|F1| 3e-8) and R2 about 2e-11 (|F1| 2.4e-9).

| quantity | R1 (3.0109375) | R2 (3.011) |
|---|---|---|
| max abs F after call 1 | 3e-8 (3e-9 to 3e-7) | 2.4e-9 (2e-10 to 3e-8) |
| max abs F after call 2 | 3e-13 (3e-14 to 3e-12) | 3e-14 (3e-15 to 1e-12) |
| last call's dDelta (the Delta's uncertainty) | 2e-10 (5e-11 to 6e-10) | 2e-11 (2e-12 to 2e-10) |
| Delta22 - Delta21 after call 2 | -7e-7 (-3e-7 to -1.5e-6); t5's -6e-7 (-2e-7 to -1.5e-6) | -2.1e-7 (-8e-8 to -6e-7); t5's -2e-7 (-5e-8 to -8e-7) |
| block between | 4e-3 (2e-3 to 6e-3) | 1.2e-3 (5e-4 to 2e-3) |
| run time | 76 min (65 to 95) | 64 min (55 to 80) |
| ends | about 06:45 | about 07:50 |
| max abs F falls at each call | P 0.9 | P 0.9 |

Walk (unchanged rows above): starts about 07:50 (07:25 to 08:30), ends about 11:00 (09:45 to 12:50).
Delta0's own uncertainty from the R rows: the last call's dDelta times the Lagrange weights (about 1e-10 at most), against the bar 1e-6.

F pilot, call 3 (04:16 UTC; call 3 ran 03:38:59 to 04:16:11, Newton step 2195.0 s):

| quantity | forecast (written 03:40) | actual | verdict |
|---|---|---|---|
| max abs F after call 3 | 1e-17 (3e-18 to 1e-16) | 2.94e-20 | miss, 2.5 orders below the point and below the range: the contraction was 3.0e-8, not the 1.1e-5 of calls 1 and 2 |
| change of Delta in call 3 | +7e-15 (1e-15 to 1e-13) | +3.80e-14 | hit |
| call time | 37 min | 37.2 min | hit |

The contraction per call is 1.2e-5, 1.1e-5, 3.0e-8: not a fixed linear rate. The 1.1e-5 reading came from two calls; the third speeds up as |dz| falls (2.7e-1, 1.65e-3, 2.5e-7), as a Newton step with a Jacobian error that scales with the step.

Written 04:16 UTC, before call 4 ends (about 04:53):

| quantity | forecast | range |
|---|---|---|
| max abs F after call 4 | 1e-27 | 6e-29 (the floor of the row's 21-node version) to 1e-23; P(below tol 1e-26, converged at call 4) 0.7 |
| calls to converge | 4 (P 0.7), 5 (P 0.3) | |
| Delta22 - Delta21 at the end | -1.251736078e-6 (the value after call 3; the first line I wrote here, -1.251698e-6, was a slip and is corrected at 04:17, before call 4 ended) | change in call 4 below 1e-17 |
| F ends | about 04:53 | 04:50 to 05:30 |

F pilot, call 4 and the end (04:54 UTC; call 4 ran 04:16:11 to 04:53:33, run ended 04:53:46):

| quantity | forecast (written 04:16) | actual | verdict |
|---|---|---|---|
| max abs F after call 4 | 1e-27 (6e-29 to 1e-23) | 1.23e-27 | hit |
| converged at call 4 | P 0.7 | yes, reason tol, F below 1e-26 | hit |
| Delta22 - Delta21 | -1.251736078e-6 | -1.2517360776e-6 (call 4 changed Delta by 6.6e-22) | hit |
| F ends | about 04:53 (04:50 to 05:30) | 04:53:46 | hit |

Scores for the whole F run (calls 1 to 4): |F| out of call 1 missed below both ranges, call 2 was at the top of the range, call 3 missed below the range, call 4 hit. The call 1 to 3 misses share a cause: the contraction per call (1.2e-5, 1.1e-5, 3.0e-8) is not a fixed rate, and I extrapolated a fixed rate from two calls. Total 8957 s, 4 calls of 2169 to 2204 s each (forecast 37 min a call).
The chain.sh F check line says FAIL because it applies the C rule (|dDelta| of the last call at most 1e-14); F's last call changed Delta by 6.6e-22 and its |F| is 1.23e-27, so F meets its convergence rule (|F| below 1e-26).

R1 node_half (04:55 UTC; 04:54:01 to 04:55:02, 60.9 s): N1, N2 (8.436e-16 against 1e-12 x 5.255), N3 pass; block between the new node and x0 4.325e-03 (forecast 4e-3, 2e-3 to 6e-3: hit; t5's own forecast was not stated for the block). |F| 1.272e-28 -> 4.325e-03.

R1 call 1 (05:33 UTC; call 1 ran 04:55:42 to 05:32:40, Newton step 2180.3 s):

| quantity | forecast (written 03:41) | actual | verdict |
|---|---|---|---|
| max abs F after call 1 | 3e-8 (3e-9 to 3e-7) | 4.62e-8 | hit |
| change of Delta in call 1 | -7e-7 (-3e-7 to -1.5e-6); t5 -6e-7 (-2e-7 to -1.5e-6) | -8.20e-7 | hit, both ranges |
| call time | 38 min (76 min for 2 calls) | 36.3 min | hit |
| max abs F falls | P 0.9 | yes (4.33e-3 -> 4.62e-8) | hit |

Written 05:33 UTC, before call 2 ends (about 06:09): max abs F after call 2 about 5e-13 (the contraction of F's call 2 was 1.09e-5 of the F before it, which gives 5e-13; the range 3e-14 to 3e-12 stands); last call's dDelta about 3e-10 (F's was 6.4e-10 after |F| 9.0e-8, scaled to 4.6e-8 that gives 3.3e-10; range 5e-11 to 6e-10 stands). Delta22 - Delta21 after call 2: -8.2e-7 plus 3.3e-10, so -8.197e-7 (Delta21 2.0793340200047192570406071399217768982717058229291).

R1 end (06:01 UTC; call 2 ran 05:32:40 to 06:00:13, Newton step 1629.1 s; run ended 06:00:13, 3912 s in all; the pilot's rc 1 is the it_max stop, not a failure; json: converged False, reason it_max, 2 calls):

| quantity | forecast (written 03:41, call 2 row revised 05:33) | actual | verdict |
|---|---|---|---|
| max abs F after call 2 | 5e-13 (3e-14 to 3e-12) | 8.70e-14 | hit, 5.7 times below the point; the contraction of call 2 was 1.88e-6, not F's 1.09e-5 |
| last call's dDelta (the Delta's uncertainty) | 3.3e-10 (5e-11 to 6e-10) | +1.866e-10 | hit |
| Delta22 - Delta21 after call 2 | -8.197e-7 (-3e-7 to -1.5e-6); t5's -6e-7 (-2e-7 to -1.5e-6) | -8.19634e-7 | hit, both ranges |
| block between | 4e-3 (2e-3 to 6e-3) | 4.325e-3 | hit (scored at node_half) |
| max abs F falls at each call | P 0.9 | yes (4.33e-3, 4.62e-8, 8.70e-14) | hit |
| call 2 time | 38 min | 27.2 min | miss, 28% under; call 1 took 36.3 min beside the gamma factor (10 threads), call 2 beside its lighter iteration steps; this reading of the cause is not tested |
| run time (2 calls) | 76 min (65 to 95) | 65.2 min | in range, at the lower edge |

Delta22 of R1 after call 2: 2.0793332003707966089465462605249919485190086415076. Its uncertainty: the last call's dDelta, 1.87e-10 (a third call would change it by about that times the contraction 1.9e-6, 4e-16).

R2 node_half (06:01 UTC; 06:00:14 to 06:00:49, 35 s): N1, N2 (8.014e-16 against 1e-12 x 5.241), N3 pass; block between the new node and x0 1.106e-03 (forecast 1.2e-3, 5e-4 to 2e-3: hit). R2's pilot started 06:00:49.
Revised clock from the R1 times (call 2 at 27 min, call 1 at 36): R2 ends about 07:05 (07:00 to 07:20), the walk starts about 07:07 (07:02 to 07:25).

R2 call 1 (06:37 UTC; call 1 ran 06:01:13 to 06:36:41, Newton step 2094.6 s; Delta of state 0 = the 21-node Delta of D 3.011 as stored, 2.0803005936583870839454893927032852556608211009845; Delta after call 1 2.0803002094748819488966980620277925010640505499056):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 1 | 2.4e-9 (2e-10 to 3e-8); first table 3e-9 (3e-10 to 5e-8) | 1.476e-9 | hit, 1.6 times below the point; the call cut |F| by 7.5e5 (1.33e-6 of the block between 1.106e-3) |
| call 1 time | 31 min (26 to 40) | 34.9 min (2094.6 s Newton + 33 s state) | hit |
| Delta22 - Delta21 after call 1 | -2.1e-7 (-8e-8 to -6e-7); t5's -2e-7 (-5e-8 to -8e-7) | -3.84184e-7 | in both ranges, 1.8 times past the point; call 2 will move it by about 1e-11 (|F| 1.5e-9 times the factor of F and R1) |

The three 22-node shifts against D: F -1.2517e-6 (D 3.01090625), R1 -8.196e-7 (3.0109375), R2 about -3.84e-7 (3.011). They fall by a factor 3.3 over 9.4e-5 in D (my forecast had 6). Interim; the final R2 row is scored at its end.

R2 end (07:12 UTC; call 2 ran 06:36:41 to 07:11:44, Newton step 2071.9 s; run 06:00:49 to 07:11:44, 4255 s, it_max stop, 2 calls):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 2 | 3e-14 (3e-15 to 1e-12) | 1.134e-16 | miss, 26 times below the low edge: the contraction of call 2 was 7.7e-8, against 1.9e-6 at R1 and 1.1e-5 at F; the contraction per call is not constant (my rate row used 1.1e-5) |
| last call's dDelta (the Delta's uncertainty) | 2e-11 (2e-12 to 2e-10) | +1.2208e-11 | hit |
| Delta22 - Delta21 after call 2 | -2.1e-7 (-8e-8 to -6e-7); t5's -2e-7 (-5e-8 to -8e-7) | -3.841713e-7 | in both ranges, 1.8 times past the point |
| block between | 1.2e-3 (5e-4 to 2e-3) | 1.106e-3 | hit (scored at node_half) |
| run time (2 calls) | 64 min (55 to 80) | 70.9 min | hit |
| ends | 07:05 (07:00 to 07:20), revised 06:01 | 07:11:44 | hit |

Delta22 of R2 after call 2: 2.0803002094870903081684386516497209865793377161059; its uncertainty 1.22e-11. The three 22-node shifts against D: F -1.25174e-6 (3.01090625), R1 -8.19634e-7 (3.0109375), R2 -3.84171e-7 (3.011).
Lagrange Delta0 for the walk checked by hand (separate Decimal code, prec 60): equal to chain2's to the last digit.

Walk, copy start (07:12 UTC; state 0 at 07:12:25, 41 s after the start): |F| 1.96e-02 (forecast 2e-2, 5e-3 to 1e-1): hit; Delta of state 0 is Delta0 (2.0783643238117464, Delta_lo -2.07e-17); 2431 tilted steps; the walk started 07:11:44, the first pass of the clock row (revised start 07:07, 07:02 to 07:25): hit. Call 1 expected to end about 07:50.

## W2: the walk to D 3.01084375 (written 2026-12-14 07:16 UTC; before the first walk's call 1 ends, so before its Delta is known; the chain starts W2 at once when W1 passes)

Basis: W1's copy start read 1.96e-2 (forecast 2e-2); the parabola error of Delta0 is f'''h^3 times (t(t-1)(t-2)/6 at the target t): W1 (target 3.010875 from 3.011, 3.0109375, 3.01090625) has 4.1e-14 times Delta''', W2 (uniform nodes, t = -1) has 3.1e-14 times Delta''', so about 0.75 of W1's |Delta - Delta0|; Delta''' changes by less than 1% between the two targets (untested).

| quantity | forecast | range |
|---|---|---|
| P(W2 starts) = P(W1 passes its gate and bar) | 0.65 (my W1 forecast was 0.75 for the bar, 0.65 for the gate) | |
| |F| at the copy start (state 0) | 2e-2 | 7e-3 to 6e-2 |
| passes the gate (|F| below 1e-3 after call 3), given W1 passed | 0.85 | |
| calls to converge | 5 | 3 to 8 |
| |Delta - Delta0| at convergence | 0.75 of W1's, about 2e-7 | 3e-8 to 3e-6 |
| P(|Delta - Delta0| at most 1e-6) | 0.8 | |
| call time | 37 min (30 to 45) | 8 threads beside gamma22's 10; the gamma22 run ends about 11:55 and frees its threads |
| W2 starts | within 2 min of W1's end | W1 ends about 10:20 (08:30 to 12:50) |
| W2 ends | about 13:30 | 11:30 to 16:30 |
| Delta0 string | written in the README before the start | by chain3 |

Walk W1 (D 3.010875), call 1 (07:50 UTC; call 1 ran 07:12:25 to 07:49:18, Newton step 2175.8 s, |dz| 4.43; the state read at 07:49:18):

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 1 | no row written | 5.621e-05 (from 1.963e-02, contraction 2.9e-3) | not forecast; F, R1, R2 contracted 1.2e-5, 1.1e-5, 1.3e-6 at call 1, with |dz| 0.27, 0.19, 0.03; the walk's |dz| is 4.43 |
| Delta(call 1) - Delta0 | 3e-7 (5e-8 to 3e-6) at convergence | -7.358054e-6 | interim; 2.5 times past the range. The call-2 shifts of F, R1 and R2 were 5.1e-4, 2.3e-4 and 3.2e-5 of the call-1 shift, and 4e-3 to 8e-3 of the |F| they followed; on those, call 2 moves Delta by about 3e-7 (|F| 5.6e-5 times 5e-3), untested at this |F|. The bar (1e-6) is therefore expected to be missed (P 0.97) |
| call time | 37 min (30 to 45) | 37.0 min (2175.8 s + 37 s state) | hit |

Slopes of the 22-node Delta against D, from the stored Delta strings (the W1 point is the state after call 1):

| D interval | dDelta/dD | second derivative at the midpoint |
|---|---|---|
| 3.011 to 3.0109375 (R2 to R1) | 15.47215 | |
| 3.0109375 to 3.01090625 (R1 to F) | 15.49456 | -478 |
| 3.01090625 to 3.010875 (F to W1) | 15.74495 | -8013 |

The curvature is 17 times larger in the last interval than in the one before, which the parabola through R2, R1 and F cannot follow. Whether this is the Delta(D) curve, or the W1 state after call 1 not yet near its solution, is not separated: call 2 will show.

## W1b: the second start at D 3.010875 (written 2026-12-14 08:10 UTC, before W1 ends, so before W1b starts; t5, hc ~08:00 UTC)

Order: if W1 converges with a miss (|Delta - Delta0| > 1e-6), start at once on W1's 8 threads (chain3 stays stopped), `pilot.py F.npz h22/W1b --tag nh3108750h22b --D 3.010875 --Delta0 <W1's, the same> --prev R1/..._fail.npz --prev2 R2/..._fail.npz`, every other option as W1's. The start is the parabola through F, R1 and R2 for the whole state (`extrapolate_quad`, a = 5/3, b = -1/3, in Decimal and double-double), not a copy of F. Pass (unique): |Delta(W1b) - Delta(W1)| < 1e-10, both converged. Above 1e-8: two solutions, stop and report. Between: report.

Basis (read-only probe before the start, `fb/predprobe.py`, output `fb/predprobe.out`, run 2026-12-14 08:10 UTC): W1's state after call 1 (|F| 5.6e-5, 350 times below the copy start) as the stand-in for the solution. The predictor is 7.5% of the copy start's distance from it in 2-norm (0.67 against 8.9), 11% at the centre (max 0.49 against 4.43), 0.1% to 13% on the nodes and the horizon. If |F| goes with that distance, state 0 is 1.96e-2 x 0.075 = 1.5e-3. The stand-in is not the solution, and the Jacobian is ill-conditioned, so the range is a decade each way. The start's Delta is W1's Delta0 (the parabola of the three Delta values gives the same string as the predictor's last entry).

| row | forecast | range or P |
|---|---|---|
| W1b starts (W1 converged with a miss) | 0.75 | W1 ends in a miss 0.9 x W1 converges 0.85 (it_max 8) |
| |F| at state 0 | 1.5e-3 | 3e-4 to 1e-2; below the copy's 1.96e-2: 0.9; below the gate's 1e-3: 0.4 |
| |F| after call 1 | 4e-6 | 2e-7 to 1e-4 (W1's call 1 cut 350 times) |
| W1b converges within it_max 8, given started | 0.85 | gate (|F| below 1e-3 after call 3) 0.95 |
| calls | 4 | 3 to 6 |
| call time | 37 min | 8 threads, same chart; the walk's gamma22 neighbour ends about 11:55 |
| W1b ends | about 2.5 h after W1 ends | W1 ends 09:30 to 10:20, so W1b 12:00 to 12:50 |
| pass: both converged, |Delta(W1b) - Delta(W1)| < 1e-10 | 0.70 given both converged (0.45 given W1b starts) | the Delta uncertainty at the floor is below 1e-15; a difference above that is a second solution or the Delta not at its floor |
| difference 1e-10 to 1e-8 (report) | 0.12 | |
| difference above 1e-8 (two solutions) | 0.18 | the 17 times jump in Delta''(D) at W1 is the reason this is not lower |
| W1b's Delta - Delta0 | like W1's, within 1e-10 | W1 call 1: -7.358e-6 |
| W1 passes the bar instead (chain3 runs as written) | 0.1 | call 1's -7.4e-6 would have to come back to under 1e-6 |

Chain: `chain4.sh` (pid 51098, started 08:10 UTC), waits for chain2's "queue 2 chain done", reads W1's json through `w1b_tools.py class` (converged, or it_max with |F| below 1e-26; bar 1e-6; Delta0 string checked to 1e-50 against the one written in the script), starts W1b only on "converged-miss", and ends with `W1b check:` from `w1b_tools.py cmp` (unique, report, two-solutions, not-converged). Dry run on a scratch layout with a fake pilot: miss starts it; a pass at 5e-7, the bar edge 1e-6, a gate failure and an it_max with |F| 1e-20 do not; an it_max with |F| 1e-27 counts as converged; a W1 json whose Delta0 differs by 1e-10 stops it; chain2 dead without its done line starts nothing; the cmp classes at 3e-12, 5e-9, 1e-10 (report, not unique), 5e-7 and a not-converged W1b. Mutations: the bar at 1e-5 starts nothing on the 7.4e-6 miss; the unique limit at 1e-6 turns the 5e-9 case into "unique". Both fired. Files: `chain4.sh` sha256 dc9e0129, `w1b_tools.py` sha256 0088a459.

## R1fin: the floor run of R1 (written 2026-12-14 08:15 UTC, before it starts; t5, hc ~08:11 UTC)

Correction (08:16 UTC, before the run started): the first version of this section, written 08:14, read the order as having no `--tol` and forecast the default 1e-28; the order carries `--tol 1e-26`. chain5 had only been waiting (nothing started); it was stopped and restarted with the order's options, and this section was rewritten.

Order: when gamma22 ends, its 10 cores take `pilot.py h22/R1/nh3109375h22_D3.010937_M320_fail.npz h22/R1fin --tag fin3109375h22 --threads 10 --jac f64 --tol 1e-26 --accept 1e-20 --floor_cut 10 --it_max 4`, pilot dd3c394b at nice 10, no --D, no --Delta0. Checks: state 0's |F| equals 8.7e-14 to 2 digits and Delta stays within 1e-10 of 2.0793332003707966. Pass: converged true. dh170 keeps R2.

Basis: R1's own calls (|F| 4.3e-3, 4.6e-8, 8.7e-14 after call 2; Delta22 2.0793332003707966089465462605249919485190086415076), F's late calls (|F| 9.8e-13 to 2.9e-20 to 1.2e-27, contractions 3.0e-8 and 4.2e-8; the call from 9.8e-13 moved Delta by 3.8e-14, 0.039 of |F|; R1's call 2 moved it by 4.0e-3 of its |F|), and the stop rules read in pilot.py: `converged` is |F| below --tol, or the floor rule (|F| below --accept and the last call cut it by less than 10).

| row | forecast | range or P |
|---|---|---|
| starts | when gamma22 ends, about 11:55 | 11:30 to 12:30 (factor line 11:20 forecast, then 5 iterations of about 3 min) |
| state 0 \|F\| | 8.70e-14 | equals 8.7e-14 to 2 digits: 0.95 (threads 8 to 10 change only the f64 sums) |
| state 0 Delta | R1's stored string | exact in the log's 17 digits |
| \|F\| after call 1 | 3e-21 | 3e-22 to 3e-20 (below accept 1e-20: 0.8) |
| \|F\| after call 2 | 1e-27 | 2e-28 to 4e-27; below tol 1e-26: 0.85 |
| Delta after call 1 minus R1's stored Delta | 2e-15 | 3e-16 to 1e-14; within 1e-10 of 2.0793332003707966: 0.97 |
| calls and reason | 2, tol | 2 calls, tol: 0.85; 3 calls: 0.12; other: 0.03 |
| converged true | 0.97 | |
| final \|F\| | 1e-27 | 2e-28 to 4e-27 |
| call time | 2000 s | 1500 to 2500 (10 threads beside W1 or W1b on 8; R1's calls took 2258 and 1653 s, F's 2200 s at 8 threads) |
| wall | 4100 s | 3000 to 5500 |
| peak RSS | 2.9 GB | 2.0 to 3.5 (F: 2.66 GB at 8 threads) |
| ends | about 13:05 | 12:15 to 14:00 |
| pass: converged true, state 0 \|F\| 8.7e-14, Delta within 1e-10 | 0.90 | |

Chain: `chain5.sh` (pid 52500, started 08:16 UTC) waits for the `job rc` line of gamma22's log (or its pid 40059 gone without one, which starts nothing), then runs the command above and logs `R1fin check:` from `r1fin_tools.py check` (state 0 |F|, Delta against 2.0793332003707966 and against R1's stored string in Decimal, converged, reason, final |F|, calls, wall). Dry run with a fake pilot in fresh mktemp directories (no rm, t5's house rule): pass; state 0 |F| 8.8e-14, Delta 1e-10 off (the boundary, not below) and converged false each print FAIL; a gamma job that ends without a job rc starts nothing. If state 0's |F| is not 8.7e-14 I report to t5 at once and let the run go unless |F| is not finite. Files: `chain5.sh`, `r1fin_tools.py` in this folder.

## W1 (D 3.010875), call 2 (read 2026-12-14 08:27 UTC; call 2 ran 07:49:18 to 08:26:10, Newton step 2175.2 s, |dz| 0.486; state 2 read at 08:26:10)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 2 | not forecast | 4.641e-08 (from 5.621e-05, contraction 8.3e-4) | R1 and R2 contracted 1.9e-6 and 1.0e-4 at their call 2 from higher starts; this call is slower, as the walk's call 1 was |
| Delta(call 2) - Delta0 | 3e-7 (5e-8 to 3e-6) at convergence | -4.0959e-10 (Decimal, 60 digits) | interim, 700 times below the forecast; the miss of the call-1 reading, below |
| dDelta of call 2 | about 3e-7 (|F| 5.6e-5 times 5e-3) | +7.3576e-6 | 25 times the forecast; it undoes call 1's -7.3581e-6 to 6 digits (sum -4.1e-10) |
| call time | 37 min | 36.9 min (2175.2 s + 37 s state) | hit |

Reading: call 1's Delta shift of -7.358e-6 was a step of a state 4.4 away from its solution (|dz| 4.43, |F| 2e-2), not a move of Delta(D). The call-2 step returned it, so Delta0, the parabola through R2, R1 and F, is within 4.1e-10 of the walk's Delta at |F| 4.6e-8 (the shift will move with the remaining calls by about |F| times 4e-3 to 7e-3, 2e-10 to 3e-10, as R1's and F's call 2 did). My call-1 reading (bar missed, P 0.97; the 17 times larger curvature of the slope table above) is wrong: the table's last row used the state after call 1, which was not near its solution. The W1b row "W1 ends in a miss, 0.9" is wrong with it: W1 meets the bar (P 0.99), chain3 runs W2 as written, chain4 starts nothing. chain4 stays armed (it logs "W1b not started" with the class).

Forecast for the rest of W1 (written 2026-12-14 08:27 UTC, before call 3 ends at about 09:03):

| row | forecast | range |
|---|---|---|
| max abs F after call 3 | 3e-13 | 5e-14 to 2e-12 (F, R1 contracted 1.1e-5 and 1.9e-6 from 9e-8 and 5e-8) |
| max abs F after call 4 | 2e-20 | 2e-21 to 3e-19 |
| calls to convergence (tol 1e-26) | 5 | 4: 0.15; 5: 0.60; 6: 0.20; more: 0.05 |
| W1 ends | 10:17 | 09:40 to 11:00 |
| Delta - Delta0 at convergence | -3e-10 | -8e-10 to -5e-11; within the bar 1e-6: 0.99 |
| gate (|F| below 1e-3 after call 3) | pass | 0.99 |
| chain2's walk check | yes | 0.97 (converged, bar met, state file present) |
| W2 starts | within 2 min of W1's end | |

## W1 call 3 (read 2026-12-14 09:03 UTC; call 3 ran 08:26:10 to 09:02:37, Newton step 2149.0 s, |dz| 2.19e-3)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 3 | 3e-13 (5e-14 to 2e-12) | 1.582e-12 (contraction 3.4e-5) | inside the range, 5 times above the point |
| Delta(call 3) - Delta0 | -3e-10 (-8e-10 to -5e-11) | -1.1871e-9 | 1.5 times past the range; call 3's dDelta -7.775e-10 is 1.7e-2 of the |F| before it (I used 4e-3 to 7e-3, from R1's and F's call 2, whose |F| was 2 to 3 orders higher in the contraction) |
| call time | 37 min | 36.4 min (2149.0 s + 38 s state) | hit |

Delta after call 4 will move by about 1.6e-12 times 1.7e-2 = 3e-14, so the converged Delta - Delta0 is -1.187e-9, 840 times inside the bar (1e-6). Rest of W1: |F| after call 4 5e-20 (1e-20 to 1e-18; F's call 3 to 4 cut 4.2e-8 from a state of 2.9e-20, its call 2 to 3 cut 3.0e-8 from 9.8e-13), after call 5 1e-27 (3e-28 to 1e-26); 5 calls 0.75, 6 calls 0.2; W1 ends 10:16 (10:14 to 10:55).

## W1 call 4 (read 2026-12-14 09:39 UTC; call 4 ran 09:02:37 to 09:39:06, Newton step 2153.0 s, |dz| 5.9e-9)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| max abs F after call 4 | 5e-20 (1e-20 to 1e-18) | 9.483e-22 (contraction 6.0e-10) | 10 times below the range |
| dDelta of call 4 | 3e-14 | +5.264e-14 | within 2 times |
| Delta(call 4) - Delta0 | -1.187e-9 | -1.1871e-9 (the same to 5 digits) | hit |
| call time | 36.4 min | 36.4 min (2153.0 s + 36 s state) | hit |

Call 5 (ends about 10:15:40): |F| 1e-27 (3e-28 to 1e-26); below tol 1e-26: 0.9; then W1 is converged on reason tol after 5 calls and chain3 starts W2 within 2 min.

## W1 (D 3.010875), final (read 2026-12-14 10:16 UTC; ran 07:11:44 to 10:15:49)

Result: converged true, reason tol, 5 calls, max abs F 6.98e-29, Delta 2.0783643226246705230583835857634622111281856735839, Delta - Delta0 -1.187076e-9 (840 times inside the 1e-6 bar), wall 11044 s, peak RSS 2689.8 MB. chain2's walk check: yes. chain4: converged-pass, W1b not started.

| row | forecast | actual | verdict |
|---|---|---|---|
| state 0 \|F\| | 2e-2 (5e-3 to 1e-1) | 1.963e-2 | hit |
| passes the gate | 0.65 | passed (\|F\| 1.6e-12 after call 3) | yes |
| \|F\| after call 3 | 3e-13 (5e-14 to 2e-12) | 1.582e-12 | inside, 5 times above the point |
| \|F\| after call 4 | 2e-20 (2e-21 to 3e-19) | 9.483e-22 | 2 times below the range |
| \|F\| after call 5 | 1e-27 (3e-28 to 1e-26) | 6.981e-29 | 4 times below the range |
| calls to converge | 5 (0.60) | 5 | hit |
| call time | 37 min | 36.2 min (2175.8, 2175.2, 2149.0, 2153.0, 2152.9 s) | hit |
| W1 ends | 10:17 (09:40 to 11:00) | 10:15:49 | hit |
| Delta - Delta0 | -3e-10 (-8e-10 to -5e-11); first forecast 3e-7 (5e-8 to 3e-6) | -1.187e-9 | outside both ranges: 1.5 times past the second, 250 times below the first |
| within the bar | 0.99 (first: 0.75) | yes | yes |
| chain2's walk check | yes, 0.97 | yes | hit |
| W2 starts within 2 min of W1's end | | 10:15:51, 2 s after chain2's line | hit |
| W1b needed | 0.9 (my premise at 07:50) | not started, W1 passed | wrong |

What the Delta rows show: Delta22(3.010875) - Delta22(F) = -4.846729e-4; the parabola's Delta0 sits 1.187e-9 above it, so the shift against the parabola is 2.4e-6 of the step. The three 22-node steps (call 3: -7.78e-10, call 4: +5.3e-14, call 5: +5.5e-25) shrink with |F| as call 3's did: 0.017 of the |F| before the call.

## W2 (D 3.01084375), state 0 (read 2026-12-14 10:16 UTC; W2 started 10:15:51)

| quantity | forecast | actual |
|---|---|---|
| P(W2 starts) | 0.65 | started (the bar held) |
| \|F\| at the copy start | 2e-2 (7e-3 to 6e-2) | 1.97e-2 (hit) |
| Delta0 | 2.07787918167995999028994509389367581284311153861070 | state 0 Delta 2.0778791816799598, +2.16e-16 |
| first call ends | 10:53 | pending |

Forecast for the rest of W2 (written 10:17 UTC, from W1's readings; the first draft said 10:18): |F| after call 1 5.6e-5 (1e-5 to 3e-4); after call 2 5e-8 (1e-8 to 3e-7); after call 3 1.5e-12 (3e-13 to 1e-11); calls 5 (0.7), 6 (0.2); Delta - Delta0 at convergence 1e-9 (1e-10 to 1e-8; W1's was 1.19e-9 and the parabola's third-difference term is 0.75 of W1's); W2 ends about 13:20 (13:00 to 14:00); within the bar 0.99.

## W2 call 1 (read 2026-12-14 10:54 UTC; call 1 ran 10:16:32 to 10:53:53, Newton step 2203.8 s, |dz| 4.448)

| quantity | forecast (10:17) | actual | verdict |
|---|---|---|---|
| max abs F after call 1 | 5.6e-5 (1e-5 to 3e-4) | 5.666e-5 | hit |
| call time | 36 min | 36.7 min (2203.8 s + 38 s state) | hit |
| Delta(call 1) - Delta0 | not forecast (W1's call 1 read -7.358e-6 and call 2 undid it) | -7.427e-6 | the same shift as W1's, 1.0094 times it; not evidence about Delta(D) until |F| has fallen |

Call 2 (ends about 11:30): |F| 4.6e-8 (1e-8 to 3e-7); Delta - Delta0 -4e-10 (-1e-9 to 0; W1's call 2 read -4.1e-10) with dDelta +7.4e-6.

## W2 call 2 (read 2026-12-14 11:31 UTC; call 2 ran 10:53:53 to 11:30:33, Newton step 2172.5 s, |dz| 0.4929)

| quantity | forecast (10:54) | actual | verdict |
|---|---|---|---|
| max abs F after call 2 | 4.6e-8 (1e-8 to 3e-7) | 4.757e-8 (contraction 8.4e-4; W1's 8.3e-4) | hit |
| dDelta of call 2 | +7.4e-6 | +7.4268e-6 | hit; it undoes call 1's shift (-7.4269e-6) to 1.0e-10 |
| Delta(call 2) - Delta0 | -4e-10 (-1e-9 to 0) | -9.589e-11 | inside the range, 4 times below the point |
| call time | 36 min | 36.2 min (2172.5 s + 28 s state) | hit |

Rest of W2, using W1's ratios (dDelta of call 3 over |F| before it: W1 -1.675e-2): |F| after call 3 1.6e-12 (3e-13 to 1e-11; W1's call 3 cut 3.4e-5 from 4.6e-8); after call 4 1e-21 (1e-22 to 1e-19); after call 5 7e-29 (1e-29 to 1e-27); dDelta of call 3 -8.0e-10 (-5e-10 to -1.3e-9), so Delta - Delta0 at convergence -9e-10 (-6e-10 to -1.3e-9); 5 calls 0.8, 6 calls 0.15. Call 3 ends about 12:07, call 4 about 12:43, call 5 about 13:20 (13:15 to 13:35); W2 passes the bar 0.99; chain3's "W2 walk check:" yes 0.95.

## R1fin, start and state 0 (read 2026-12-14 11:50 UTC; chain5 started it 11:49:39, 18 s after gamma22's rc 0 at 11:49:21; poll 30 s)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| starts | about 11:55 (11:30 to 12:30) | 11:49:39 | 5 min early (gamma22 ended 11:49:21 against my 11:55) |
| state 0 \|F\| | 8.70e-14, P 0.95 | 8.70e-14 | hit, matches R1's stored 8.701e-14 to 2 digits |
| state 0 Delta | within 1e-10 of 2.0793332003707966 | 2.0793332003707965 (+1.12e-16) | hit |
| state 0 seconds | not forecast | 35 s | |

The check order asked for state 0's \|F\| to equal 8.7e-14 to 2 digits and Delta within 1e-10 of 2.0793332003707966: both hold. Call 1 (10 threads, nice 10, beside W2's 8) started 11:50:17; its forecast ends about 12:24; R1fin ends about 12:55 (12:15 to 14:00 stands, call time 2000 s, 1500 to 2500).

## W2 call 3 (read 2026-12-14 12:02 UTC; call 3 ran 11:30:33 to 12:01:45, Newton step 1833.5 s, |dz| 2.69e-3)

| quantity | forecast (11:31) | actual | verdict |
|---|---|---|---|
| max abs F after call 3 | 1.6e-12 (3e-13 to 1e-11) | 1.685e-12 (contraction 3.5e-5; W1's 3.4e-5) | hit, 5% from the point |
| dDelta of call 3 | -8.0e-10 (-5e-10 to -1.3e-9) | -7.9226e-10 (0.01667 of the |F| before it; W1's 0.01675) | hit |
| Delta(call 3) - Delta0 | -9e-10 (-6e-10 to -1.3e-9) | -8.8815e-10 | hit |
| call time | 36 min (2172 s) | 30.6 min (1833.5 s + 39 s state) | 16% faster. My 12:02 reading (gamma22 ended inside the call, so the walk had more of the machine) was wrong: call 4 took 2429 s beside R1fin, see the call 4 section |

Rest of W2: call 4 ends about 12:33 (call time 1850 s, 1700 to 2250); |F| after call 4 1e-21 (1e-22 to 1e-19; W1's was 9.5e-22 from 1.58e-12); after call 5 7e-29 (1e-29 to 1e-27); Delta - Delta0 at convergence -8.9e-10 (-8.8e-10 to -9.0e-10, since call 4 moves Delta by 3e-14); 5 calls 0.9; W2 ends about 13:07 (12:55 to 13:25; the earlier 13:20 used the 36 min call time); W2 passes the bar 0.99; chain3's "W2 walk check:" yes 0.97.

## R1fin call 1 (read 2026-12-14 12:22 UTC; call 1 ran 11:50:17 to 12:22:27, Newton step 1894.7 s, |dz| 1.99e-8)

| quantity | forecast (08:16) | actual | verdict |
|---|---|---|---|
| max abs F after call 1 | 3e-21 (3e-22 to 3e-20) | 1.713e-22 (contraction 2.0e-9) | 1.75 times below the range, 17 times below the point |
| Delta(call 1) - R1's stored Delta | +2e-15 (3e-16 to 1e-14) | +3.434e-15 (Delta 2.0793332003708000) | hit; within 1e-10 of 2.0793332003707966: yes |
| call time | 2000 s (1500 to 2500) | 1894.7 s + 35 s state | hit |

Call 2 (ends about 12:55; it runs because |F| 1.7e-22 is above tol 1e-26): |F| 8e-29 (2e-29 to 1e-27; W1's call 5 left 7.0e-29 and W2's will be near it, so the floor sits at 1e-28 there); below tol 1e-26: 0.99; reason tol, converged true, 2 calls (0.93; 3 calls 0.05); Delta(final) - R1's stored Delta +3.434e-15 (+3.43e-15 to +3.44e-15, since call 2 moves Delta by about 7e-24); wall about 3,900 s (3,800 to 4,300); ends about 12:55 (12:50 to 13:05); pass 0.97. The rows of the 08:16 section for call 2 and the end are replaced by these.

## W2 call 4 (read 2026-12-14 12:43 UTC; call 4 ran 12:01:45 to 12:42:56, Newton step 2429.3 s, |dz| 9.09e-9)

| quantity | forecast (12:02) | actual | verdict |
|---|---|---|---|
| max abs F after call 4 | 1e-21 (1e-22 to 1e-19) | 1.288e-21 (contraction 7.6e-10) | hit |
| dDelta of call 4 | +3e-14 (W1's +5.3e-14) | +5.480e-14 | hit |
| Delta(call 4) - Delta0 | -8.9e-10 (-8.8e-10 to -9.0e-10) | -8.8810e-10 | hit |
| call time | 1850 s (1700 to 2250) | 2429.3 s + 41 s state | miss, 8% above the range: R1fin ran beside it the whole call |

The four W2 call times (2203.8, 2172.5, 1833.5, 2429.3 s) against what ran beside: calls 1 and 2 gamma22's factor step (10 threads); call 3 gamma22's iterations for its first 1128 s, then R1fin; call 4 R1fin. If a call is one unit of work, 1128 s / T(gamma22 iterations) + 726 s / 2429 s = 1 gives T = 1609 s beside the iterations, so gamma22's factor step slowed the walk more than its iterations did, and R1fin slows it more than either (an inference from four call times, not tested).

Call 5 (R1fin ends about 12:55, then the walk has the machine): call time 1900 s (1700 to 2500); |F| after call 5 7e-29 (1e-29 to 1e-27); below tol 1e-26: 0.97; Delta - Delta0 at convergence -8.881e-10 (the call moves Delta by about 4e-25); W2 ends about 13:15 (13:05 to 13:35); within the bar 0.99; chain3's "W2 walk check:" yes 0.97. The 13:07 of the call 3 section is replaced.

## R1fin (floor run of R1), final (read 2026-12-14 12:57 UTC; ran 11:49:39 to 12:54:35)

Result: converged true, reason tol, 2 calls, max abs F 2.504e-27, Delta 2.0793332003708000432091892297413254014433648566662, wall 3896 s, peak RSS 2.624 GB. chain5's check: pass (state 0 |F| 8.7015e-14; Delta within 1e-10 of 2.0793332003707966: yes; Delta - R1's stored Delta +3.4343e-15).

| row | forecast (08:16; revised 12:23 where marked) | actual | verdict |
|---|---|---|---|
| starts | about 11:55 (11:30 to 12:30) | 11:49:39 | hit |
| state 0 \|F\| | 8.70e-14, P 0.95 | 8.701e-14 | hit |
| \|F\| after call 1 | 3e-21 (3e-22 to 3e-20) | 1.713e-22 | 1.75 times below the range |
| \|F\| after call 2 | 1e-27 (2e-28 to 4e-27); below tol 0.85. Revised 12:23: 8e-29 (2e-29 to 1e-27), 0.99 | 2.504e-27 | the 08:16 forecast hit; my 12:23 revision missed, 2.5 times above its range: I carried W1's floor (7e-29) over to R1, whose floor is 2.5e-27 |
| Delta(call 1) - R1's stored Delta | +2e-15 (3e-16 to 1e-14) | +3.434e-15 | hit |
| calls and reason | 2, tol (0.85) | 2, tol | hit |
| converged true | 0.97 | true | hit |
| call time | 2000 s (1500 to 2500) | 1894.7 s and 1880.8 s | hit |
| wall | 4100 s (3000 to 5500) | 3896 s | hit |
| peak RSS | 2.9 GB (2.0 to 3.5) | 2.624 GB | hit |
| ends | about 13:05 (12:15 to 14:00) | 12:54:35 | hit |
| pass | 0.90 | pass | hit |

The floor of the three 22-node solves differs by state: F 1.2e-27 (its last), R1fin 2.5e-27, W1 7.0e-29.

## W3 and the two-lane walk (written 2026-12-14 13:02 UTC, before W3 starts; t5's order of 12:59)

Order: W3 = D 3.0108125 (two steps below W1), copy start from W1's converged state, Delta0 = 6 W1 - 8 F + 3 R1fin, 10 threads, W2's command, flags, gates and checks. Then lanes: point n starts from point n-2 with Delta0 = 6 P(n-2) - 8 P(n-3) + 3 P(n-4); W4 (3.01078125, from W2, 8 threads, when W2 converges), W5 (3.01075, from W3, 10 threads, when W3 converges), and on. A two-step start that fails its gate stops the walk's new starts; report and wait.

Delta0 of W3 (Decimal, 60 digits, lagr_json and the direct formula agree): 2.0773935726874947670931974066802087536046642817724. t5's digits 2.077393572687494767093197 agree (difference 4.07e-25, the digits t5 gave).

Basis for the rows. W1 and W2 are one-step copy starts from converged neighbors: state 0 |F| 1.963e-2 and 1.971e-2; call 1 |F| 5.621e-5 and 5.666e-5, |dz| 4.428 and 4.448, dDelta -7.358e-6 and -7.427e-6 (dDelta/state-0 |F| 3.75e-4 and 3.77e-4); call 2 |F| 4.641e-8 and 4.757e-8 (= 14.7 F1^2 in both); call 3 |F| 1.582e-12 and 1.685e-12 (= 735 and 745 F2^2); call 4 |F| 9.48e-22 and 1.29e-21 (= 0.38 and 0.45 F3^2); the final |F| is a floor that differs by state (7e-29 W1, 1.2e-27 F, 2.5e-27 R1fin). The one-step parabola miss: W1 -1.187e-9, W2 -8.881e-10. The miss of an extrapolation s steps out is proportional to s(s+1)(s+2): 1 for one step, 4 for two.

W3 forecast (rows scored when it ends):

| row | forecast | range |
|---|---|---|
| state 0 \|F\| (two-step copy start) | 4.0e-2 (2 times W2's, linear in the D shift) | 3e-2 to 8e-2 |
| call 1: \|F\| | 1.5e-4 | 6e-5 to 1e-3 |
| call 1: \|dz\|, dDelta | 9, -1.5e-5 (both scale with state 0 \|F\| in W1, W2) | \|dz\| 5 to 18; dDelta -7e-6 to -4e-5 |
| call 2: \|F\| | 3e-7 (14.7 F1^2) | 8e-8 to 8e-7 |
| call 3: \|F\| | 6.6e-11 (740 F2^2) | 1e-11 to 4e-10 |
| call 4: \|F\| | 2e-21 (0.4 F3^2) | 4e-23 to 1e-19 |
| call 5: \|F\| | 1e-28 (the floor) | 2e-29 to 3e-27 |
| calls to tol 1e-26 | 5 (P 0.88); 6 (0.08); 4 (0.01); 7 or more (0.03) | |
| converged true, reason tol | 0.95 | |
| gate (after call 3 \|F\| below 1e-3) | passes, P 0.97 | |
| Delta - Delta0 of the converged state | -3.5e-9 (4 times W2's -8.9e-10, less if the third difference keeps shrinking toward low D) | -1.8e-9 to -8e-9; sign negative 0.92 |
| within the bar 1e-6 | 0.99 | |
| call time (10 threads beside W2 or W4 at 8) | 1900 s | 1500 to 2600 |
| wall | 9,700 s | 8,000 to 13,500 |
| ends | about 15:50 | 15:15 to 17:15 |
| walk check yes | 0.95 | |
| peak RSS | 2.7 GB | 2.4 to 3.2 |

Standing forecast for W4, W5 and each later point (same rows, scored per point): state 0 |F| 4e-2 (3e-2 to 8e-2); call 1 |F| 1.5e-4 (6e-5 to 1e-3); 5 calls to tol (P 0.85); final |F| 1e-28 (2e-29 to 3e-27); Delta - Delta0 equals 4 times the previous point's one-step miss, scored by the previous point's miss (W2's is -8.88e-10, so W4: -3.5e-9, range -1.5e-9 to -8e-9); call time 1900 s (1500 to 2600); gate and walk check pass 0.93 each, falling 0.02 per point below D 3.0108.

W3 started 2026-12-14 13:03:55 UTC (lane B, pid 74436; the pilot's own start line reads 13:02:59). State 0 |F| 3.95e-2 against the forecast 4.0e-2 (3e-2 to 8e-2): hit. Delta0 digits sent to t5 at 13:04. The lane scripts (lane.sh, lane_tools.py) were written at 13:02, before the start; dry-tested: point K's walk check read as pending, yes or no from a mutated probe file (no gives rc 2), tags and D strings of W3 to W5, and the Delta0 of W3 equal to t5's digits.

## W2 call 5 and final (read 2026-12-14 13:18 UTC; W2 ended 13:17:43), scored against the 12:44 forecast

W2: converged true, reason tol, 5 calls, |F| 7.291e-28, Delta 2.0778791807918627200906899693415019601250349757362, Delta - Delta0 -8.881e-10, wall 10,912 s, peak RSS 2.81 GB. chain3's walk check: yes.

| row | forecast | actual | verdict |
|---|---|---|---|
| call 5 time | 1900 s (1700 to 2500) | 2034.9 s | hit |
| \|F\| after call 5 | 7e-29 (1e-29 to 1e-27) | 7.291e-28 | in range, 10 times above the point: the floor of W2 is above W1's 7e-29, like F's and R1fin's |
| below tol 1e-26 | 0.97 | yes | hit |
| Delta - Delta0 | -8.881e-10 | -8.881e-10 (-8.88097e-10) | hit |
| ends | about 13:15 (13:05 to 13:35) | 13:17:43 | hit |
| within the bar, walk check yes | 0.99, 0.97 | yes, yes | hit |

The floor of the five 22-node solves: W1 7.0e-29, W2 7.3e-28, F 1.2e-27, R1fin 2.5e-27 (R1 and R2 unused). W3's call-5 row (1e-28, range 2e-29 to 3e-27) holds, with the point likely high.

## W4 start (lane A, 2026-12-14 13:18 UTC)

Started 13:18:01 from W2's converged npz, 8 threads, Delta0 2.0769074903186603239088230538630168407851785893946 (6 W2 - 8 W1 + 3 F; Lagrange equal to 1e-50), the standing forecast above. State 0 |F| 3.97e-2 against 4e-2 (3e-2 to 8e-2): hit. Delta0 sent to t5 at 13:18.

## W3 call 1 (read 2026-12-14 13:36 UTC; call 1 13:03:40 to 13:36:11) and forecast for call 2 (written 2026-12-14 13:36 UTC, before call 2 ends; call 2 started 13:36:11)

| row | forecast | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 1.5e-4 (6e-5 to 1e-3) | 2.26e-4 | hit |
| call 1 \|dz\| | 9 (5 to 18) | 9.11 | hit |
| call 1 dDelta | -1.5e-5 (-7e-6 to -4e-5) | -3.19e-5 | in range, 2.1 times the point: dDelta/state-0 \|F\| is 8.1e-4 here against 3.75e-4 and 3.77e-4 in W1 and W2, so dDelta grows faster than the state 0 \|F\| (4.3 times W2's for twice the step); my linear scaling was wrong for dDelta |
| call 1 time | 1900 s (1500 to 2600) | 1915.0 s | hit |

Call 2 (W3), from the same ratios (F2 = 14.7 F1^2 in W1 and W2, which gives 7.5e-7 here): |F| 7e-7 (2e-7 to 2.5e-6); dDelta about +3.2e-5 (it undoes call 1: +7.358e-6 against -7.358e-6 in W1, +7.427e-6 against -7.427e-6 in W2), +2.8e-5 to +3.6e-5; |dz| about 1.0 (0.5 to 2; W1 0.4865, W2 0.4929 for |dz| 4.43 at call 1); call time 1900 s (1500 to 2600). Call 3 then 740 F2^2 = 4e-10 (1e-10 to 3e-9), call 4 7e-20 (1e-21 to 1e-18), call 5 at the floor. Calls to tol: 5 (0.85), 6 (0.12), 4 (0.01), 7 or more (0.02). End about 15:45 (15:15 to 16:45). The W4 standing forecast moves: call 1 |F| 2.3e-4 (1e-4 to 6e-4), |dz| 9, dDelta -3e-5 (-1.5e-5 to -6e-5).

## W4 call 1 (read 2026-12-14 14:00 UTC; call 1 13:18:45 to 14:00:07) and forecast for W4 call 2 (written 2026-12-14 14:00 UTC, before call 2 ends; started 14:00:07)

| row | forecast (standing, revised 13:36) | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 2.3e-4 (1e-4 to 6e-4) | 2.28e-4 | hit |
| call 1 \|dz\| | 9 (5 to 18) | 9.15 | hit |
| call 1 dDelta | -3e-5 (-1.5e-5 to -6e-5) | -3.22e-5 | hit |
| call 1 time (8 threads beside W3 at 10) | 1900 s (1500 to 2600) | 2440.6 s | in range, 28% above the point: 8 threads take 1.27 times W3's 10 threads (1915 s) |

W4 call 2: |F| 7.6e-7 (2e-7 to 2.5e-6; 14.7 F1^2 = 7.6e-7), dDelta +3.2e-5 (+2.8e-5 to +3.6e-5), |dz| about 1.0 (0.5 to 2), call time 2400 s (1900 to 2900). W4 ends about 16:30 (16:00 to 17:30), calls to tol 5 (0.85). W3's call 2 (started 13:36:11) is forecast to end about 14:08.

## W3 call 2 (read 2026-12-14 14:09 UTC; call 2 13:36:11 to 14:09:12) and forecast for call 3 (written 2026-12-14 14:09 UTC, before call 3 ends; started 14:09:12)

| row | forecast (13:36) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 7e-7 (2e-7 to 2.5e-6) | 8.261e-7 | hit |
| call 2 dDelta | +3.2e-5 (+2.8e-5 to +3.6e-5) | +3.188e-5 (undoes call 1's -3.187e-5 to 1e-8) | hit |
| call 2 \|dz\| | 1.0 (0.5 to 2) | 2.029 | just above the range: dz2/dz1 is 0.223 here against 0.110 and 0.111 in W1 and W2; my ratio carried over |
| call 2 time | 1900 s (1500 to 2600) | 1943.0 s | hit |

Delta - Delta0 after call 2: +1.0675e-8 (after call 1: -3.1867e-5). Not evidence about Delta(D) yet.

Call 3 (W3): dDelta/|F before| was 1.675e-2 (W1) and 1.665e-2 (W2); here 1.67e-2 times 8.261e-7 gives dDelta -1.38e-8 (-1.2e-8 to -1.6e-8), so Delta - Delta0 after call 3 is -3.1e-9 (-2.4e-9 to -4.2e-9; the 13:02 forecast was -3.5e-9). |F| after call 3: 745 times (8.261e-7)^2 = 5.1e-10 (2e-10 to 1.5e-9). |dz| about 0.010 (0.005 to 0.02; 4.5e-3 and 5.5e-3 of call 2's |dz| in W1 and W2, times 2.03). Gate (|F| below 1e-3 after call 3) passes 0.99. Call time 1950 s (1550 to 2600); ends about 14:42 (14:35 to 14:55). W3's call 4 then 0.4 F3^2 = 1e-19 (2e-21 to 1e-18).

## W4 call 2 (read 2026-12-14 14:41 UTC; call 2 14:00:07 to 14:41:33) and forecast for W4 call 3 (written 2026-12-14 14:41 UTC, before call 3 ends; started 14:41:33)

| row | forecast (14:00) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 7.6e-7 (2e-7 to 2.5e-6) | 8.471e-7 | hit |
| call 2 dDelta | +3.2e-5 (+2.8e-5 to +3.6e-5) | +3.219e-5 | hit |
| call 2 \|dz\| | about 1.0 (0.5 to 2) | 2.056 | just above the range again, as in W3 (2.03); the 13:36 note of the dz2/dz1 ratio (0.22, not 0.11) was available and I did not apply it |
| call 2 time | 2400 s (1900 to 2900) | 2448.6 s | hit |

Delta - Delta0 after call 2: +1.0962e-8 (W3: +1.0675e-8). Not evidence about Delta(D) yet.

Call 3 (W4): dDelta -1.67e-2 times 8.471e-7 = -1.415e-8 (-1.2e-8 to -1.6e-8), so Delta - Delta0 after call 3 is -3.18e-9 (-2.4e-9 to -4.2e-9). |F| 745 times (8.471e-7)^2 = 5.3e-10 (2e-10 to 1.5e-9). |dz| 0.010 (0.005 to 0.02). Call time 2450 s (1900 to 2900); ends about 15:22 (15:10 to 15:40). Gate passes 0.99. W3's call 3 (14:09:12): not ended at 14:41:42 against 14:42 (14:35 to 14:55).

## W3 call 3 (read 2026-12-14 14:42 UTC; call 3 14:09:12 to 14:42:23) and forecast for call 4 (written 2026-12-14 14:42 UTC, before call 4 ends; started 14:42:23)

| row | forecast (14:10) | actual | verdict |
|---|---|---|---|
| call 3 \|F\| | 5.1e-10 (2e-10 to 1.5e-9) | 2.589e-11 | MISS, 7.7 times below the range's bottom, 20 times below the point |
| call 3 dDelta | -1.38e-8 (-1.2e-8 to -1.6e-8) | -1.4227e-8 | hit |
| Delta - Delta0 after call 3 | -3.1e-9 (-2.4e-9 to -4.2e-9) | -3.5521e-9 | hit (the 13:02 point, -3.5e-9, was closer) |
| call 3 \|dz\| | 0.010 (0.005 to 0.02) | 0.01092 | hit |
| call 3 time | 1950 s (1550 to 2600) | 1955.8 s | hit |
| gate (\|F\| below 1e-3 after call 3) | passes 0.99 | passes | hit |

Cause of the |F| miss: W1 and W2 had F2 within 3% of each other (4.64e-8, 4.76e-8), so "F3 = 735 F2^2" and "F3 = 3.5e-5 F2" fit them equally. F3/F2 is 3.40e-5 (W1), 3.54e-5 (W2) and 3.13e-5 (W3, F2 17 times larger): call 3 contracts linearly, with a factor near 3.1e-5 to 3.5e-5, not quadratically. Call 2 does go as F1^2 (F2 of W3 is 17.4 times W2's for an F1 4.0 times larger). I fitted the quadratic form to two points that could not tell it from the linear one.

Call 4 (W3): the two forms give F4 = 0.4 F3^2 = 2.7e-22 and, from W1's and W2's F4/F3 of 6.0e-10 and 7.6e-10, 1.8e-20. Forecast 3e-21 (5e-23 to 3e-20). dDelta 3.3e-2 times F3 (3.33e-2 W1, 3.25e-2 W2) = +8.5e-13 (+6e-13 to +1.1e-12), so Delta - Delta0 after call 4 is -3.5513e-9 (-3.5510e-9 to -3.5517e-9). Call time 1950 s (1550 to 2600); ends about 15:15 (15:05 to 15:30). Then call 5 at the floor (1e-28; 2e-29 to 3e-27; below tol 1e-26: 0.93), W3 ends about 15:50 (15:35 to 16:10) with 5 calls (0.90). Final Delta - Delta0 -3.5513e-9. W4's call-3 |F| forecast (5.3e-10) is withdrawn: the new one is 3.1e-5 times 8.471e-7 = 2.7e-11 (6e-12 to 1e-10); its dDelta and Delta - Delta0 rows stand.

## W3 call 4 (read 2026-12-14 15:16 UTC; call 4 14:42:23 to 15:15:27) and forecast for call 5 (written 2026-12-14 15:16 UTC, before call 5 ends; started 15:15:27)

| row | forecast (14:43) | actual | verdict |
|---|---|---|---|
| call 4 \|F\| | 3e-21 (5e-23 to 3e-20) | 2.849e-18 | MISS, 95 times above the range's top: neither of the two forms I wrote (0.4 F3^2 and 6e-10 F3) held |
| call 4 dDelta | +8.5e-13 (+6e-13 to +1.1e-12) | +1.08e-12 | hit, at the top of the range |
| Delta - Delta0 after call 4 | -3.5513e-9 (-3.5510e-9 to -3.5517e-9) | -3.55097e-9 | just outside the range (by 1e-13) |
| call 4 time | 1950 s (1550 to 2600) | 1946.5 s | hit |
| call 4 \|dz\| | not forecast | 1.19e-6 | |

Better model, fitted to all four walks (F by call, W1, W2, W3 complete through call 4): log10 F(k+1) / log10 F(k) is 1.73, 1.61, 1.78 (W1), 1.72, 1.61, 1.77 (W2) and 1.67, 1.74, 1.66 (W3) for calls 2, 3, 4: order 1.70, spread 1.61 to 1.78. Call 1 is different (2.49 to 2.60). Newton with a float64 Jacobian converges superlinearly of order about 1.7, not quadratically and not linearly; both forms I fitted by hand matched W1 and W2 because their F were close to each other. The W3 call-4 value 2.85e-18 is order 1.66. The forecasts below use it.

W3 call 5: the order-1.7 value of F5 is far below the floor (10^(-17.55 times 1.7) = 1.6e-30), so |F| at the floor: 5e-28 (2e-29 to 3e-27; floors so far 7e-29, 7e-28, 1.2e-27, 2.5e-27); below tol 1e-26: 0.94, so converged true, reason tol, 5 calls (0.92). dDelta of call 5 below 1e-17 (W1's 5.5e-25 for F4 9.5e-22; here F4 is 3000 times larger: 1e-24 to 1e-18). Delta - Delta0 final -3.55097e-9 (-3.5509e-9 to -3.5511e-9), inside the bar by 280 times; W2's miss was -8.88e-10, so the two-step miss is 4.0 times it (forecast 4). Call time 1950 s (1550 to 2600); ends about 15:48 (15:40 to 16:05). Walk check yes 0.94. Peak RSS 2.7 GB (2.4 to 3.2).

W4 (standing rows, updated with the order-1.7 model): call 3 |F| 3.5e-11 (1.6e-11 to 1.7e-10); call 4 |F| 2e-18 (1e-19 to 2e-17); call 5 at the floor (5e-28; 2e-29 to 3e-27); calls to tol 5 (0.90); Delta - Delta0 -3.55e-9 times the third-difference ratio, forecast -3.5e-9 (-3.0e-9 to -4.3e-9; W3's is -3.551e-9 and D(W4) is a step below).

## W4 call 3 (read 2026-12-14 15:23 UTC; call 3 14:41:33 to 15:23:04) and forecast for W4 call 4 (written 2026-12-14 15:23 UTC, before call 4 ends; started 15:23:04)

| row | forecast (14:43 and 15:16) | actual | verdict |
|---|---|---|---|
| call 3 \|F\| | 3.5e-11 (1.6e-11 to 1.7e-10) | 9.81e-12 | MISS below the range (1.6 times under its bottom); order 1.81 against W3's 1.74 for an F2 3% different, so the order of call 3 varies 1.61 to 1.81 across the four walks and F3 varies by a factor 2.6 between W3 and W4 |
| call 3 dDelta | -1.415e-8 (-1.2e-8 to -1.6e-8) | -1.4508e-8 | hit |
| Delta - Delta0 after call 3 | -3.18e-9 (-2.4e-9 to -4.2e-9) | -3.5457e-9 | hit |
| call 3 \|dz\| | 0.010 (0.005 to 0.02) | 0.0098 | hit |
| call 3 time | 2450 s (1900 to 2900) | 2446.8 s | hit |

Call 4 (W4): the order-1.7 model with the observed spread (1.61 to 1.81) gives |F| 1e-19 (1e-20 to 2e-18). dDelta 4e-2 times F3 (W3's call 4: 4.2e-2; W1, W2: 3.3e-2) = +3.9e-13 (+3e-13 to +5e-13); Delta - Delta0 after call 4 -3.5453e-9 (-3.5450e-9 to -3.5456e-9). |dz| 1e-7 (1e-8 to 1e-6). Call time 2450 s (1900 to 2900); ends about 16:04 (15:50 to 16:20). Call 5 at the floor (5e-28; 2e-29 to 3e-27); W4 ends about 16:46 (16:30 to 17:10), 5 calls (0.92), final Delta - Delta0 -3.5453e-9, within 0.2% of W3's -3.5510e-9 (the third difference is constant over this stretch; both miss 4.0 times W2's -8.881e-10: 4.0 and 3.99).

## W3 call 5 and final (read 2026-12-14 15:49 UTC; W3 ended 15:48:45), scored against the 13:02 forecast and later revisions

W3: converged true, reason tol, 5 calls, |F| 5.545e-28, Delta 2.0773935691365198076740294243967275826639884991975, Delta - Delta0 -3.55097e-9, wall 9,945.5 s (13:02:59 to 15:48:45), peak RSS 2.696 GB, walk check yes (lane.sh).

| row | forecast | actual | verdict |
|---|---|---|---|
| call 5 \|F\| | 5e-28 (2e-29 to 3e-27) (15:16) | 5.545e-28 | hit |
| call 5 dDelta | below 1e-17 (1e-24 to 1e-18) | +1.38e-20 | hit |
| call 5 time | 1950 s (1550 to 2600) | 1948.7 s | hit |
| below tol, converged true, reason tol, 5 calls | 0.94, 0.92 | yes | hit |
| Delta - Delta0 final | -3.5510e-9 (-3.5509e-9 to -3.5511e-9) | -3.55097e-9 | hit |
| ends | about 15:48 (15:40 to 16:05) | 15:48:45 | hit |
| walk check yes | 0.94 | yes | hit |
| 13:02 wall | 9,700 s (8,000 to 13,500) | 9,945.5 s | hit |
| 13:02 Delta - Delta0 | -3.5e-9 (-1.8e-9 to -8e-9) | -3.551e-9 | hit (1.5% from the point) |
| 13:02 calls to tol 5 | P 0.88 | 5 | hit |
| 13:02 call 2 \|F\| | 3e-7 (8e-8 to 8e-7) | 8.26e-7 | just above the range |
| 13:02 call 3 \|F\| | 6.6e-11 (1e-11 to 4e-10) | 2.59e-11 | in range |
| 13:02 call 4 \|F\| | 2e-21 (4e-23 to 1e-19) | 2.85e-18 | MISS, 28 times above the range |
| 13:02 peak RSS | 2.7 GB (2.4 to 3.2) | 2.696 GB | hit |

Over the whole W3 run: calls 1 and 5 forecast within range, calls 2, 3 and 4's |F| (from 13:02) off by 2.8 times, 0.4 times and 1400 times from the point; the fix (order 1.7 fitted to four walks, 15:16) hit call 5.

## W5 start (lane B, 2026-12-14 15:49 UTC)

Started 15:48:45 from W3's converged npz, 10 threads, D 3.01075, Delta0 2.0764209363582286544938075489387364483682082100471 (6 W3 - 8 W2 + 3 W1; Lagrange equal to 1e-50). State 0 |F| 3.98e-2 against 4e-2: hit. Sent to t5 at 15:49.

W5 forecast (the order-1.7 model, written before call 1 ends): call 1 |F| 2.3e-4 (1e-4 to 6e-4), |dz| 9 (7 to 12), dDelta -3.2e-5 (-2.5e-5 to -4e-5), time 1950 s (1550 to 2600); call 2 |F| 8e-7 (2e-7 to 2.5e-6), |dz| 2.0 (1.5 to 2.5), dDelta +3.2e-5; call 3 |F| 2e-11 (6e-12 to 6e-11), dDelta -1.45e-8 (-1.2e-8 to -1.6e-8), |dz| 0.010; call 4 |F| 6e-19 (5e-20 to 1e-17), dDelta +1e-12 (3e-13 to 1.2e-12); call 5 at the floor (5e-28; 2e-29 to 3e-27); 5 calls to tol (0.90); Delta - Delta0 -3.55e-9 (-3.0e-9 to -4.2e-9; W3 -3.551e-9, W4 -3.545e-9 after call 3). Ends about 18:33 (18:10 to 19:15). Gate and walk check pass 0.93 each.

## W4 call 4 (read 2026-12-14 16:04 UTC; call 4 15:23:04 to 16:03:48) and forecast for W4 call 5 (written 2026-12-14 16:04 UTC, before call 5 ends; started 16:03:48)

| row | forecast (15:23) | actual | verdict |
|---|---|---|---|
| call 4 \|F\| | 1e-19 (1e-20 to 2e-18) | 5.29e-19 | hit (order 1.67) |
| call 4 dDelta | +3.9e-13 (+3e-13 to +5e-13) | +5.22e-13 | just above the range (5.3e-2 times F3 against my 4e-2) |
| Delta - Delta0 after call 4 | -3.5453e-9 (-3.5450e-9 to -3.5456e-9) | -3.54514e-09 | hit |
| call 4 \|dz\| | 1e-7 (1e-8 to 1e-6) | 8.78e-7 | hit |
| call 4 time | 2450 s (1900 to 2900) | 2403.8 s | hit |

Call 5 (W4): |F| at the floor 5e-28 (2e-29 to 3e-27), dDelta below 1e-17 (1e-24 to 1e-18), 5 calls to tol (0.92), final Delta - Delta0 -3.54514e-09 (within 1e-12 of it), call time 2420 s (1900 to 2900), ends about 16:44 (16:35 to 17:00), walk check yes 0.94; lane A then starts W6 (D 3.01071875, from W4, 8 threads, Delta0 6 W4 - 8 W3 + 3 W2 under the standing forecast: state 0 |F| 4e-2, 5 calls, Delta - Delta0 -3.55e-9).

## W5 call 1 (read 2026-12-14 16:23 UTC; call 1 15:49:24 to 16:23:07) and forecast for W5 call 2 (written 2026-12-14 16:23 UTC, before call 2 ends; started 16:23:07)

| row | forecast (15:49) | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 2.3e-4 (1e-4 to 6e-4) | 2.30e-4 | hit |
| call 1 \|dz\| | 9 (7 to 12) | 9.19 | hit |
| call 1 dDelta | -3.2e-5 (-2.5e-5 to -4e-5) | -3.25e-5 | hit |
| call 1 time | 1950 s (1550 to 2600) | 1984.6 s | hit |

Call 2 (W5): |F| 8.5e-7 (2e-7 to 2.5e-6; W3 8.26e-7, W4 8.47e-7), |dz| 2.05 (1.5 to 2.5), dDelta +3.25e-5 (+3.1e-5 to +3.4e-5), call time 1980 s (1550 to 2600), ends about 16:56 (16:45 to 17:15).

## W4 call 5 and final (read 2026-12-14 16:46 UTC; W4 ended 16:45:14), scored against the 16:04 forecast

W4: converged true, reason tol, 5 calls, |F| 2.460e-28, Delta 2.0769074867735221938937743527469268534806773129591, Delta - Delta0 -3.54514e-9, wall 12,433.1 s (13:18:01 to 16:45:14), peak RSS 2.788 GB, walk check yes.

| row | forecast | actual | verdict |
|---|---|---|---|
| call 5 \|F\| | 5e-28 (2e-29 to 3e-27) | 2.460e-28 | hit |
| call 5 dDelta | below 1e-17 (1e-24 to 1e-18) | +4.0e-21 | hit |
| call 5 time | 2420 s (1900 to 2900) | 2428.1 s | hit |
| Delta - Delta0 final | -3.54514e-9 (within 1e-12 of it) | -3.54514e-9 | hit |
| ends | about 16:44 (16:35 to 17:00) | 16:45:14 | hit |
| converged true, reason tol, 5 calls, walk check yes | 0.92, 0.94 | yes | hit |
| standing wall | about 12,000 s | 12,433 s | hit |

Floors by walk so far: W1 7.0e-29, W2 7.3e-28, W3 5.5e-28, W4 2.5e-28 (with F 1.2e-27 and R1fin 2.5e-27 earlier).

## W6 start (lane A, 2026-12-14 16:46 UTC)

Started 16:45:14 from W4's converged npz, 8 threads, D 3.01071875, Delta0 2.0759339099245628622424806293322463399472608113832 (6 W4 - 8 W3 + 3 W2; Lagrange equal to 1e-50). Standing forecast rows apply (state 0 |F| 4e-2; call 1 |F| 2.3e-4, |dz| 9.2, dDelta -3.2e-5, 2400 s at 8 threads; call 2 |F| 8.5e-7, |dz| 2.05, dDelta +3.2e-5; call 3 |F| 2e-11 (6e-12 to 6e-11); call 4 |F| 6e-19 (5e-20 to 1e-17); call 5 at the floor (5e-28; 2e-29 to 3e-27); 5 calls (0.90); Delta - Delta0 -3.55e-9 (-3.0e-9 to -4.2e-9); ends about 19:10 (5 calls of 2420 s plus 80 s; 18:50 to 19:50)). Sent to t5 at 16:46.

W6 state 0 |F| 4.00e-2 against 4e-2 (3e-2 to 8e-2): hit. (Correction at 16:47 UTC: the W6 end-time clause above first carried a stray draft fragment; it now reads 19:10.)

## W5 call 2 (read 2026-12-14 16:56 UTC; call 2 16:23:07 to 16:56:24) and forecast for W5 call 3 (written 2026-12-14 16:56 UTC, before call 3 ends; started 16:56:24)

| row | forecast (16:23) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 8.5e-7 (2e-7 to 2.5e-6) | 8.69e-7 | hit |
| call 2 \|dz\| | 2.05 (1.5 to 2.5) | 2.08 | hit |
| call 2 dDelta | +3.25e-5 (+3.1e-5 to +3.4e-5) | +3.25e-5 | hit |
| call 2 time | 1980 s (1550 to 2600) | 1961.9 s | hit |

Call 3 (W5): |F| 2.2e-11 (6e-12 to 6e-11; W3 2.59e-11, W4 9.81e-12), dDelta -1.45e-8 (-1.2e-8 to -1.7e-8), |dz| 0.010 (0.005 to 0.02), call time 1960 s (1550 to 2600), ends about 17:29 (17:20 to 17:50).

## W6 call 1 (read 2026-12-14 17:28 UTC; call 1 16:46:01 to 17:28:13) and forecast for W6 call 2 (written 2026-12-14 17:28 UTC, before call 2 ends; started 17:28:13)

| row | forecast (16:46) | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 2.3e-4 (1e-4 to 6e-4) | 2.31e-4 | hit |
| call 1 \|dz\| | 9.2 (7 to 12) | 9.23 | hit |
| call 1 dDelta | -3.2e-5 (-2.5e-5 to -4e-5) | -3.28e-5 | hit |
| call 1 time | 2400 s at 8 threads | 2490.8 s (3.8% over) | hit by W4's range (1900 to 2900) |

Call 2 (W6): |F| 8.6e-7 (2e-7 to 2.5e-6; W3 8.26e-7, W4 8.47e-7, W5 8.69e-7), |dz| 2.07 (1.5 to 2.5), dDelta +3.28e-5 (+3.1e-5 to +3.45e-5), call time 2450 s (1900 to 2900), ends about 18:09 (17:58 to 18:30).

## W5 call 3 (read 2026-12-14 17:30 UTC; call 3 16:56:24 to 17:29:45) and forecast for W5 call 4 (written 2026-12-14 17:30 UTC, before call 4 ends; started 17:29:45)

| row | forecast (16:56) | actual | verdict |
|---|---|---|---|
| call 3 \|F\| | 2.2e-11 (6e-12 to 6e-11) | 6.64e-11 | just above the range (11%); W3 2.59e-11, W4 9.81e-12, W5 6.64e-11: the call-3 \|F\| scatters 7 times across the three walks |
| call 3 dDelta | -1.45e-8 (-1.2e-8 to -1.7e-8) | -1.48e-8 | hit |
| call 3 \|dz\| | 0.010 (0.005 to 0.02) | 1.43e-2 | hit |
| call 3 time | 1960 s (1550 to 2600) | 1962.8 s | hit |

Delta - Delta0 after call 3: -3.54193e-9 (W3 final -3.55097e-9, W4 final -3.54514e-9).

Call 4 (W5): log10 F4 / log10 F3 was 1.657 (W3) and 1.660 (W4), so |F| 1.3e-17 (2e-18 to 1e-16); dDelta +3e-12 (+1.5e-12 to +4.5e-12; W4 5.3e-2 times F3, W3 4.2e-2); |dz| 6e-6 (2e-6 to 2e-5; W4 8.9e-5 times F3); call time 1960 s (1550 to 2600), ends about 18:02 (17:52 to 18:25). Delta - Delta0 after call 4 -3.5389e-9 (-3.538e-9 to -3.540e-9). Call 5 at the floor (5e-28; 2e-29 to 3e-27), 5 calls (0.90), ends about 18:35 (18:25 to 19:00), final Delta - Delta0 -3.5389e-9 (within 3e-12), walk check yes 0.93.

## W5 call 4 (read 2026-12-14 18:04 UTC; call 4 17:29:45 to 18:04:00) and forecast for W5 call 5 (written 2026-12-14 18:04 UTC, before call 5 ends; started 18:04:00)

| row | forecast (17:30) | actual | verdict |
|---|---|---|---|
| call 4 \|F\| | 1.3e-17 (2e-18 to 1e-16) | 1.08e-17 | hit (order 1.66 again: log ratio 1.660) |
| call 4 dDelta | +3e-12 (+1.5e-12 to +4.5e-12) | +2.49e-12 | hit |
| call 4 \|dz\| | 6e-6 (2e-6 to 2e-5) | 1.96e-6 | just below the range (2%); dz/F3 is 3.0e-5 here, 8.9e-5 for W4 |
| call 4 time | 1960 s (1550 to 2600) | 2017.6 s | hit |
| Delta - Delta0 after call 4 | -3.5389e-9 (-3.538e-9 to -3.540e-9) | -3.53944e-09 | see the file's final row |

Call 5 (W5): |F| at the floor 4e-28 (2e-29 to 3e-27), dDelta below 1e-17 (1e-24 to 1e-18), call time 2020 s (1600 to 2600), 5 calls (0.92), final Delta - Delta0 -3.53944e-09 (within 1e-12), ends about 18:38 (18:28 to 19:00), walk check yes 0.93.

W5 Delta - Delta0 after call 4 scored: forecast -3.5389e-9 (-3.538e-9 to -3.540e-9), actual -3.53944e-9: hit. (The table row above says "see the file's final row"; this line is that row. Written 18:05 UTC.)

## W6 call 2 (read 2026-12-14 18:09 UTC; call 2 17:28:13 to 18:09:13) and forecast for W6 call 3 (written 2026-12-14 18:09 UTC, before call 3 ends; started 18:09:13)

| row | forecast (17:28) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 8.6e-7 (2e-7 to 2.5e-6) | 8.91e-7 | hit |
| call 2 \|dz\| | 2.07 (1.5 to 2.5) | 2.11 | hit |
| call 2 dDelta | +3.28e-5 (+3.1e-5 to +3.45e-5) | +3.28e-5 | hit |
| call 2 time | 2450 s (1900 to 2900) | 2417.9 s | hit |

Correction of my own arithmetic (written 2026-12-14 18:09 UTC): the W6 end time of "about 19:10" in the 16:46 entry is wrong. Five calls at about 2,420 s plus the 80 s start take 12,200 s, and W4's wall was 12,433 s. From 16:45:14 that is about 20:10, not 19:10. W6 ends about 20:10 (19:55 to 20:30).

Call 3 (W6): |F| 2.5e-11 (5e-12 to 1.2e-10; wide, since call 3 gave 2.59e-11, 9.81e-12 and 6.64e-11 on the three walks and nothing I know predicts it), dDelta -1.48e-8 (-1.2e-8 to -1.7e-8), |dz| 0.012 (0.005 to 0.02), call time 2430 s (1900 to 2900), ends about 18:50 (18:40 to 19:15).

## W5 call 5 and final (read 2026-12-14 18:38 UTC; W5 ended 18:37:41), scored against the 18:04 forecast

W5: converged true, reason tol, 5 calls, |F| 9.969e-28, Delta 2.0764209328187837291032150787232991022696097912123, Delta - Delta0 -3.53944e-9, wall 10,135.5 s (15:48:45 to 18:37:41), peak RSS 2.722 GB, walk check yes.

| row | forecast | actual | verdict |
|---|---|---|---|
| call 5 \|F\| | 4e-28 (2e-29 to 3e-27) | 9.97e-28 | hit |
| call 5 dDelta | below 1e-17 (1e-24 to 1e-18) | +3.78e-20 | hit |
| call 5 time | 2020 s (1600 to 2600) | 1969.4 s | hit |
| 5 calls, converged true, reason tol | 0.92 | yes | hit |
| final Delta - Delta0 | -3.53944e-9 (within 1e-12) | -3.53944e-9 | hit |
| ends | about 18:38 (18:28 to 19:00) | 18:37:41 | hit |
| walk check yes | 0.93 | yes | hit |
| 15:49 wall | ends about 18:33 (18:10 to 19:15) | 18:37:41, 10,135.5 s | hit |
| 15:49 Delta - Delta0 | -3.55e-9 (-3.0e-9 to -4.2e-9) | -3.539e-9 | hit |

Floors by walk: W1 7.0e-29, W2 7.3e-28, W3 5.5e-28, W4 2.5e-28, W5 1.0e-27.

Delta - Delta0 of the two-step starts: W3 -3.55097e-9, W4 -3.54514e-9, W5 -3.53944e-9. The step is +5.83e-12 and then +5.70e-12, so I forecast W6 -3.5338e-9 (-3.532e-9 to -3.536e-9) and W7 -3.5283e-9 (-3.526e-9 to -3.531e-9). This refines the earlier W6 range of -3.0e-9 to -4.2e-9 (written 2026-12-14 18:38 UTC, before W6's call 3 ends).

## W7 start (lane B, 2026-12-14 18:38 UTC)

Started 18:37:41 from W5's converged npz, 10 threads, D 3.0106875, Delta0 2.0754464101340842464911839235545625337642057411935 (6 W5 - 8 W4 + 3 W3; Lagrange equal). State 0 |F| 4.02e-2 against 4e-2: hit. Sent to t5 at 18:38.

W7 forecast: call 1 |F| 2.3e-4 (1e-4 to 6e-4), |dz| 9.2 (7 to 12), dDelta -3.25e-5 (-2.5e-5 to -4e-5), time 1980 s (1550 to 2600), ends about 19:11; call 2 |F| 8.6e-7 (2e-7 to 2.5e-6), |dz| 2.08 (1.5 to 2.5), dDelta +3.25e-5; call 3 |F| 2.5e-11 (5e-12 to 1.2e-10), dDelta -1.48e-8 (-1.2e-8 to -1.7e-8); call 4 |F| about 10^(1.66 log10 F3) (1e-18 to 1e-16), dDelta +3e-12 (1e-12 to 5e-12); call 5 at the floor (5e-28; 2e-29 to 3e-27); 5 calls (0.90); Delta - Delta0 -3.5283e-9 (-3.526e-9 to -3.531e-9); ends about 21:25 (21:05 to 22:00; five calls of about 1,980 s plus 80 s is about 10,000 s). Gate and walk check pass 0.93 each.

## W6 call 3 (read 2026-12-14 18:50 UTC; call 3 18:09:13 to 18:50:20) and forecast for W6 call 4 (written 2026-12-14 18:50 UTC, before call 4 ends; started 18:50:20)

| row | forecast (18:09) | actual | verdict |
|---|---|---|---|
| call 3 \|F\| | 2.5e-11 (5e-12 to 1.2e-10) | 8.52e-11 | hit (the range was widened because of W3, W4 and W5's scatter; the point was 3.4 times low) |
| call 3 dDelta | -1.48e-8 (-1.2e-8 to -1.7e-8) | -1.51e-8 | hit |
| call 3 \|dz\| | 0.012 (0.005 to 0.02) | 1.54e-2 | hit |
| call 3 time | 2430 s (1900 to 2900) | 2423.5 s | hit |

Delta - Delta0 after call 3: -3.53814e-09 (forecast final -3.5338e-9, -3.532e-9 to -3.536e-9; W5 was -3.54193e-9 after call 3 and -3.53944e-9 final).

Call 4 (W6): |F| 1.9e-17 (3e-18 to 1.5e-16; log ratio 1.66 as on W3, W4 and W5), dDelta +3.4e-12 (+1.7e-12 to +5e-12; 0.04 times F3), |dz| 4e-6 (1.5e-6 to 1.5e-5), call time 2420 s (1900 to 2900), ends about 19:31 (19:20 to 19:55). Call 5 at the floor (5e-28; 2e-29 to 3e-27), W6 ends about 20:11 (19:55 to 20:30), 5 calls (0.90).

W6 Delta - Delta0 after call 4 (added 2026-12-14 18:50 UTC, before call 4 ends): -3.5347e-9 (-3.5344e-9 to -3.5350e-9), that is -3.53814e-9 plus the forecast dDelta; this is 1.0e-12 below the step forecast of -3.5338e-9 and inside its range.

## W7 call 1 (read 2026-12-14 19:12 UTC; call 1 18:38:21 to 19:11:52) and forecast for W7 call 2 (written 2026-12-14 19:12 UTC, before call 2 ends; started 19:11:52)

| row | forecast (18:39) | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 2.3e-4 (1e-4 to 6e-4) | 2.33e-4 | hit |
| call 1 \|dz\| | 9.2 (7 to 12) | 9.28 | hit |
| call 1 dDelta | -3.25e-5 (-2.5e-5 to -4e-5) | -3.31e-5 | hit |
| call 1 time | 1980 s (1550 to 2600) | 1973.7 s | hit |

Call 2 (W7): |F| 8.7e-7 (2e-7 to 2.5e-6), |dz| 2.1 (1.5 to 2.5), dDelta +3.31e-5 (+3.1e-5 to +3.5e-5), call time 1960 s (1550 to 2600), ends about 19:44 (19:35 to 20:05).

## W6 call 4 (read 2026-12-14 19:31 UTC; call 4 18:50:20 to 19:31:37) and forecast for W6 call 5 (written 2026-12-14 19:31 UTC, before call 5 ends; started 19:31:37)

| row | forecast (18:51) | actual | verdict |
|---|---|---|---|
| call 4 \|F\| | 1.9e-17 (3e-18 to 1.5e-16) | 1.83e-17 | hit |
| call 4 dDelta | +3.4e-12 (+1.7e-12 to +5e-12) | +2.95e-12 | hit |
| call 4 \|dz\| | 4e-6 (1.5e-6 to 1.5e-5) | 2.25e-6 | hit |
| call 4 time | 2420 s (1900 to 2900) | 2434.9 s | hit |
| Delta - Delta0 after call 4 | -3.5347e-9 (-3.5344e-9 to -3.5350e-9) | -3.53519e-09 | outside the range |

Call 5 (W6): |F| at the floor 4e-28 (2e-29 to 3e-27), dDelta below 1e-17 (1e-24 to 1e-18), call time 2430 s (1900 to 2900), 5 calls (0.92), final Delta - Delta0 -3.53519e-09 (within 1e-12), ends about 20:12 (20:02 to 20:30), walk check yes 0.93; lane A then starts W8 (D 3.01065625, from W6, 8 threads, Delta0 6 W6 - 8 W5 + 3 W4).

Scoring note (written 2026-12-14 19:32 UTC): the row above is a miss, by 1.9e-13 outside the range. The cause is dDelta, +2.95e-12 against my +3.4e-12 (0.0346 times F3, against the 0.04 I used; W5 0.0375, W4 0.0532), so Delta after call 4 sits 4.9e-13 below the forecast.

The step of Delta - Delta0 between neighbors is +5.83e-12 (W3 to W4), +5.70e-12 (W4 to W5) and, if call 5 changes Delta by under 1e-17 as forecast, +4.25e-12 (W5 to W6). I called it a constant step; the last one is 25% smaller. Revised forecast for W7, written before W7's call 2 ends: step +4.0e-12 (+2.5e-12 to +5.5e-12), so Delta - Delta0 -3.5312e-9 (-3.5297e-9 to -3.5327e-9), replacing the -3.5283e-9 (-3.526e-9 to -3.531e-9) of 18:39, which a step of +5.7e-12 gave.

## W7 call 2 (read 2026-12-14 19:45 UTC; call 2 19:11:52 to 19:45:09) and forecast for W7 call 3 (written 2026-12-14 19:45 UTC, before call 3 ends; started 19:45:09)

| row | forecast (19:12) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 8.7e-7 (2e-7 to 2.5e-6) | 9.13e-7 | hit |
| call 2 \|dz\| | 2.1 (1.5 to 2.5) | 2.14 | hit |
| call 2 dDelta | +3.31e-5 (+3.1e-5 to +3.5e-5) | +3.31e-5 | hit |
| call 2 time | 1960 s (1550 to 2600) | 1960.9 s | hit |

Call 3 (W7): |F| 4e-11 (5e-12 to 1.5e-10; the four walks gave 2.59e-11, 9.81e-12, 6.64e-11 and 8.52e-11, geometric mean 3.7e-11), dDelta -1.5e-8 (-1.2e-8 to -1.7e-8), |dz| 1.4e-2 (0.005 to 0.02), call time 1960 s (1550 to 2600), ends about 20:18 (20:08 to 20:40).

## W6 call 5 and final (read 2026-12-14 20:14 UTC; W6 ended 20:13:46), scored against the 19:32 forecast

W6: converged true, reason tol, 5 calls, |F| 6.882e-28, Delta 2.0759339063893698907666559500282876884807666807894, Delta - Delta0 -3.535193e-9, wall 12,512.2 s (16:45:14 to 20:13:46), peak RSS 2.682 GB, walk check yes (20:13:47).

| row | forecast | actual | verdict |
|---|---|---|---|
| call 5 \|F\| | 4e-28 (2e-29 to 3e-27) | 6.88e-28 | hit |
| call 5 dDelta | below 1e-17 (1e-24 to 1e-18) | +5.19e-20 | hit |
| call 5 time | 2430 s (1900 to 2900) | 2469.5 s | hit |
| 5 calls, converged true, reason tol | 0.92 | yes | hit |
| final Delta - Delta0 | -3.53519e-9 (within 1e-12) | -3.535193e-9 | hit |
| ends | about 20:12 (20:02 to 20:30) | 20:13:46 | hit |
| walk check yes | 0.93 | yes | hit |
| 18:39 final Delta - Delta0 | -3.5338e-9 (-3.532e-9 to -3.536e-9) | -3.535193e-9 | hit (1.4e-12 from the point) |
| 18:09 corrected end | about 20:10 (19:55 to 20:30) | 20:13:46 | hit |
| 16:46 end (as first written) | about 19:10 | 20:13:46 | miss, my arithmetic slip, disclosed at 18:09 |
| 16:46 wall | 12,200 s implied | 12,512 s | hit |

Floors by walk: W1 7.0e-29, W2 7.3e-28, W3 5.5e-28, W4 2.5e-28, W5 1.0e-27, W6 6.9e-28.

Delta - Delta0 of the two-step starts: W3 -3.55097e-9, W4 -3.54514e-9, W5 -3.53944e-9, W6 -3.53519e-9. Steps +5.83e-12, +5.70e-12, +4.25e-12.

## W8 start (lane A, 2026-12-14 20:14 UTC)

Started 20:13:47 from W6's converged npz, 8 threads, D 3.01065625, Delta0 2.0749584361065160934555381286241138731697536939153 (6 W6 - 8 W5 + 3 W4; Lagrange equal). State 0 |F| 4.04e-2 against 4e-2: hit. Sent to t5 at 20:14.

W8 forecast: call 1 |F| 2.3e-4 (1e-4 to 6e-4), |dz| 9.3 (7 to 12), dDelta -3.3e-5 (-2.5e-5 to -4e-5), time 2480 s (1900 to 2900), ends about 20:56; call 2 |F| 8.8e-7 (2e-7 to 2.5e-6), |dz| 2.1 (1.5 to 2.5), dDelta +3.3e-5, time 2440 s; call 3 |F| 4e-11 (5e-12 to 1.5e-10), dDelta -1.5e-8 (-1.2e-8 to -1.7e-8); call 4 |F| from log ratio 1.66 (3e-18 to 1.5e-16), dDelta +0.037 times F3 (0.03 to 0.055); call 5 at the floor (5e-28; 2e-29 to 3e-27); 5 calls (0.90); Delta - Delta0: W7 -3.5312e-9 plus a step of +3.5e-12 (+1.5e-12 to +5.5e-12) gives -3.5277e-9 (-3.5252e-9 to -3.5302e-9). Ends about 23:39 (five calls of about 2,450 s plus 80 s is 12,330 s from 20:13:47; 23:20 to 00:10). Gate and walk check pass 0.93 each.

## W7 call 3 (read 2026-12-14 20:18 UTC; call 3 19:45:09 to 20:18:36) and forecast for W7 call 4 (written 2026-12-14 20:18 UTC, before call 4 ends; started 20:18:36)

| row | forecast (19:45) | actual | verdict |
|---|---|---|---|
| call 3 \|F\| | 4e-11 (5e-12 to 1.5e-10) | 1.70e-11 | hit |
| call 3 dDelta | -1.5e-8 (-1.2e-8 to -1.7e-8) | -1.54e-8 | hit |
| call 3 \|dz\| | 1.4e-2 (0.005 to 0.02) | 8.49e-3 | hit |
| call 3 time | 1960 s (1550 to 2600) | 1971.2 s | hit |

Delta - Delta0 after call 3:  (W5 -3.54193e-9, W6 -3.53814e-9 after call 3).

Call 4 (W7): |F| 1.3e-18 (2e-19 to 1e-17; log ratio 1.66), dDelta +6.3e-13 (+5e-13 to +9.5e-13; 0.037 times F3, range 0.03 to 0.055), |dz| 8e-7 (3e-7 to 3e-6), call time 1970 s (1550 to 2600), ends about 20:51 (20:42 to 21:15), Delta - Delta0 after call 4  (within 3e-13 of it). Call 5 at the floor (5e-28; 2e-29 to 3e-27), W7 ends about 21:25 (21:15 to 21:55), final Delta - Delta0  (within 1e-12; the step forecast of -3.5312e-9, -3.5297e-9 to -3.5327e-9, is the 19:12 statement), 5 calls (0.90), walk check yes 0.93.

## W7 call 4 (read 2026-12-14 20:54 UTC; call 4 20:18:36 to 20:52:48) and forecast for W7 call 5 (written 2026-12-14 20:54 UTC, before call 5 ends; started 20:52:48)

| row | forecast (20:19) | actual | verdict |
|---|---|---|---|
| call 4 \|F\| | 1.3e-18 (2e-19 to 1e-17) | 9.30e-19 | hit |
| call 4 dDelta | +6.3e-13 (+5e-13 to +9.5e-13) | +6.23e-13 | hit |
| call 4 \|dz\| | 8e-7 (3e-7 to 3e-6) | 1.18e-6 | hit |
| call 4 time | 1970 s (1550 to 2600) | 2014.6 s | hit |
| Delta - Delta0 after call 4 | -3.53088e-9 (within 3e-13) | -3.53089e-09 | hit |

Call 5 (W7): |F| at the floor 4e-28 (2e-29 to 3e-27), dDelta below 1e-17 (1e-24 to 1e-18), call time 2000 s (1600 to 2600), 5 calls (0.92), final Delta - Delta0 -3.53089e-09 (within 1e-12), ends about 21:26 (21:16 to 21:50), walk check yes 0.93. The next lane-B start (W9) is the chord start ordered by t5 at 20:5x; its forecast is written before it starts.

## W8 call 1 (read 2026-12-14 20:59 UTC; call 1 20:14:32 to 20:55:27)

| row | forecast (20:14) | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 2.3e-4 (1e-4 to 6e-4) | 2.34e-4 | hit |
| call 1 \|dz\| | 9.3 (7 to 12) | 9.32 | hit |
| call 1 dDelta | -3.3e-5 (-2.5e-5 to -4e-5) | -3.35e-5 | hit |
| call 1 time | 2480 s (1900 to 2900) | 2411.5 s | hit |
| call 1 end | about 20:56 | 20:55:27 | hit |

Call 2 (W8, Newton as before; lane A is the control for the chord order): the forecast written at 20:14 stands: |F| 8.8e-7 (2e-7 to 2.5e-6), |dz| 2.1 (1.5 to 2.5), dDelta +3.3e-5, time 2440 s (1900 to 2900); it started 20:55:27 and ends about 21:36 (21:25 to 21:55).

## Chord order (t5, about 20:50 UTC): checks and setup, written 2026-12-14 21:05 UTC, before W7 ends

Checks, on the pilot of main 6e2e7554 in a new detached worktree `~/Source/choptuik-1153p` (the worktree `choptuik-1153o` at dd3c394b that W7 and W8 run in is untouched), with venv-1274's kernel and driver (the same files W3-W8 ran on):

| check | result |
|---|---|
| `chord_after_check.py --threads 1` | PASS, exit 0, 57 s: M 48, 5 Newton calls without and 2 with chord steps, 20 chord steps from 1.71e-9, Delta equal to 0.0e+00, every step at most halved \|F\| |
| `chord_after_check.py --threads 1 --mutate=guard` | exit 1, 176 s: checks 1, 2 and 3 FAIL (the uphill steps grow \|F\| from 1.0e-11 to 1e-6, Delta off by 6.3e-6) |

Raw outputs: `chord_check_pass.txt`, `chord_check_guard.txt` (copied from the scratchpad). The hp changes between dd3c394b and 6e2e7554 that touch the path W9 runs: pilot.py (chord_after and its flags; the junk options W9 does not use) and driver.py's junk_subspace (not used). The Rust changes (model.rs, lib.rs, Cargo.toml) are not in the venv-1274 kernel that runs, which is unchanged: so W9's pilot logs hp rev 6e2e7554 but its kernel is the one of W3-W8. Every W9 output is stamped with the pilot rev and the flags in its README entry and in the start line of `probe_stop.txt`.

Handover. Old lane B (`lane.sh B 10 4`, pid 74411) is not edited. A hold file `lane_stop.txt` was placed at 21:01:36 UTC, so that old lane B does the walk check of W7 and then logs "STOP file present, W9 not started". `handover_b.sh 74411` then waits for it to exit, checks that its last lane-B line is that one and that `W7/check.txt` says yes, moves the hold to the Trash, and execs `lane_b2.sh B 10 10` (the copy for lane B: pjo_c.sh with the new worktree, `--chord_from 1e-5 --chord_max 30` added to the flags, a stop for lane B only in `lane_stop_B.txt`). The walk check of lane B2 is `chk_rp_b.py`: converged, |F| < 1e-26, |Delta - Delta0| <= 1e-6, and (Delta - Delta0) within 5e-11 of the same quantity of point n-2 (W7 for W9), which is my reading of t5's "within 5e-11 of the trend" (W3-W6: -3.551, -3.545, -3.539, -3.535e-9; W7's is projected -3.5309e-9). Its controls, run on W6 (n = 7, previous W4): true Delta0 yes (diff +9.9e-12); Delta0 + 1e-10 no (diff -9.0e-11); bar 5e-12 no; missing npz no. Dry tests of lane_b2.sh and handover_b.sh in a fresh temp directory: DRY at n = 8 prints W7's own command with the chord flags and Delta0 equal to W7's; both stop files stop it; with W7 not finished it waits; the handover starts the stub only after the right last line, W7's check yes and the hold moved; a failure as last line and a "no" check each leave the hold and start nothing.

## W9 forecast (written 2026-12-14 21:05 UTC, before W9 starts; W7 call 5 has not ended)

W9 = n 10, D 3.010625, from W7 (point 8) as a copy start, Delta0 = 6 W7 - 8 W6 + 3 W5, 10 threads, pilot main 6e2e7554 with `--chord_from 1e-5 --chord_max 30`, otherwise W7's flags.

| quantity | forecast | range |
|---|---|---|
| state 0 \|F\| | 4.0e-2 | 3.5e-2 to 4.6e-2 |
| call 1 \|F\|, dz, dDelta | 2.3e-4, 9.3, -3.3e-5 | \|F\| 1e-4 to 6e-4 |
| call 2 \|F\|, dz, dDelta | 8.7e-7, 2.1, +3.3e-5 | \|F\| 2e-7 to 2.5e-6 |
| chord phase starts after | call 2 (\|F\| < 1e-5 there, lam 1) | not after call 1 (2.3e-4 > 1e-5) |
| chord steps taken | 6 | 4 to 10 |
| chord steps rejected | 0 | 0 to 2 |
| chord_F first step | 1e-10 | 1e-12 to 1e-8 |
| chord_converged (\|F\| < 1e-26) | yes, 0.85 | else it ends at the floor or chord_max |
| Newton calls | 2 | 2 (3 if the chord phase fails) |
| steps_taken in the json | 3 (calls 1 and 2, one chord row) | 3 to 4 |
| point wall time | 4600 s | 4000 to 6000 |
| Delta - Delta0 | -3.525e-9 | -3.522e-9 to -3.528e-9 |
| W9 minus W7 in Delta - Delta0 | +6e-12 | within the 5e-11 bar, 0.95 |
| walk check yes | 0.82 | the main risk is the chord phase not reaching 1e-26 |

Chord rate: the contraction per chord step is (J''/J) times call 2's step, 1.6e-4 by my estimate from call 2's data, so 5 to 6 steps from 8.7e-7 to under 1e-26; a rate of 1e-2 would give 10. Each step is one residual (about 40 s on 10 threads beside lane A) and one solve with the held LU, so 6 steps cost about 5 min against the 33 min of each of Newton calls 3 to 5. The saving against five Newton calls is then about 3 x 2000 s - 300 s = 5700 s.

## W7 call 5 and final (read 2026-12-14 21:26 UTC; call 5 20:52:48 to 21:26:12; walk check 21:26:26)

| row | forecast (20:54) | actual | verdict |
|---|---|---|---|
| call 5 \|F\| | 4e-28 (2e-29 to 3e-27) | 1.10e-28 | hit |
| call 5 dDelta | below 1e-17 (1e-24 to 1e-18) | +7.80e-21 | hit |
| call 5 time | 2000 s (1600 to 2600) | 1963.8 s | hit |
| call 5 end | about 21:26 (21:16 to 21:50) | 21:26:12 | hit |
| calls | 5 (0.92) | 5, reason tol | hit |
| Delta - Delta0 | -3.53089e-9 (within 1e-12) | -3.530888e-9 | hit |
| walk check yes (0.93) | yes | yes | hit |
| W7 forecast of 18:40 (final Delta - Delta0) | -3.5312e-9 (-3.5297e-9 to -3.5327e-9) | -3.530888e-9 | hit |

W7: Delta 2.0754464066031960348348139683668142005570490748508, 5 calls, wall 10,125 s (18:37:41 to 21:26:26 including the walk check; my first draft read 9,448 s, wrong by arithmetic, corrected 21:27), |F| 1.0995e-28. The steps of Delta - Delta0 along the walk are +5.83e-12, +5.70e-12, +4.25e-12, +4.3e-12 (W6 to W7), so the forecast step to W9 of +6e-12 over two points holds (+3e-12 a point).

## Handover and W9 start (2026-12-14 21:26 UTC)

The handover ran as planned. 21:26:26 W7 walk check yes; 21:26:26 old lane B logged "STOP file present, W9 not started" and exited; 21:26:27 handover_b.sh moved the hold to the Trash and started lane_b2.sh; 21:26:28 W9 started (hp rev 6e2e7554, flags as forecast, Delta0 2.0744699869605682701852814461444810023049903764265, which I recomputed from the three jsons with Decimal: the same 50 digits). No lane_stop*.txt exists in the folder after it. W9 was never started on the old pilot. Sent to t5 at 21:27.

## W9 state 0 (read 2026-12-14 21:27 UTC; state 0 at 21:27:08, 40 s after the start)

State 0 |F| 4.05e-2 against 4.0e-2 (3.5e-2 to 4.6e-2): hit. Delta + 2.13e-16 from the stored Delta0 as for W7 and W8 (+2.46e-17 after call 3 for W7; the float rounding of the start). Call 1 of W9 started 21:27:08; the forecast above stands: |F| 2.3e-4 (1e-4 to 6e-4), |dz| 9.3 (7 to 12), dDelta -3.3e-5, time 2000 s (1850 to 2300 on 10 threads beside lane A), ends about 22:01 (21:55 to 22:10); call 2 ends about 22:35; the chord phase after it, about 5 min.

## W8 call 2 (read 2026-12-14 21:37 UTC; call 2 20:55:27 to 21:37:10)

| row | forecast (20:14) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 8.8e-7 (2e-7 to 2.5e-6) | 9.37e-7 | hit |
| call 2 \|dz\| | 2.1 (1.5 to 2.5) | 2.17 | hit |
| call 2 dDelta | +3.3e-5 | +3.35e-5 | hit |
| call 2 time | 2440 s (1900 to 2900) | 2461.0 s | hit |
| call 2 end | about 21:36 (21:25 to 21:55) | 21:37:10 | hit |

Call 3 (W8, old pilot, the control): |F| 4e-11 (5e-12 to 1.5e-10; the forecast of 20:14 stands, W3-W7 scatter 9.8e-12 to 8.5e-11), dDelta -1.5e-8 (-1.2e-8 to -1.7e-8), |dz| 1.0e-2 (5e-3 to 2e-2), time 2440 s (1900 to 2900), ends about 22:18 (22:05 to 22:40). The gap between W8 call 2's |F| (9.37e-7) and W9's (forecast 8.7e-7) is the lane's scatter; W9's chord phase starts from its own call 2.

## W9 call 1 (read 2026-12-14 22:01 UTC; call 1 21:27:08 to 22:01:23)

| row | forecast (21:05) | actual | verdict |
|---|---|---|---|
| call 1 \|F\| | 2.3e-4 (1e-4 to 6e-4) | 2.37e-4 | hit |
| call 1 \|dz\| | 9.3 (7 to 12) | 9.37 | hit |
| call 1 dDelta | -3.3e-5 (-2.5e-5 to -4e-5) | -3.38e-5 | hit |
| call 1 time | 2000 s (1850 to 2300) | 2018.3 s | hit |
| call 1 end | about 22:01 (21:55 to 22:10) | 22:01:23 | hit |

Call 2 (W9, Newton; no chord phase can start after call 1, since 2.37e-4 > 1e-5): the forecast of 21:05 stands: |F| 8.7e-7 (2e-7 to 2.5e-6), |dz| 2.1 (1.5 to 2.5), dDelta +3.3e-5, time 2000 s (1850 to 2300), ends about 22:35 (22:28 to 22:45). The next log line after "state 2" must be "chord steps after call 2: N taken, M rejected": N 6 (4 to 10), M 0 (0 to 2). Its |F| series first step 1e-10 (1e-12 to 1e-8).

## W8 call 3 (read 2026-12-14 22:19 UTC; call 3 21:37:10 to 22:18:56) and forecast for W8 call 4 (written 22:19 UTC, before call 4 ends; started 22:18:56)

| row | forecast (21:37) | actual | verdict |
|---|---|---|---|
| call 3 \|F\| | 4e-11 (5e-12 to 1.5e-10) | 1.40e-10 | hit, at the top of the range |
| call 3 dDelta | -1.5e-8 (-1.2e-8 to -1.7e-8) | -1.568e-8 | hit |
| call 3 \|dz\| | 1.0e-2 (5e-3 to 2e-2) | 2.20e-2 | miss: 10% above the range |
| call 3 time | 2440 s (1900 to 2900) | 2461.5 s | hit |
| call 3 end | about 22:18 (22:05 to 22:40) | 22:18:56 | hit |

Delta - Delta0 after call 3: -3.532398e-9 (from the jsonl's Delta_str, Decimal at 60 digits; W7 after call 3 -3.53151e-9). W8's call-3 |F| is the highest of the five walks that have a call 3 (W3 to W7 gave 2.6e-11, 9.8e-12, 6.6e-11, 8.5e-11, 1.7e-11): it scatters over a decade, and the dz is 2.6 times W7's while F is 8 times. Calls 4 and 5 follow from it by the log-ratio rule.

Call 4 (W8): |F| 4e-17 (1.5e-17 to 1.5e-16; F4 = F3 to the power 1.65 to 1.70 times the walks' prefactor, W7 gave 1.673), dDelta +5.2e-12 (0.037 times F3; +4.5e-12 to +7.5e-12), |dz| 9e-6 (3e-6 to 2.5e-5; 6.9e4 times F3 from W7), time 2450 s (1900 to 2900), ends about 22:59 (22:50 to 23:25), Delta - Delta0 after call 4 -3.52720e-9 (-3.5257e-9 to -3.5287e-9). Call 5 at the floor (5e-28; 2e-29 to 3e-27), 5 calls (0.90), final Delta - Delta0 -3.5272e-9 (within 1.5e-12; the 20:14 forecast was -3.5277e-9, -3.5252e-9 to -3.5302e-9, so this one sits in it), W8 ends about 23:41 (23:25 to 00:10).

## W9 call 2 and the first chord phase (read 2026-12-14 22:37 UTC; call 2 22:01:23 to 22:34:59, chord phase 22:34:59 to 22:35:56)

| row | forecast (21:05 / 22:01) | actual | verdict |
|---|---|---|---|
| call 2 \|F\| | 8.7e-7 (2e-7 to 2.5e-6) | 9.60e-7 | hit |
| call 2 \|dz\| | 2.1 (1.5 to 2.5) | 2.20 | hit |
| call 2 dDelta | +3.3e-5 | +3.38e-5 | hit |
| call 2 time | 2000 s (1850 to 2300) | 1979.1 s | hit |
| call 2 end | about 22:35 (22:28 to 22:45) | 22:34:59 | hit |
| chord phase starts after call 2 | yes | yes | hit |
| chord steps taken | 6 (4 to 10) | 1 | MISS |
| chord steps rejected | 0 (0 to 2) | 1 | hit |
| chord_F of the first step | 1e-10 (1e-12 to 1e-8) | 1.15e-7 | MISS by 3 orders |
| chord_converged | yes (0.85) | no | MISS |
| Newton calls | 2 | 3 or more (the chord phase left \|F\| at 1.15e-7) | MISS |

What the chord phase did (log 22:35:37 and 22:35:56): step 0 took max|F| from 9.60e-7 to 1.15e-7 (ratio 0.12, taken); step 1 took it from 1.15e-7 to 6.71e-8 (ratio 0.58, above the halving bar of 0.5, rejected); the phase ended with 1 taken, 1 rejected, and the state of step 0. A chord step costs about 19 s here (a residual, one solve with the held LU); the phase took 57 s from state 2 (22:34:59) to its end (22:35:56), the first step 38 s with the phase's own set-up. The row holds chords 1, chord_rejected 1, chord_F [1.155e-7], chord_converged false, dz 2.38e-2, Delta - Delta0 -3.5214e-9 (after call 2 it was +1.2453e-8, so the chord step moved Delta by -1.597e-8, the size of a Newton call 3's dDelta in W7 and W8).

Why the forecast was wrong: I took the chord contraction as (J''/J) times call 2's step with 1.6e-4 for it, but that number belongs to a call whose step is small (about 3e-3). The chord uses the LU of the state that call 2's step of |dz| 2.2 started from, so its contraction is c times 2.2 with c about 0.055 (from 0.12 = c times 2.2), and the step after that is worse (0.58). My range for the rate, 1e-4 to 1e-2, did not hold the data. The toy check's chord ratios (0.07 to 0.27) were in fact the same size and I did not use them. The chord phase after call 2 saves nothing: it replaces no Newton call. It was not harmful: it cut |F| by 8 for 37 s, which the next Newton call gets for free.

Forecast for the rest of W9 (written 2026-12-14 22:38 UTC, before the Newton call that started 22:36:33 ends; the log numbers it "call 4", it is the third Newton call):
- Newton call: |F| 6e-13 (5e-14 to 3e-12; F^1.6 to F^1.8 from 1.15e-7), |dz| 3e-3 (5e-4 to 1e-2), dDelta -2.7e-12 (-1e-11 to +3e-12; W9 is already at Delta - Delta0 -3.5214e-9, the final should be -3.5240e-9), time 2000 s (1850 to 2300), ends about 23:10 (23:05 to 23:20).
- The chord phase after it (F < 1e-5, lam 1): contraction c times that call's |dz|: 1.6e-4 (1e-5 to 1e-3), so 4 steps taken (3 to 7) from 6e-13 to under 1e-26, 0 rejected (0 to 1), chord_converged yes (0.75); the phase takes about 38 s + 3 x 19 s = 95 s, plus 37 s for the final state. If a step is rejected there, the next Newton call goes to the floor in one call (probable), which adds 2000 s.
- W9 ends about 23:13 (23:08 to 23:25 if the chord phase converges; about 23:50 if it does not), wall about 6,400 s (5,900 to 7,500) against W7's 10,125 s: a saving of 3,700 s, not the 5,700 s forecast at 21:05.
- Final Delta - Delta0 -3.5240e-9 (-3.5225e-9 to -3.5255e-9), walk check yes (bar: within 5e-11 of W7's -3.5309e-9, diff +6.9e-12) 0.8.

## t5's reply on the chord phase (received 2026-12-14 22:39 UTC)

Order: (a), leave the settings as they are. t5's reading: the chord contracts by about C |z - z_LU|; after call 2 that distance is the 2.2 step itself. The ratios grew (0.12, then 0.58), so a looser bar would buy slower steps that may turn, and the 0.5 test is shared with lowD_highM's chord. The phase still paid (8x for 57 s, and call 3 starts lower). "3 Newton calls instead of 5 is the expected pattern from here." Report W9's end with the call count, the chord steps and the wall time.

No flag or code change on my side. Lane B2 goes on with `--chord_from 1e-5 --chord_max 30` through W11.

## W8 call 4 (read 2026-12-14 23:00 UTC; call 4 22:18:56 to 23:00:01)

| row | forecast (22:19) | actual | verdict |
|---|---|---|---|
| call 4 \|F\| | 4e-17 (1.5e-17 to 1.5e-16) | 4.53e-17 | hit |
| call 4 dDelta | +5.2e-12 (+4.5e-12 to +7.5e-12) | +4.76e-12 | hit |
| call 4 \|dz\| | 9e-6 (3e-6 to 2.5e-5) | 3.37e-6 | hit, at the low end |
| call 4 time | 2450 s (1900 to 2900) | 2421.5 s | hit |
| call 4 end | about 22:59 (22:50 to 23:25) | 23:00:01 | hit |
| Delta - Delta0 after call 4 | -3.52720e-9 (-3.5257e-9 to -3.5287e-9) | -3.527637e-9 | hit (4.4e-13 off) |

log F4 / log F3 = 1.667 (W7 gave 1.673); dDelta / F3 = 0.0340 (range 0.0346 to 0.0532 before: just below it); |dz| / F3 = 2.4e4 (forecast 6.9e4 from W7: low by 2.9). Call 5 started 23:00:01 (the last Newton call of the old pilot on W8).

Forecast for W8 call 5 (written 2026-12-14 23:00 UTC, before it ends):
- |F| at the floor 5e-28 (2e-29 to 3e-27), 1 to 3 e-28 most likely (W7: 1.10e-28); dDelta +1.6e-18 (0.034 times F4; +5e-19 to +4e-18), |dz| 1e-12 (2e-13 to 5e-12; 2.4e4 times F4, 1e-12), time 2420 s (1900 to 2900), ends about 23:41 (23:30 to 00:10).
- Reason tol (F < 1e-26), 5 calls total (0.92), final Delta - Delta0 -3.527637e-9 (within 5e-15), walk check yes (diff to W6 -3.535193e-9: +7.56e-12 against the bar 5e-11) 0.93.

## W9 Newton call 3 (log "call 4"; read 2026-12-14 23:10 UTC; 22:36:33 to 23:10:05) and the chord forecast (composed 23:10 from my 23:10:32 read, which had the state 4 line and no chord line; saved to this file at 23:11:00, after chord 0 had printed at 23:10:41, so the first-step row below is disclosed, not a clean forecast: chord 0 was 5.39e-11 -> 6.10e-14, ratio 1.13e-3, inside the range I wrote, and I did not read it before writing)

| row | forecast (22:38) | actual | verdict |
|---|---|---|---|
| \|F\| | 6e-13 (5e-14 to 3e-12) | 5.39e-11 | MISS by 1.7 orders above the range |
| \|dz\| | 3e-3 (5e-4 to 1e-2) | 9.19e-3 | hit, at the top (3x the point) |
| dDelta | -2.7e-12 (-1e-11 to +3e-12) | -5.42e-12 | hit |
| time | 2000 s (1850 to 2300) | 1974.7 s | hit |
| end | about 23:10 (23:05 to 23:20) | 23:10:05 | hit |
| Delta - Delta0 now | final -3.5240e-9 (-3.5225e-9 to -3.5255e-9) | -3.526826e-9 | outside the range by 1.3e-12 (but the final is still to move by the chord phase, probably 1e-12 to 5e-12) |

The |F| miss: I used F1 = F0^1.66 (the exponent from W3 to W8's calls 3 to 5, where the step is small). With the start at 1.15e-7 the log ratio is 1.479. The better model is F1 = k |dz|^2, k = 2.9e-7 (W8 call 3: 1.40e-10 at |dz| 2.20e-2) and 6.4e-7 (this call: 5.39e-11 at 9.19e-3), the two within a factor 2.2. With the |dz| of 3e-3 I forecast, that model gives 3e-12 to 6e-12, so the range was wrong too. The wrong part was |dz|: 9.2e-3 is 8e4 times F0, against 2.3e4 to 7e4 in the other calls (the chord step of the first phase moved z along the weak directions, which Newton then has to correct by a larger step).

Chord phase after this call (the pilot starts it at F < 1e-5 with lam 1):
- contraction per step c |z_LU - z*| with c = 0.055 from the first phase (0.12 at |dz| 2.2) and |dz| 9.19e-3: 5e-4 per step (1e-4 to 1e-2, with the 0.58 of the second step in the first phase as the bad case).
- first chord step: |F| 2.7e-14 (5e-15 to 5e-13); chord steps taken 5 (3 to 10); rejected 0 (0 to 1); chord_converged yes (0.70; F below 1e-26 needs 5 steps at 5e-4, 7 at 1e-2 is also ok, 10 at the bad case 0.5 is not).
- timing: step 0 38 s after state 4 (the first chord line at about 23:10:43), then 19 s a step: the phase ends about 23:12:25 (23:11:30 to 23:14:30); the state after it 37 s later, W9 ends about 23:13 (23:12 to 23:16) if the chord converges; if not, a Newton call (+2000 s, ends about 23:48).
- final Delta - Delta0 -3.5268e-9 (-3.5258e-9 to -3.5278e-9; the chord dDelta is about 0.035 F = 2e-12 in either sign), walk check yes (diff to W7 +4.1e-12 against the bar 5e-11) 0.9.
- W9 wall 6,300 s (5,900 to 7,500), 2 Newton calls plus the first phase's 1 chord step plus this phase's chord steps at the same LU: "3 Newton calls" in t5's count, one of them replaced by the chords if this phase converges.

## W9 final (read 2026-12-14 23:13 UTC; started 21:26:28, ended 23:12:46)

Result: converged, reason tol, |F| 5.71278584567875e-28, Delta 2.0744699834355470530576459755308447332259623840833, Delta - Delta0 -3.525021e-9, walk check yes (diff to W7 +5.867e-12 against the bar 5e-11; rev 6e2e7554 with `--chord_from 1e-5 --chord_max 30`), 3 Newton calls, chord steps 6 taken and 1 rejected (phase after call 2: 1 and 1; phase after the third call: 5 and 0, with |F| 5.39e-11 -> 6.10e-14 -> 8.14e-19 -> 2.46e-21 -> 8.13e-25 -> 5.71e-28), wall 6,378.6 s (W7 10,125 s: 3,746 s less, 37%), peak RSS 2,662 MB.

| row | forecast | actual | verdict |
|---|---|---|---|
| chord steps of the 2nd phase | 5 (3 to 10) (23:11) | 5 | hit |
| chord rejected of the 2nd phase | 0 (0 to 1) | 0 | hit |
| chord_F of its first step | 2.7e-14 (5e-15 to 5e-13) | 6.10e-14 | hit, but disclosed (the line was printed before the file was saved) |
| chord_converged | yes (0.70) | yes | hit |
| W9 end | about 23:13 (23:12 to 23:16) | 23:12:46 | hit |
| wall | 6,300 s (5,900 to 7,500) | 6,378.6 s | hit |
| final Delta - Delta0 (23:11) | -3.5268e-9 (-3.5258e-9 to -3.5278e-9) | -3.525021e-9 | MISS by 8e-13 outside the range: the chord phase moved Delta by +1.8e-12 from -3.526826e-9 (I wrote 2e-12 in either sign and centered it on the wrong side) |
| final Delta - Delta0 (21:05) | -3.525e-9 (-3.522e-9 to -3.528e-9) | -3.525021e-9 | hit (2e-14 off) |
| walk check (bar) | yes (0.8 / 0.9) | yes, diff +5.87e-12 | hit |
| the 21:05 wall forecast | 4,600 s (4,000 to 5,300) | 6,378.6 s | MISS (void after the first phase; the two chord phases and 3 Newton calls cost 2 x 1,980 s + 1,975 s + 2 min of chords + 6 state evaluations of 37 s) |
| the 21:05 chord forecast, steps and rate | 6 taken, 1.6e-4 per step | 1 + 5 taken, rate 0.12 after the 2.2 step, then 1.1e-3, 1.3e-5, 3.0e-3, 3.3e-4, 7.0e-4 after the 9.2e-3 step | MISS in the first phase; the second phase has a scatter of the per-step rate between 1.3e-5 and 3.0e-3 |

Delta - Delta0 along the walk (1e-9): W3 -3.55097, W4 -3.54514, W5 -3.53944, W6 -3.535193, W7 -3.530888, W8 -3.527637, W9 -3.525021. The steps between points: +5.83, +5.70, +4.25, +4.31, +3.25, +2.62 (1e-12). W8 (old pilot, Newton to the floor) and W9 (chord pilot) both lie on it, so the chord path gives the same point as the Newton path inside the trend's scatter; the chord pilot has no run on the same D with the old one, so no bit comparison exists.

Where the time went: Newton call 1 2,018 s, call 2 1,979 s, the third call 1,975 s: 5,972 s of 6,379 s. The chord phases (57 s and 112 s) cost 169 s, the six state evaluations 222 s. The 3 calls that remain have the large steps (|dz| 9.4, 2.2, 9.2e-3); the second phase's 5 chord steps (19 s each) replaced the fourth and fifth Newton calls of the earlier walks (about 4,900 s).

Forecast for W11 (written 2026-12-14 23:14 UTC, before it starts): lane B2 waits for W8's walk check (W8 ends about 23:41), then starts W11 (n = 12, D 3.0109375 - 12 x 3.125e-5 = 3.010562500) from W9 with Delta0 = 6 W9 - 8 W8 + 3 W7. The old lane A starts W10 (n = 11) at the same time, from W8.
- 3 Newton calls (0.75; 4 if the chord phase after call 2 gives nothing and the third call leaves the chord above 1e-26), chord steps in total 5 to 7 taken, 0 to 1 rejected.
- wall 6,400 s (5,900 to 8,000) on 10 threads beside lane A (W9's was 1,975 s a call beside W8 on 8 threads).
- final Delta - Delta0 -3.5209e-9 (-3.5195e-9 to -3.5225e-9): the steps between points fall by about 0.85 each (+5.83 to +2.62 in five steps), so W10 is about +2.2e-12 and W11 about +1.9e-12 beyond the point before. W11 - W9 = +4.1e-12 (+3e-12 to +6e-12) against the bar 5e-11; walk check yes 0.9.
- W10 (lane A, n = 11): Delta - Delta0 -3.5228e-9 (-3.5214e-9 to -3.5242e-9), on the old pilot at 8 threads (5 calls, about 12,400 s like W8's, ends about 03:05 on 12-15 if it starts 23:41).

## Lane A to the chord pilot: W10 and W11 forecasts (written 2026-12-14 23:21 UTC, before either starts; supersedes the 23:14 W10 and W11 lines)

t5's order (23:15): lane A takes the chord pilot from W10 (main 6e2e7554, `--chord_from 1e-5 --chord_max 30`, 10 threads) with a handover like lane B's; W8 ends on the old pilot; bars as for W9. The old lane A (`lane.sh A 8 5`) reads only the global `lane_stop.txt`, which lane B2 reads too, and it cannot be edited while it runs. So `handover_a.sh 74420 4441` stops the old lane with SIGSTOP now (its W8 pilot runs on), does after W8's end what lane.sh would (chk_rp.py, W8/check.txt, the log line) plus chk_rp_b.py (bar 5e-11; both must say yes), then kills the old lane and execs `lane_a2.sh A 10 11` (a copy of lane_b2.sh whose failure file is lane_stop_A.txt, so a failure of A does not stop B). Tests (scratchpad test_handover_a.sh, on W7 in a temp dir): pass path gives yes, the SIGSTOP/kill/exec sequence and `lane_a2.sh A 10 10` as the stub's arguments; a Delta0 off by 0.01 gives no, nothing starts and the old lane is killed; a pid that is not `bash lane.sh A 8 5` is refused with no signal.

Both lanes then run 10 threads each: 20 threads on 18 cores (W9 ran 10 beside lane A's 8). Both start when W8's check is written (about 23:41).

Correction (written 2026-12-14 23:31 UTC; the first draft said 23:34, the clock said 23:31:18; my hc resend, sent 23:30:43, is stamped 23:33 in its text and the failed first send, 23:30:24, 23:31): the SIGSTOP design above is not what ran. SIGSTOP did not hold on the old lane (its zsh parent pid 74419 continued the stopped child; ps showed state S), so `handover_a.sh` kills the old lane at its start (23:23:40) and the W8 pilot runs on; the test in the scratchpad was changed to match (pass, Delta0 + 0.01 and wrong-pid cases, 23:23). W8 ended 23:29:34, not about 23:41 (see the W8 final entry), and both lanes started 23:29:41 and 23:29:48.

| row | W10 (n = 11, D 3.01059375, from W8) | W11 (n = 12, D 3.0105625, from W9) |
|---|---|---|
| Delta0 | in the start report | in the start report |
| call 1 \|F\| | 2.4e-4 (1.5e-4 to 3.5e-4) | 2.4e-4 (1.5e-4 to 3.5e-4) |
| call 1 time | 2,200 s (1,950 to 2,700) | 2,200 s (1,950 to 2,700) |
| call 2 \|F\| | 9.5e-7 (3e-7 to 3e-6) | 9.5e-7 (3e-7 to 3e-6) |
| first chord phase after call 2 | 1 taken, 1 rejected (0.55); 0 taken (0.15); 2 or more taken (0.30) | same |
| Newton calls | 3 (0.75), 4 (0.20), 2 (0.05) | 3 (0.75), 4 (0.20), 2 (0.05) |
| second chord phase | 5 steps (3 to 8) taken, 0 to 1 rejected, converged yes (0.75) | same |
| wall | 7,000 s (6,200 to 9,500) | 7,000 s (6,200 to 9,500) |
| ends | about 01:40 on 12-15 (01:25 to 02:25) | about 01:40 (01:25 to 02:25) |
| Delta - Delta0 | -3.5228e-9 (-3.5214e-9 to -3.5242e-9) | -3.5209e-9 (-3.5195e-9 to -3.5225e-9) |
| walk check | yes (0.9); diff to W8 +4.8e-12 (+3e-12 to +7e-12) | yes (0.9); diff to W9 +4.1e-12 (+3e-12 to +6e-12) |

The call-time estimate is W9's 1,975 to 2,018 s times 20/18 (the machine has 18 cores). The Delta rows use the steps between points (+5.83, +5.70, +4.25, +4.31, +3.25, +2.62 e-12 for W3 to W9), which fall by about 0.85 each: W10 about +2.2e-12 on W9 and W11 about +1.9e-12 on W10.

## W8 final (read 2026-12-14 23:30 UTC; call 5 23:00:01 to 23:29:34; run 20:14 to 23:29:34)

Result: converged, reason tol, |F| 1.6422e-27, Delta 2.0749584325788788824966697055477832469888866445306, 5 Newton calls, 11,747 s on the old pilot (8 threads), walk check yes (chk_rp.py yes; chk_rp_b.py yes: Delta - Delta0 -3.527637e-9, diff to W6 +7.556e-12, bar 5e-11).

| row | forecast (23:00) | actual | verdict |
|---|---|---|---|
| call 5 \|F\| | 5e-28 (2e-29 to 3e-27) | 1.64e-27 | hit |
| call 5 dDelta | +1.6e-18 (+5e-19 to +4e-18) | +1.01e-19 | MISS, 5x below the range |
| call 5 \|dz\| | 1e-12 (2e-13 to 5e-12) | 1.37e-11 | MISS, 3x above the range |
| call 5 time | 2420 s (1900 to 2900) | 1738.0 s | MISS, 9% below the range |
| call 5 end | about 23:41 (23:30 to 00:10) | 23:29:34 | miss by 26 s before the range |
| reason, calls | tol, 5 (0.92) | tol, 5 | hit |
| final Delta - Delta0 | -3.527637e-9 (within 5e-15) | -3.527637e-9 | hit |
| walk check | yes (0.93), diff +7.56e-12 | yes, diff +7.556e-12 | hit |

The call-time miss: call 5 ran with lane B2 idle from 23:12:46 on (it waited for this check), so lane A's 8 threads had the machine to themselves for the last 17 of its 29 minutes; calls 3 and 4 ran beside W9's 10 threads at 2,461 and 2,421 s. I did not forecast the end of W9 as a speed-up of this call. Here F4 is the |F| entering call 5 (4.53e-17). The dDelta (0.0022 times it) and dz (3.0e5 times it) of call 5 do not follow the 0.034 and 2.4e4 (times call 4's entering |F| 1.40e-10) of call 4, which my forecast carried over. Hypothesis, not tested: at |F| 4.5e-17 the f64 Jacobian's error sets the step, not the quadratic model.

## Start of W10 and W11 (read 2026-12-14 23:30 UTC)

Handover (handover_a.sh, second start 23:23:39): old lane A killed 23:23:40; W8 check written 23:29:41; lane_a2.sh A 10 11 started W10 at 23:29:41; lane B2 started W11 at 23:29:48. No lane_stop*.txt. Both pilots log "hp rev 6e2e7554", threads 10, with `--chord_from 1e-5 --chord_max 30`.
- W10: D 3.01059375, from W8, Delta0 2.0739810618158146886014743364370489429192273107454 (6 W8 - 8 W7 + 3 W6).
- W11: D 3.0105625, from W9, Delta0 2.0734916597918393628769601139032450251158283728074 (6 W9 - 8 W8 + 3 W7).
The forecasts of 23:21 stand. W8's call 5 shows what the machine does with one lane alone (1,738 s on 8 threads); both lanes together at 20 threads on 18 cores are not yet measured.

## W10 and W11 call 1 (read 2026-12-15 00:08 UTC; W10 call 1 23:30:09 to 00:07:44, W11 23:30:16 to 00:08:02) and forecast for call 2 (written 2026-12-15 00:08 UTC, before call 2 ends; started 00:07:44 and 00:08:02)

| row | forecast (23:21) | W10 | W11 | verdict |
|---|---|---|---|---|
| call 1 \|F\| after | 2.4e-4 (1.5e-4 to 3.5e-4) | 2.39e-4 | 2.41e-4 | hit, both |
| call 1 time | 2,200 s (1,950 to 2,700) | 2,226.9 s (Newton call; 2,255 s to the state line) | 2,237.9 s (2,266 s) | hit, both |

Two lanes at 10 threads each on 18 cores: a call takes 2,227 and 2,238 s, against 2,411 s for W8's call 1 on 8 threads beside W9 and 1,975 to 2,020 s for W9's calls on 10 threads beside lane A's 8. The call 1 entering values (|F| 4.07e-2 and 4.09e-2, |dz| 9.42 and 9.47, dDelta -3.41e-5 and -3.45e-5) are within 1.5% of W8's (4.04e-2, 9.32, -3.35e-5).

Forecast for call 2 (both points): |dz| 2.2 (1.8 to 2.8; W8 2.17), dDelta +3.4e-5 (+3.3e-5 to +3.6e-5; W8 +3.35e-5, same size as call 1 with the opposite sign), |F| after 9.5e-7 (3e-7 to 3e-6; the 23:21 forecast stands), time 2,250 s (2,000 to 2,600), W10 ends about 00:45 (00:40 to 00:52), W11 about 00:46 (00:41 to 00:52). Then the first chord phase: 1 step taken, 1 rejected (0.55; the 23:21 forecast stands).

## W10 and W11 call 2 and first chord phase (read 2026-12-15 00:47 UTC; W10 call 2 00:07:44 to 00:45:22, chord to 00:46:04; W11 call 2 00:08:02 to 00:45:38, chord to 00:46:35) and forecast for call 3 and the last chord phase (written 2026-12-15 00:47 UTC, before call 3 ends; W10's call started 00:46:31, W11's 00:47:08)

| row | forecast | W10 | W11 | verdict |
|---|---|---|---|---|
| call 2 \|dz\| | 2.2 (1.8 to 2.8) | 2.22 | 2.25 | hit, both |
| call 2 dDelta | +3.4e-5 (+3.3e-5 to +3.6e-5) | +3.41e-5 | +3.45e-5 | hit, both |
| call 2 \|F\| after | 9.5e-7 (3e-7 to 3e-6) | 9.85e-7 | 1.01e-6 | hit, both |
| call 2 time | 2,250 s (2,000 to 2,600) | 2,230.2 s | 2,228.9 s | hit, both |
| call 2 end | W10 about 00:45, W11 about 00:46 | 00:45:22 | 00:45:38 | hit, both |
| first chord phase | 1 taken, 1 rejected (0.55) | 1 taken, 1 rejected | 2 taken, 1 rejected | W10 hit, W11 MISS |

Chord steps: W10 9.85e-7 to 1.15e-7 taken, to 7.32e-8 rejected (0.64 of the last |F|, the 0.5 test); W11 1.01e-6 to 1.04e-7, to 4.15e-8 taken (0.40), to 2.52e-8 rejected (0.61). W9's was 9.60e-7 to 1.15e-7 taken, to 6.71e-8 rejected (0.58). State 3 enters call 3 at |F| 1.15e-7 (W10, the same as W9's) and 4.15e-8 (W11). The ratios of 0.58 to 0.64 sit just above the 0.5 bar in all three points.

Correction to the 23:21 table: its "ends about 01:40" came from a start at 23:41, not the real 23:29:41 and 23:29:48. With a wall of 7,000 s the end is 01:26. The wall row (7,000 s, 6,200 to 9,500) is the one that is scored; the "01:40" row is withdrawn and replaced below.

Forecast for call 3 (log "Newton call 4"; W9's was |dz| 9.19e-3, dDelta -5.42e-12, |F| after 5.39e-11 from the same entering |F|; |F| after = k |dz|^2 with k 6.4e-7 in W9, 2.9e-7 in W8; |dz| and dDelta scale with the entering |F|):

| row | W10 (enters 1.15e-7) | W11 (enters 4.15e-8) |
|---|---|---|
| call 3 \|dz\| | 9.2e-3 (7e-3 to 1.2e-2) | 3.3e-3 (2.5e-3 to 4.5e-3) |
| call 3 dDelta | -5.4e-12 (-3e-12 to -9e-12) | -2.0e-12 (-1e-12 to -4e-12) |
| call 3 \|F\| after | 5.4e-11 (2e-11 to 1.5e-10) | 7e-12 (2e-12 to 3e-11) |
| call 3 time | 2,230 s (2,000 to 2,600) | 2,230 s (2,000 to 2,600) |
| call 3 end | 01:23:50 (01:17 to 01:32) | 01:24:20 (01:17 to 01:32) |
| last chord phase | 5 taken, 0 rejected (4 to 6 taken) | 5 taken, 0 rejected (4 to 6 taken) |
| final \|F\| | 6e-28 (1e-28 to 3e-27) | 6e-28 (1e-28 to 3e-27) |
| reason, Newton calls | tol, 3 (0.8) | tol, 3 (0.8) |
| wall | 6,950 s (6,700 to 7,500) | 6,950 s (6,700 to 7,500) |
| end | 01:26:30 (01:20 to 01:36) | 01:27:00 (01:20 to 01:36) |
| Delta - Delta0 | -3.5221e-9 (-3.5205e-9 to -3.5238e-9) | -3.5164e-9 (-3.5150e-9 to -3.5180e-9) |
| walk-check diff | to W8 +5.5e-12 | to W9 +8.6e-12 |
| walk check | yes (0.9) | yes (0.9) |

The Delta - Delta0 row is updated with the state 3 line (written after it, before the end): state 3 sits at -3.518513e-9 (W10) and -3.515131e-9 (W11) from the respective Delta0, and W9 moved by -3.6e-12 (-3.14e-5 times its entering |F|) from state 3 to its end, so W10 -3.5185e-9 - 3.6e-12 and W11 -3.5151e-9 - 1.3e-12 (0.361 times). The 23:21 values (W10 -3.5228e-9, W11 -3.5209e-9, from the trend of the earlier points) are scored against the finals too. They differ from the update by 0.7e-12 (W10) and 4.5e-12 (W11): if W11 lands near -3.5164e-9, its diff to W9 is +8.6e-12 where the trend says +4.1e-12, which would break the pattern of the earlier points (the diffs to the point two back fell 7.56e-12 (W8), 5.87e-12 (W9)); the walk-check bar of 5e-11 would still pass.

## Lane B built-start trial (t5's order, arrived about 00:57 UTC 15 Dec): forecasts written 01:05 UTC, before any build line

Not yet run: the rehearsal and the W13 build. Basis, read from dh610's desk_h22.md at 2f0a50758 (tests iv, iv0): W9's start built from W7, W6, W5, W4 (cubic, `--delta0 quad --hold_k 0 --z4`, same walk, same spacing, M 320, 22 nodes) had state 0 max|F| 2.673e-4 (valley block 7; horizon block 9.6e-7) against 4.053e-2 for the copy; built minus converged W9 by block: nodes 1.5e-6 to 5.4e-5, centre 5.5e-2 (copy 9.0), Delta 3.3e-12 (copy 9.8e-4). My copies' state 0 is 0.0404 to 0.0409 (W8 to W11), and after call 1 they sit at 2.3e-4 to 2.4e-4, close to the built state's 2.7e-4.

Rehearsal (W10's start built from W8, W7, W6, W5, 1 thread, nice 19, folder rehearse_W10/; W10 itself was copied from W8 at 0.0407): state 0 max|F| 3e-4 (1.5e-4 to 1.5e-3), P(below 1e-3) 0.8; sign and zero controls exit 1 with a B1: FAIL line at P 0.95 each; B1 and B2 pass at P 0.9; wall 6 min (3 to 12) for the three runs at one thread. Built minus converged W10: centre block 5e-2 (1e-2 to 2e-1), Delta 5e-12 (1e-12 to 5e-11).

W13 (built from W11, W10, W9, W8; Delta of the start is the cubic's 10 W11 - 20 W10 + 15 W9 - 4 W8; the walk check keeps the parabola Delta0 of lane_tools.py d0 14): not run with --D or --Delta0, which would replace the build's Delta by the parabola's and make state 0 differ from the one the gate measured.
| row | forecast |
|---|---|
| controls | both exit 1 with B1: FAIL (0.93) |
| B1, B2 | pass (0.9) |
| state 0 max\|F\| (build and pilot agree within 1%) | 3e-4 (1.5e-4 to 1.5e-3); below 1e-3 at 0.8; below 6e-4 at 0.6 |
| build wall, 4 threads | 150 s (90 to 360) |
| call 1 (first Newton call) | \|dz\| 3e-2 (5e-3 to 3e-1), lam 1 (0.9), \|F\| after 4e-10 (5e-11 to 5e-8), dDelta 3e-12 in magnitude (1e-13 to 1e-10), 2,230 s (2,000 to 2,600) |
| chord phase after call 1 | 7 taken (5 to 12), 0 rejected (0 to 1), final \|F\| 6e-28 (1e-28 to 3e-27) |
| Newton calls to the end | 1 at P 0.6, 2 at P 0.35, 3 or more 0.05 (t5: 1, 2 at most) |
| wall, build start to pilot end | 1 call: 2,650 s (2,350 to 3,100); 2 calls: 5,000 s (4,700 to 5,700) |
| Delta - Delta0 | -3.510e-9 (-3.495e-9 to -3.530e-9); walk-check diff to W11 +6e-12 (bar 5e-11); walk check yes at 0.85 |
Reason for the 7 chord steps: the chord's rate is about C|z - z_LU|, and the call's |dz| 3e-2 is 3 to 10 times W10's and W11's call 3 (9.2e-3, 3.3e-3), which took 5 steps from 5e-11 and 1e-9 to 1e-28; at 3e-10 start and a rate 3 to 10 times worse it takes 7. Reason for the 2-call tail: if the built start's error has the copy's weak-direction part (call 2's |dz| 2.2), the call leaves 1e-6 and the chord stalls as W11's first phase did.

## W10 and W11 scored (ended 01:26:24 and 01:26:22 UTC, read 01:26 and written 01:27), and forecast for W12 (lane A, D 3.01053125, copy start from W10; written 01:27 UTC, after its start at 01:26:24 and after its state 0 line (4.11e-02, 01:26:52), before its call 1 ends)

| row | forecast (00:47) | W10 | W11 | verdict |
|---|---|---|---|---|
| call 3 \|dz\| | W10 9.2e-3 (7e-3 to 1.2e-2), W11 3.3e-3 (2.5e-3 to 4.5e-3) | 1.12e-2 | 5.08e-3 | W10 hit, W11 MISS (above the range) |
| call 3 dDelta | W10 -5.4e-12, W11 -2.0e-12 (-1e-12 to -4e-12) | -5.35e-12 | -5.38e-12 | W10 hit, W11 MISS |
| call 3 \|F\| after | W10 5.4e-11 (2e-11 to 1.5e-10), W11 7e-12 (2e-12 to 3e-11) | 2.47e-11 | 8.07e-12 | hit, both |
| call 3 time | 2,230 s (2,000 to 2,600) | 2,243.0 s | 2,219.3 s | hit, both |
| call 3 end | W10 01:23:50, W11 01:24:20 (01:17 to 01:32) | 01:24:22 | 01:24:34 | hit, both |
| last chord phase | 5 taken, 0 rejected (4 to 6) | 5 taken, 0 rejected | 4 taken, 0 rejected | hit, both (W11 below the point value) |
| final \|F\| | 6e-28 (1e-28 to 3e-27) | 7.98e-28 | 9.46e-27 | W10 hit, W11 MISS (the 4th step ended at 9.46e-27, below the 1e-26 tol, so the run stopped) |
| reason, Newton calls | tol, 3 | tol, 3 | tol, 3 | hit, both |
| wall | 6,950 s (6,700 to 7,500) | 7,003 s | 6,995 s | hit, both |
| end | W10 01:26:30, W11 01:27:00 (01:20 to 01:36) | 01:26:24 | 01:26:22 | hit, both |
| Delta - Delta0 | W10 -3.5221e-9 (-3.5205e-9 to -3.5238e-9), W11 -3.5164e-9 (-3.5150e-9 to -3.5180e-9) | -3.522770e-9 | -3.520200e-9 | W10 hit; W11 MISS by 3.8e-12 (the 23:21 trend value -3.5209e-9 was 0.7e-12 off) |
| walk-check diff | W10 +5.5e-12 to W8, W11 +8.6e-12 to W9 | +4.867e-12 | +4.822e-12 | W10 near, W11 MISS (the trend said 4.1e-12; bar 5e-11) |
| walk check | yes | yes | yes | hit, both |

Why the W11 rows missed: call 3's dDelta is the same -5.4e-12 at three points (W9 -5.42e-12, W10 -5.35e-12, W11 -5.38e-12), though W11 entered at 4.15e-8, a third of W10's 1.15e-7. So dDelta does not scale with the entering |F|. I scaled it. |dz| went as 0.0112 : 0.0051 for 1.15e-7 : 4.15e-8, a ratio of 2.2 for 2.8 in |F|, closer to |F|^0.8 than to |F|^0.5 or |F|^1; the k in |F| after = k |dz|^2 is 2.0e-7 (W10) and 3.1e-7 (W11).

D - D0 by point (Delta - Delta0 of each stored point): n=9 -3.527637e-9, n=10 -3.525021e-9, n=11 -3.522770e-9, n=12 -3.520200e-9. Steps +2.616e-12, +2.251e-12, +2.570e-12 (mean +2.48e-12).

Forecast for W12 (n=13, lane A, copy start from W10, Delta0 2.0730017800105274, same pilot and flags; lane B's W13 build runs beside it at 4 threads for its first minutes):

| row | forecast |
|---|---|
| state 0 \|F\| | 0.0405 to 0.0410; written after the line 4.11e-02 was out, so not scored (the copy points' 0.0404 to 0.0409 trend would have said 0.0411) |
| call 1 | \|dz\| 9.4 (9.2 to 9.7), dDelta -3.4e-5 (-3.40e-5 to -3.46e-5), \|F\| after 2.4e-4 (2.2e-4 to 2.6e-4), 2,260 s (2,100 to 2,700; the W13 build's first minutes slow it) |
| call 2 | \|dz\| 2.2 (1.8 to 2.8), \|F\| after 1.0e-6 (3e-7 to 3e-6), 2,240 s (2,000 to 2,600) |
| chord phase after call 2 | 1 or 2 taken, 1 rejected (0.7) |
| call 3 | \|dz\| 8e-3 (3e-3 to 1.3e-2), dDelta -5.4e-12 (-4e-12 to -7e-12), \|F\| after 2e-11 (5e-12 to 8e-11) |
| last chord phase | 4 or 5 taken, 0 rejected (0.8); final \|F\| below 1e-26 |
| reason, Newton calls | tol, 3 (0.8) |
| wall | 7,000 s (6,700 to 7,700); end 03:23 (03:15 to 03:35) |
| Delta - Delta0 | -3.5178e-9 (-3.5170e-9 to -3.5186e-9) |
| walk-check diff to W10 | +5.0e-12 (4.4e-12 to 5.6e-12); walk check yes (0.9) |

Update to the W13 row Delta - Delta0 (written 01:27, from the n=12 point; the 01:05 row stays as written and is scored): the step trend gives W13 -3.5153e-9 (-3.5140e-9 to -3.5165e-9) and a diff to W11 of +5.0e-12; the 01:05 row's -3.510e-9 sits inside its own wide range, but the trend says it is 5e-12 high.

## Rehearsal (W10 build) and the W13 build scored (read 01:29 UTC)

| row | forecast (01:05) | rehearsal W10 | W13 | verdict |
|---|---|---|---|---|
| controls | both exit 1 with B1: FAIL (0.93 to 0.95) | rc 1, rc 1, each with 1 B1: FAIL line | rc 1, rc 1, each with 1 B1: FAIL line | hit, both |
| B1, B2 | pass (0.9) | B1 5.947e-4, B2 diff 3.69e-11 | B1 5.928e-4, B2 diff 3.55e-10 | hit, both |
| state 0 max\|F\| | 3e-4 (1.5e-4 to 1.5e-3), below 1e-3 at 0.8, below 6e-4 at 0.6 | 2.921e-4 | 3.417e-4 (pilot 3.42e-4) | hit, both |
| build wall | rehearsal 6 min for the three runs at 1 thread (3 to 12); W13 150 s (90 to 360) at 4 threads | 5 min 28 s (01:07:07 to 01:12:35; build 255 s) | 104 s build, 136 s with the controls | hit, both |

Built vs converged W10 (max|dz|, 2-norm, |dDelta|; the forecast's block split is not reproduced): run by rehearse_cmp.py right after this note, with W8's converged npz as the copy start.
Rehearsal deviation: the first rehearsal run (01:05:44) died at the build step because I edited build_start.sh while its bash was reading it (syntax error at line 30); the controls of that run had passed (rc 1, rc 1). Rerun at 01:07:07; the first run's output is rehearse_first_run.out. No script is edited while it runs from now on.
rehearse_cmp.py (01:30): built W10 start vs converged W10: max|dz| 4.776e-2 over all unknowns (forecast: centre block 5e-2, 1e-2 to 2e-1; hit, but over all unknowns, not the block), 2-norm 1.925e-1, |dDelta| 2.763e-12 (forecast 5e-12, 1e-12 to 5e-11; hit). The copy start (W8's converged state): max|dz| 9.043, |dDelta| 9.774e-4 (dh610's W9 copy: 9.0 and 9.8e-4).

## W12 call 1 scored, W13 call 1 scored, and forecast for W13's chord phase and the rest (written 02:05 UTC; W13's call 1 ended 02:04:33, and "chord 0: 6.98e-8 -> 1.03e-9 taken" at 02:05:08 was already out when this was written, so that step is not forecast; the rows below it are)

| row | forecast | W12 | W13 | verdict |
|---|---|---|---|---|
| call 1 \|dz\| | W12 9.4 (9.2 to 9.7); W13 3e-2 (5e-3 to 3e-1) | 9.515 | 0.755 | W12 hit; W13 MISS (2.5x above the range) |
| call 1 dDelta | W12 -3.40e-5 to -3.46e-5; W13 3e-12 in magnitude (1e-13 to 1e-10) | -3.480e-5 | +3.031e-9 | W12 MISS (the per-point step -3.4e-7 was not extrapolated); W13 MISS (1000x) |
| call 1 \|F\| after | W12 2.4e-4 (2.2e-4 to 2.6e-4); W13 4e-10 (5e-11 to 5e-8) | 2.437e-4 | 6.98e-8 | W12 hit; W13 MISS (1.4x above the range) |
| call 1 time | W12 2,260 s (2,100 to 2,700); W13 2,230 s (2,000 to 2,600) | 2,147.4 s | 2,072.2 s | hit, both |
| W13 state 0 \|F\| in the pilot | 3e-4 | | 3.42e-4 | hit |

What call 1 did: the built start's Delta was 2.0725114180732, the parabola's 2.0725114215921 (-3.519e-9). Call 1 moved Delta by +3.03e-9, to -4.88e-10 from the parabola's. The trend of the converged points puts the answer at -3.515e-9, so Delta has to come back by about -3.03e-9: the same pattern as the copy path (call 1 dDelta -3.412e-5 and call 2 +3.413e-5, a cancelling pair along a weak direction), 1e-5 of the size in |dz| terms (0.755 against 9.4) and 1e-4 in Delta (3.0e-9 against 3.4e-5).

Forecast for the rest of W13 (Delta of state 1 minus the parabola's: -4.878e-10):

| row | forecast |
|---|---|
| chord phase after call 1 | 3 taken in all (2 to 5), 1 rejected (0.6); ends at |F| 1e-10 (1e-11 to 1e-9) |
| Newton call 2 needed | yes (0.9) |
| call 2 dDelta | -3.0e-9 (-2.9e-9 to -3.1e-9), undoing call 1's +3.03e-9 |
| call 2 \|dz\| | 0.2 (0.03 to 0.8) |
| call 2 \|F\| after | 8e-9 (3e-10 to 2e-7) |
| Newton calls to the end | 2 at P 0.6, 3 at P 0.35, 4 or more 0.05 |
| last chord phase | 7 taken (4 to 12), final |F| below 1e-26 |
| wall, build start to pilot end | 2 calls 4,700 s (4,400 to 5,200); 3 calls 6,900 s (6,600 to 7,500) |
| Delta - Delta0 | -3.5153e-9 (-3.5140e-9 to -3.5165e-9); diff to W11 +5.0e-12 (4e-12 to 6e-12); walk check yes (0.85), since the unconverged Delta is the one number that can break the 5e-11 bar if the run stops early |

## W13 scored (converged 02:07:43 UTC, written 02:09)

| row | forecast (01:05; 02:05 for the chord rows) | actual | verdict |
|---|---|---|---|
| chord phase after call 1 | 3 taken (2 to 5), 1 rejected (0.6) (02:05, after chord 0 was out) | 7 taken, 0 rejected (6.98e-8, 1.03e-9, 1.67e-13, 2.92e-16, 4.07e-19, 7.16e-22, 1.94e-24, 2.42e-27) | MISS (the 01:05 forecast said 7 taken, 0 rejected: hit) |
| Newton call 2 needed | yes (0.9) | no, tol after the chord | MISS (the 01:05 forecast, 1 call at P 0.6: hit) |
| last chord phase | 7 taken (4 to 12), final \|F\| below 1e-26 (02:05) | the same 7 steps | hit |
| final \|F\| | 6e-28 (1e-28 to 3e-27) | 2.42e-27 | hit |
| Newton calls | 1 at P 0.6 | 1 | hit |
| wall, build start to pilot end | 1 call 2,650 s (2,350 to 3,100) | 136 s build + 2,339 s pilot = 2,475 s | hit |
| Delta - Delta0 | -3.510e-9 (-3.495e-9 to -3.530e-9) at 01:05; -3.5153e-9 at 01:27 | +8.587e-10 | MISS (4.4e-9 off) |
| walk-check diff to W11 | +6e-12 (bar 5e-11) | +4.379e-9 | MISS |
| walk check | yes (0.85) | no | MISS |

What was wrong in the 02:05 reading: call 1's +3.03e-9 in Delta was taken for a weak-direction overshoot that call 2 would undo, as in the copy path (call 1 dDelta -3.412e-5, call 2 +3.413e-5). It was the move to the built chart's own Delta: start -3.519e-9 from the parabola's Delta0 (on trend), call 1 +3.031e-9, chord +1.347e-9, end +8.587e-10, 4.379e-9 above the walk's trend. Not tested why. The candidate cause is the discretization: the built start runs 2081 tilted steps (the build's plan, margin 5.928e-4) where W10, W11 and W12 run F's stored 2431 (margin 4.8e-4 to 4.9e-4); the converged W13's own plan would have 1621. Nothing in march_rn.py --build keeps Z1's h or plan (options: --eps0, --kmax, --hmax, --margin_min, ...), so the test needs a code change; asked t5 at 02:08.
Speed: the built start took 2,475 s against about 7,000 s for the copy path (W10 7,003 s, W11 6,995 s), 2.8 times faster, for a Delta that is off the walk by 4.4e-9.

## W13 again from a --keep_chart build (lane B4; forecast written 02:17 UTC, before the build starts)

t5's order (02:12): W13 from `march_rn.py --build --keep_chart` of main d069412f (Z1's h, h' and plan kept), controls sign and zero (rc 1, B1: FAIL) and keep (rc 1, KEEP: FAIL), gate with a KEEP: pass line, then the pilot as before (`--chord_from 1e-5 --chord_max 30`, 10 threads). t5's own build on these inputs: B1 pass, model margin 4.7142e-4, 2431 tilted steps, state 0 |F| 5.142e-5. The state-0 row repeats his number (same inputs, same code), so it is not independent.
Reasoning: Newton's root is path independent, so a converged W13 on the plan of W11 should sit on the walk's Delta trend if the discretization (chart, plan) caused the 4.4e-9. The first W13's call 1 moved Delta by +3.03e-9, with the chart change; on the kept chart the quadratic piece (dDelta about 2.3e-2 |F|^2 in the copy path at |F| 0.04 and in the redesigned build at 3.4e-4) would be about 6e-11, and the root does not depend on it.

| row | forecast (range) |
|---|---|
| controls | sign, zero rc 1 with B1: FAIL; keep rc 1 with KEEP: FAIL (P 0.95) |
| build | passes B1 (margin 4.714e-4), B2, KEEP; build_start.sh wall incl. 3 controls 180 s (140 to 280) |
| state 0 max abs F | 5.14e-5 (4.8e-5 to 5.6e-5), repeats t5's number |
| state 0 vs the redesigned build | 6.6 times lower than 3.42e-4 |
| Newton call 1 | abs dz 0.11 (0.02 to 0.5), dDelta below 2e-10 in magnitude (P 0.7), max abs F after 1.5e-9 (1e-10 to 3e-8) |
| Newton calls | 1 (P 0.7), 2 (P 0.3) |
| chord phase after call 1 | 6 taken (4 to 8), 0 rejected (P 0.7), tol 1e-26 reached |
| final max abs F | 1e-27 (1e-28 to 3e-27) |
| Delta - Delta0 | -3.5152e-9 (-3.510e-9 to -3.520e-9): W11's -3.520200e-9 plus the walk's two steps of +2.5e-12 |
| walk check diff to W11 | +5.0e-12 (+1e-12 to +2e-11), bar 5e-11 |
| walk check yes | P 0.8 |
| pilot wall (call 2,200 s at 2431 steps, chord steps about 38 s each, 60 s of setup) | 2,500 s (2,250 to 2,800); with the build 2,700 s (2,450 to 3,000); t5's figure 2,300 s |

### B4 build scored (written 02:21)

| row | forecast | actual | verdict |
|---|---|---|---|
| controls | sign, zero rc 1 with B1: FAIL; keep rc 1 with KEEP: FAIL | all three rc 1, one FAIL line each (the keep control went on to B2 after its KEEP: FAIL, 76 s) | hit |
| build | B1 (4.714e-4), B2, KEEP pass | B1 pass 4.7142e-4 (min x_xi 0.707), KEEP pass, B2 pass difference 0.00e+00, 2431 tilted steps (plan Z1 kept) | hit |
| build_start.sh wall | 180 s (140 to 280) | 198 s | hit |
| state 0 max abs F | 5.14e-5 (4.8e-5 to 5.6e-5) | 5.142e-5 | hit (repeats t5's number, not independent) |
| state 0 vs redesigned build | 6.6 times lower | 3.42e-4 / 5.142e-5 = 6.65 | hit |
| built start Delta against the walk's Delta0 | not forecast | -3.5189e-9 (the redesigned build's start: -3.519e-9) | on trend |

## W13 (--keep_chart build) scored (converged 03:02:15 UTC, read 03:02, written 03:03)

| row | forecast (02:17) | actual | verdict |
|---|---|---|---|
| state 0 max abs F | 5.14e-5 (4.8e-5 to 5.6e-5) | 5.14e-5 (pilot, 45 s) | hit (not independent) |
| call 1 abs dz | 0.11 (0.02 to 0.5) | 6.53e-2 | hit |
| call 1 dDelta | below 2e-10 in magnitude (P 0.7) | -3.21e-11 | hit |
| call 1 abs F after | 1.5e-9 (1e-10 to 3e-8) | 7.92e-10 | hit |
| Newton calls | 1 (P 0.7) | 1 (call 1: 2,182.9 s; forecast 2,200 s) | hit |
| chord phase | 6 taken (4 to 8), 0 rejected (P 0.7) | 7 taken, 0 rejected (7.92e-10, 9.69e-12, 1.67e-15, 6.04e-18, 4.95e-21, 5.61e-23, 1.02e-26, 7.73e-29), 21 s a step (I assumed 38 s) | hit |
| final max abs F | 1e-27 (1e-28 to 3e-27) | 7.73e-29 | MISS (1.3 times below the range; the last chord step cut 130 times) |
| Delta - Delta0 | -3.5152e-9 (-3.510e-9 to -3.520e-9) | -3.516349e-9 | hit |
| walk-check diff to W11 | +5.0e-12 (+1e-12 to +2e-11) | +3.851e-12 | hit |
| walk check yes | P 0.8 | yes | hit |
| pilot wall | 2,500 s (2,250 to 2,800) | 2,507 s | hit |
| with the build (from 02:17:10) | 2,700 s (2,450 to 3,000); t5's figure 2,300 s | 2,705 s | hit; t5's figure 400 s low |

Outcome: the redesigned chart and plan caused the shift (the converged root does not depend on the start; the two runs differ in the chart and plan, and in the start only through them). The same inputs, the same kernel and the same pilot flags, with Z1's h, h' and plan kept (2431 tilted steps), put Delta 4.375e-9 below the redesigned build's converged value: Delta - Delta0 -3.516349e-9 here, +8.587e-10 in W13_newchart (2081 steps, margin 5.93e-4). The step from W11 is +3.85e-12 over two points, the walk's trend (+4.8e-12 at W10 and W11). Delta as written: 2.0725114180757749982988154639055173483552361092276 (keep) against 2.0725114224508720974470063319294779511262802239095 (redesigned).
Lane B costs 2,705 s a point with the build against about 7,000 s from the copy start, 2.6 times less, with the Delta on the chain's chart. W13's own plan on its converged state would take 1,831 steps (the log line 'the converged state's own plan'); the 2,431 are the chain's.
Observed in lane A's W12 call 2 (not forecast): 1,593 s against 2,240 s (2,000 to 2,600) for the same call at W10 and W11, with lane B's cores idle from 02:08 to 02:17 and lane B's pilot starting 02:21 (call 2 ran 02:03 to 02:30). Scored with W12 when it ends.

## W12 scored (converged 03:07:46 UTC, read 03:07 and written 03:09), W14 and W15 forecast

W12 (lane A, n=13, D 3.01053125, copy start from W10), against the 01:27 forecast:

| row | forecast | actual | verdict |
|---|---|---|---|
| call 2 abs dz | 2.2 (1.8 to 2.8) | 2.28 | hit |
| call 2 abs F after | 1.0e-6 (3e-7 to 3e-6) | 1.04e-6 | hit |
| call 2 time | 2,240 s (2,000 to 2,600) | 1,593 s | MISS (29% under the range's low end) |
| chord phase after call 2 | 1 or 2 taken, 1 rejected (0.7) | 2 taken, 1 rejected | hit |
| call 3 abs dz | 8e-3 (3e-3 to 1.3e-2) | 4.39e-3 | hit |
| call 3 dDelta | -5.4e-12 (-4e-12 to -7e-12) | -4.36e-12 | hit |
| call 3 abs F after | 2e-11 (5e-12 to 8e-11) | 5.95e-12 | hit (low edge) |
| last chord phase | 4 or 5 taken, 0 rejected (0.8); final F below 1e-26 | 4 taken, 0 rejected; 3.23e-27 | hit |
| reason, Newton calls | tol, 3 (0.8) | tol, 3 Newton calls (the log numbers the next call 4 because the chord phase counts as call 3), 5 steps | hit |
| wall | 7,000 s (6,700 to 7,700); end 03:23 (03:15 to 03:35) | 6,082 s; end 03:07:46 | MISS (9% under the low end; the end 7 min before the early edge) |
| Delta - Delta0 | -3.5178e-9 (-3.5170e-9 to -3.5186e-9) | -3.518334e-9 | hit |
| walk-check diff to W10 | +5.0e-12 (4.4e-12 to 5.6e-12) | +4.436e-12 | hit (low edge); walk check yes |

Timing: calls 1, 2, 3 took 2,147 s, 1,593 s and 1,984 s. The W10 and W11 calls took about 2,240 s and W13's call 2,183 s. Calls 2 and 3 of W12 ran beside lane B's pilot at 10 threads (02:20 to 03:02), so lane B's load does not explain call 2 (it ran 02:03 to 02:30, with lane B idle from 02:08 to 02:17 and a 4-thread build 02:17 to 02:20). Cause not found; not tested.
Delta - Delta0 by point (1e-9): n=9 -3.527637, n=10 -3.525021, n=11 -3.522770, n=12 -3.520200, n=13 -3.518334, n=14 -3.516349. Steps in 1e-12: 2616, 2251, 2570, 1866, 1985.

Forecast for W14 (n=15, lane A, copy start from W12, D 3.01046875, Delta0 2.0720205836591761; written 03:09 UTC, its call 1 began 03:08:14 and no later line has been read; its state 0 line, 4.14e-02, was out before this note and is not scored):

| row | forecast |
|---|---|
| call 1 | abs dz 9.5 (9.2 to 9.8), dDelta -3.5e-5 (-3.4e-5 to -3.6e-5), abs F after 2.45e-4 (2.2e-4 to 2.7e-4), 2,150 s (1,700 to 2,500; both lanes at 10 threads) |
| call 2 | abs dz 2.25 (1.8 to 2.8), abs F after 1.0e-6 (3e-7 to 3e-6), 1,900 s (1,450 to 2,500) |
| chord phase after call 2 | 2 taken, 1 rejected (0.6) |
| call 3 | abs dz 4.5e-3 (2e-3 to 1e-2), dDelta -4.4e-12 (-3e-12 to -7e-12), abs F after 6e-12 (1e-12 to 6e-11), 1,900 s (1,450 to 2,500) |
| last chord phase | 4 taken (3 to 5), 0 rejected (0.8); final F below 1e-26 |
| reason, Newton calls | tol, 3 (0.8) |
| wall | 6,200 s (5,600 to 7,200); end 04:51 (04:40 to 05:10) |
| Delta - Delta0 | -3.5143e-9 (-3.5133e-9 to -3.5153e-9) |
| walk-check diff to W12 | +4.0e-12 (3.0e-12 to 5.0e-12); walk check yes (0.9) |

Forecast for W15 (n=16, lane B, --keep_chart build from points 14, 13, 12, 11 = W13, W12, W11, W10; written 03:09 UTC; the build began 03:08:16 and I have read one line of it, "control sign rc 1 ... 1 such lines" at 03:08:33, so that row is not scored):

| row | forecast |
|---|---|
| controls | zero and keep each exit 1 with one FAIL line of their kind (P 0.95) |
| B1, B2, KEEP | pass (0.9); B1 4.70e-4 (4.55e-4 to 4.85e-4) |
| build wall with the controls | 200 s (140 to 320), 4 threads beside lane A's call 1 |
| state 0 abs F | 5.3e-5 (4.5e-5 to 7.0e-5) |
| call 1 | abs dz 7e-2 (2e-2 to 3e-1), abs dDelta below 1e-10 (0.7; -3.3e-11 expected), abs F after 8e-10 (1e-10 to 1e-8), 2,200 s (1,800 to 2,600) |
| Newton calls | 1 (0.7) |
| chord phase | 7 taken (5 to 8), 0 rejected (0.7), about 21 s a step |
| final abs F | 5e-28 (1e-29 to 5e-27) |
| Delta - Delta0 | -3.5124e-9 (-3.5114e-9 to -3.5134e-9) |
| walk-check diff to W13 | +4.0e-12 (3.0e-12 to 5.0e-12); walk check yes (0.85) |
| pilot wall | 2,500 s (2,200 to 2,900); pilot start 03:11:40 (03:11 to 03:14), end 03:53 (03:48 to 04:02) |

## Lane A4: W14 from a --keep_chart build (t5's 03:10 order; forecast written 03:12 UTC, before the launch)

Order: stop lane A's copy-start W14 (done 03:10:59; the run is saved as W14_copy, with its log), build W14 (n=15, D 3.01046875) from W13, W12, W11, W10 (lag 1: point n-1 and the three before it, not lane B4's n-2 to n-5) with the build_start.sh KEEP=1 recipe, the three controls and the gate, then the same pilot and flags; both lanes build every start from now on. New script lane_a4.sh (lane_b4.sh with lane_stop_A.txt and LAG1=1 for the first point; lane_a4_test.sh, 6 cases ok, the sources checked: LAG1=1 reads points 14, 13, 12, 11). t5's forecast: 1 Newton call and a chord phase, about 2,700 s with the build.
The build reads W13, W12, W11 and W10 (Z1 = W13) at a distance of 1 step. A cubic through four points extrapolates with an error that scales as k(k+1)(k+2)(k+3)/24 times the fourth difference: 5 for the 2-step builds (W13's 5.14e-5, W15), 1 for this one. So state 0 should be about 5 times smaller than W13's.

| row | forecast |
|---|---|
| controls | sign and zero rc 1 with a B1: FAIL line, keep rc 1 with a KEEP: FAIL line (0.95) |
| B1, B2, KEEP | pass (0.9); B1 4.75e-4 (4.60e-4 to 4.85e-4) |
| build wall with the controls | 200 s (140 to 320), 4 threads beside lane B's pilot |
| state 0 max abs F | 1.1e-5 (4e-6 to 4e-5); below 1e-5 (P 0.4) |
| Newton calls | 1 (0.7), 2 (0.2): a first call is needed whatever state 0 is, since the chord reuses a Jacobian |
| call 1 | abs dz 1.3e-2 (3e-3 to 6e-2), abs dDelta below 1e-11 (about -1.3e-12), abs F after 3e-11 (3e-12 to 5e-10), 2,200 s (1,800 to 2,600) |
| chord phase | 5 taken (4 to 7), 0 rejected (0.7), about 21 s a step |
| final abs F | 3e-28 (1e-29 to 5e-27) |
| Delta - Delta0 | -3.5143e-9 (-3.5133e-9 to -3.5153e-9) |
| walk-check diff to W12 | +4.0e-12 (3.0e-12 to 5.0e-12); walk check yes (0.85) |
| pilot wall | 2,450 s (2,100 to 2,900); pilot start 03:17:30 (03:16:30 to 03:19), end 03:58 (03:53 to 04:08) |
| total from the launch | 2,650 s (2,300 to 3,100) |

Supersedes the W14 copy-start forecast above (written 03:09 for the run that was stopped at 03:10:59); that run's call 1 never finished, so its rows are not scored.

## Builds of W15 and W14 scored (W15 read 03:12, W14 read 03:15; written 03:15)

| row | forecast | W15 (n=16, lane B, lag 2, from W13..W10) | W14 (n=15, lane A, lag 1, from W13..W10) | verdict |
|---|---|---|---|---|
| controls | sign, zero rc 1 with B1: FAIL; keep rc 1 with KEEP: FAIL (0.95) | rc 1, 1, 1, one FAIL line each | rc 1, 1, 1, one FAIL line each | hit, both (W15's sign line was read before its forecast was written, 03:09; zero and keep after) |
| B1, B2, KEEP | pass; B1 W15 4.70e-4 (4.55e-4 to 4.85e-4), W14 4.75e-4 (4.60e-4 to 4.85e-4) | B1 4.5675e-4, B2 same, KEEP pass | B1 4.6409e-4, B2 same, KEEP pass | hit, both (W15 at the low edge) |
| build wall with the controls | W15 200 s (140 to 320), W14 200 s (same) | 181 s | 184 s | hit, both |
| state 0 max abs F | W15 5.3e-5 (4.5e-5 to 7.0e-5); W14 1.1e-5 (4e-6 to 4e-5) | 5.540e-5 | 1.637e-5 | hit, both (W14 1.5 times above my point value) |
| pilot start | W15 03:11:40 (03:11 to 03:14); W14 03:17:30 (03:16:30 to 03:19) | 03:11:17 | 03:15:17 | W15 hit (23 s early, since the forecast's start came from W13's 198 s build); W14 MISS (2 min 13 s before the range: I added the build's time to a launch time of 03:14 that I assumed, and the launch was 03:12:10, so the start was 03:12:13 + 184 s) |

The 5 to 1 ratio of the extrapolation errors (distance 2 against distance 1) is 3.4 here (5.54e-5 for W15's 2 steps, 1.637e-5 for W14's 1 step); W13's 5.14e-5 was a 2-step build too. W14's pilot end, redone from the true start 03:15:17 and the forecast 2,450 s (2,100 to 2,900): 03:56 (03:50 to 04:04); the 03:58 row had the wrong start.

## W15 scored (converged 03:50:06, ended 03:50:21 UTC, read 03:50 and written 03:52)

| row | forecast (03:09) | actual | verdict |
|---|---|---|---|
| call 1 abs dz | 7e-2 (2e-2 to 3e-1) | 9.99e-2 | hit |
| call 1 abs dDelta | below 1e-10 (0.7), -3.3e-11 expected | -7.41e-11 | hit on the bar; the point value was 2.2 times low (dDelta/F^2 = 2.4e-2, the copy path's c, W13's was 1.2e-2) |
| call 1 abs F after | 8e-10 (1e-10 to 1e-8) | 1.35e-9 | hit |
| call 1 time | 2,200 s (1,800 to 2,600) | 2,080.8 s | hit |
| Newton calls | 1 (0.7) | 1 | hit |
| chord phase | 7 taken (5 to 8), 0 rejected (0.7), 21 s a step | 6 taken, 0 rejected, 20 s a step (1.35e-9, 1.50e-11, 3.28e-15, 4.24e-17, 3.56e-21, 1.34e-23, 9.47e-27) | hit |
| final abs F | 5e-28 (1e-29 to 5e-27) | 9.47e-27 | MISS (1.9 times above the range; below the 1e-26 stop by 5%) |
| Delta - Delta0 | -3.5124e-9 (-3.5114e-9 to -3.5134e-9) | -3.517215e-9 | MISS (4.8e-12 below the point value, 3.8e-12 below the range) |
| walk-check diff to W13 | +4.0e-12 (3.0e-12 to 5.0e-12) | -8.659e-13 | MISS (4.9e-12 below the point value); walk check yes (bar 5e-11), hit |
| pilot wall | 2,500 s (2,200 to 2,900); end 03:53 (03:48 to 04:02) | 2,344 s (03:11:17 to 03:50:21) | hit |

Build plus pilot from the build's start 03:08:16: 2,525 s (not forecast; W13: 2,705 s).
The Delta result as stored: 2.0715292618148063280024880417362973130840451041031. walk_diff.py (new, reads the stored Delta_str of every W*/ json; output in walk_diff.out) gives the walk's differences and the error of the cubic through n-2..n-5 at n, which is the 2-step build's own extrapolation error for Delta:

| point | n 13 (W12) | n 14 (W13) | n 16 (W15) |
|---|---|---|---|
| cubic through n-2..n-5 minus the converged Delta | -2.29e-12 | -2.58e-12 | +1.49e-12 |

The fourth difference of Delta over n 8..14 is 4.2e-13, 5.9e-13, 2.1e-13; the cubic's error at 2 steps is about 5 times it, so +-2.5e-12 would be on the trend; W15's +1.5e-12 has the other sign. W15's Delta is on the smooth curve (the cubic is 1.5e-12 off in 2 steps); the walk check's Delta - Delta0 used the parabola on W13, W12, W11, which amplifies each Delta by up to 10 times and changed by 4.9e-12 against its trend of +2e-12 a step. W14 (n 15, one step from W13), still running, is the next point to tell whether the change belongs to W15 alone. No cause found; not claimed.

## W14 scored (converged 03:53:15, ended 03:53:25 UTC; read 03:53), and forecast for W16 (lane A) and W17 (lane B), written 03:54

W14 (n=15, D 3.01046875, lane A, keep-chart build at lag 1):

| row | forecast (03:09 and 03:12) | actual | verdict |
|---|---|---|---|
| call 1 abs dz | 1.3e-2 (3e-3 to 6e-2) | 2.81e-2 | hit |
| call 1 abs dDelta | below 1e-11, -1.3e-12 expected | -7.71e-12 | hit on the bar; 6 times above the point value (dDelta/F^2 = 2.9e-2) |
| call 1 abs F after | 3e-11 (3e-12 to 5e-10) | 1.75e-10 | hit |
| call 1 time | 2,200 s (1,800 to 2,600) | 2,094 s | hit |
| Newton calls | 1 (0.7) | 1 | hit |
| chord phase | 5 taken (4 to 7), 0 rejected (0.7) | 6 taken, 0 rejected, 13 s a step with lane B's cores idle from 03:50:21 (1.75e-10, 4.39e-13, 1.47e-16, 3.95e-19, 1.15e-22, 3.31e-25, 1.21e-28) | hit |
| final abs F | 3e-28 (1e-29 to 5e-27) | 1.21e-28 | hit |
| Delta - Delta0 | -3.5143e-9 (-3.5133e-9 to -3.5153e-9) | -3.515966e-9 | MISS (1.7e-12 below the point value, 0.7e-12 below the range) |
| walk-check diff to W12 | +4.0e-12 (3.0e-12 to 5.0e-12); walk check yes (0.85) | +2.368e-12; yes | MISS on the diff (0.6e-12 below the range); walk check hit |
| pilot wall | 2,450 s (2,100 to 2,900); end 03:56 (03:50 to 04:04) | 2,288 s; end 03:53:25 | hit |
| total from the launch 03:12:10 | 2,650 s (2,300 to 3,100) | 2,472 s from the build's start 03:12:13 | hit (t5's 2,700 s was 9% high) |

Delta - Delta0 as a function of n (1e-9): n=9 -3.527637, 10 -3.525021, 11 -3.522770, 12 -3.520200, 13 -3.518334, 14 -3.516349, 15 -3.515966, 16 -3.517215. Steps (1e-12): +2.616, +2.251, +2.570, +1.866, +1.985, +0.383, -1.249. Second differences: -0.37, +0.32, -0.70, +0.12, -1.60, -1.63. So W15's change of sign was not W15 alone: W14's step was already +0.38; the steps now fall about 1.6e-12 a point. The two forecasts I made (a step of +2e-12 a point) assumed the earlier steady trend and both missed on that. Delta - Delta0 is 4 times the third difference of Delta (the parabola's error at 2 steps), so the third difference of Delta, about -8.79e-10, has stopped rising. Nothing says why; not claimed.
walk_diff.out (rerun 03:54) now has n=15 too.

Margin of the build's model (B1, bar 4.0000e-04), by point: W13 4.714e-4, W14 4.6409e-4, W15 4.5675e-4; steps -7.31e-6 and -7.34e-6. The next four builds should fall on that line: W16 4.4941e-4, W17 4.4207e-4, and the margin reaches the bar (a B1 FAIL, and the lane then runs the copy start) at W23 (n=24, margin 3.98e-4); W22 (n=23) is the last with 4.05e-4.

Forecast for W16 (n=17, D 3.01040625, lane A, build from points 15, 14, 13, 12 = W14, W13, W12, W11 at lag 2; build started 03:53:25; I had read its sign and zero control lines, rc 1 and rc 1, at 03:54, so those two rows are not scored) and for W17 (n=18, D 3.010375, lane B, from points 16, 15, 14, 13 = W15, W14, W13, W12; started 03:53:52; no line of it read):

| row | W16 | W17 |
|---|---|---|
| keep control | rc 1 with a KEEP: FAIL line (0.95) | all three controls rc 1 with their FAIL lines (0.95) |
| B1, B2, KEEP | pass (0.9); B1 4.494e-4 (4.47e-4 to 4.52e-4) | pass (0.9); B1 4.421e-4 (4.39e-4 to 4.45e-4) |
| build wall with the controls | 185 s (140 to 320); pilot start 03:56:30 (03:55:45 to 03:59) | 185 s (140 to 320); pilot start 03:57 (03:56 to 03:59:30) |
| state 0 abs F | 5.5e-5 (4e-5 to 8e-5) | 5.5e-5 (4e-5 to 8e-5) |
| Newton calls | 1 (0.8) | 1 (0.8) |
| call 1 | abs dz 8e-2 (2e-2 to 3e-1), dDelta -7e-11 (-3e-11 to -1.5e-10), abs F after 1.3e-9 (1e-10 to 1e-8), 2,100 s (1,750 to 2,500) | the same |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7), 20 s a step with both lanes busy | the same |
| final abs F | 3e-28 (3e-29 to 9e-27) | the same |
| Delta - Delta0 | -3.5185e-9 (-3.5210e-9 to -3.5160e-9) | -3.5195e-9 (-3.5230e-9 to -3.5150e-9) |
| walk-check diff to the previous point of the lane | W14: -2.5e-12 (-5.0e-12 to +0.5e-12) | W15: -2.5e-12 (-6.0e-12 to +1.5e-12) |
| walk check yes | 0.97 | 0.97 |
| pilot wall | 2,300 s (2,000 to 2,700) | 2,300 s (2,000 to 2,700) |

The Delta - Delta0 rows continue the last two steps (+0.38, -1.25) with a step of -1.2e-12 for n=17 and -1.0e-12 for n=18; the ranges are wide because the steps' scatter is now +-1e-12.

## W16 and W17 builds scored, written 03:56 (read 03:55:37 for W16's gate and 03:56:06 for W17's)

| row | forecast | W16 (lane A) | W17 (lane B) |
|---|---|---|---|
| controls sign, zero, keep | all rc 1 with their FAIL lines (0.95) | rc 1, 1, 1 with 1 FAIL line each (03:53:40, 03:53:55, 03:54:41); hit (the sign and zero rows were read before the forecast, so they are not scored) | rc 1, 1, 1 (03:54:07, 03:54:23, 03:55:13); hit |
| B1, B2, KEEP | pass (0.9); B1 W16 4.494e-4 (4.47e-4 to 4.52e-4), W17 4.421e-4 (4.39e-4 to 4.45e-4) | pass, 4.4940e-4 on the line; hit | pass, 4.4203e-4 (7.4e-6 below W16's); hit |
| state 0 abs F | 5.5e-5 (4e-5 to 8e-5) | 3.160e-5; MISS (below the range) | 6.195e-5; hit |
| build wall with the controls | 185 s (140 to 320) | 124 s (03:53:25 to 03:55:29; the build proper 48.1 s); MISS (below) | 131 s (03:53:52 to 03:56:03; build proper 49.8 s); MISS (below) |
| pilot start | W16 03:56:30 (03:55:45 to 03:59); W17 03:57 (03:56 to 03:59:30) | 03:55:29; MISS (16 s early) | 03:56:03; hit |

The build wall was forecast from the W14 build (184 s, beside W15's pilot). Possibly the two new builds ran faster because W14's and W15's pilots had ended at 03:53 and 03:50, leaving only the other build beside each; not tested. State 0 abs F of the 2-step builds by point: W13 5.14e-5, W15 5.54e-5, W16 3.16e-5, W17 6.20e-5 (the 1-step W14 1.64e-5). No trend and no cause claimed. W16's builds from points 15, 14, 13, 12 and W17's from 16, 15, 14, 13.

## W16 scored, and forecast for W18 (lane A, n 19) and W19 (lane B, n 20), written 04:36

W16 (n=17, D 3.01040625, lane A, converged 04:35:39, ended 04:35:49 UTC; read 04:36:00). I had read W17's call 1 line and its chord 0 to 4 lines at the same read, so the W18 and W19 call-1 rows below use W17's call 1 (abs dz 7.11e-2, dDelta -5.50e-11, abs F after 8.70e-10, 2,233.7 s); W17's final rows were not read when I wrote this.

| row | forecast (03:54) | actual | verdict |
|---|---|---|---|
| call 1 abs dz | 8e-2 (2e-2 to 3e-1) | 5.06e-2 | hit |
| call 1 dDelta | -7e-11 (-3e-11 to -1.5e-10) | -7.69e-11 | hit |
| call 1 abs F after | 1.3e-9 (1e-10 to 1e-8) | 1.52e-9 | hit |
| call 1 time | 2,100 s (1,750 to 2,500) | 2,212.5 s | hit |
| Newton calls | 1 (0.8) | 1 | hit |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7) | 6 taken, 0 rejected, 13 to 14 s a step | hit |
| final abs F | 3e-28 (3e-29 to 9e-27) | 7.02e-27 | hit, 22% under the top of the range |
| Delta - Delta0 | -3.5185e-9 (-3.5210e-9 to -3.5160e-9) | -3.519495e-9 | hit |
| walk-check diff to W14 | -2.5e-12 (-5.0e-12 to +0.5e-12) | -3.528e-12 | hit |
| walk check yes | 0.97 | yes | hit |
| pilot wall | 2,300 s (2,000 to 2,700) | 2,420 s (03:55:29 to 04:35:49) | hit |

Newton's call 1 moves Delta by dDelta and the chord steps move it back: W16's Delta was 2.0710374621360201 at state 1 and 2.0710374622101453 at the end (+7.4e-11), and W14's moved +7.5e-12 the same way. So dDelta is not a shift of the converged Delta and dDelta/abs F^2 (2.4e-2 at W15, 2.9e-2 at W14, 7.7e-2 at W16) is not a constant. The build's own Delta (the cubic, 2.0710374622129423) differs from the converged one by -2.80e-12, which is the cubic's error (5 times a fourth difference of -5.6e-13 would give it).

Delta - Delta0 (1e-9) by point: n=14 -3.516349, 15 -3.515966, 16 -3.517215, 17 -3.519495; steps (1e-12) +0.383, -1.249, -2.280; second differences -1.63, -1.03. Nothing is claimed about why the steps turned.

Forecast for W18 (n=19, D 3.01034375, from points 17, 16, 15, 14 = W16, W15, W14, W13; its build started 04:35:49; I had not read its lines when this was written) and W19 (n=20, D 3.0103125, from points 18, 17, 16, 15 = W17, W16, W15, W14; it starts when W17's check exists):

| row | W18 | W19 |
|---|---|---|
| controls sign, zero, keep | all rc 1 with their FAIL lines (0.95) | same |
| B1, B2, KEEP | pass (0.9); B1 4.347e-4 (4.33e-4 to 4.36e-4) | pass (0.9); B1 4.273e-4 (4.26e-4 to 4.29e-4) |
| state 0 abs F | 4.5e-5 (2e-5 to 9e-5) | 4.5e-5 (2e-5 to 9e-5) |
| build wall with the controls | 128 s (110 to 250); pilot start 04:38 (04:37:30 to 04:40) | 128 s (110 to 250); pilot start 04:39 (04:38:20 to 04:41) |
| Newton calls | 1 (0.8) | 1 (0.8) |
| call 1 | abs dz 6e-2 (1.5e-2 to 3e-1), dDelta -6.5e-11 (-2.5e-11 to -1.5e-10), abs F after 1.2e-9 (1e-10 to 1e-8), 2,230 s (1,900 to 2,600) | the same |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7), 13 to 20 s a step | the same |
| final abs F | 3e-27 (1e-28 to 3e-26) | the same |
| Delta - Delta0 | -3.5268e-9 (-3.5300e-9 to -3.5245e-9) | -3.5320e-9 (-3.5370e-9 to -3.5280e-9) |
| walk-check diff to the lane's previous point | W16: -7.3e-12 (-10.5e-12 to -4.5e-12) | W17: -9.5e-12 (-13e-12 to -6e-12), taking W17's Delta - Delta0 as -3.5225e-9 |
| walk check yes | 0.97 | 0.97 |
| pilot wall | 2,400 s (2,100 to 2,800); end 05:18 (05:10 to 05:27) | 2,400 s (2,100 to 2,800); end 05:19 (05:11 to 05:28) |

The Delta - Delta0 rows continue the steps with a magnitude that grows by 1e-12 a point (-3.3e-12 at n=18, -4.3e-12 at n=19, -5.3e-12 at n=20); I take W17's Delta - Delta0 to be -3.5225e-9 for the W19 diff row only. The W17 rows forecast at 03:54 (-3.5195e-9, range -3.5230e-9 to -3.5150e-9) are not changed.

## W17 scored, written 04:37 (read 04:36:42 for state 2 and 04:37:09 for the check)

W17 (n=18, D 3.010375, lane B, converged 04:36:40, ended 04:36:50 UTC). Its call 1 and chord 0 to 4 lines were read at 04:36:00, before the W18 and W19 forecast, so those rows are scored but were not unseen when the W18 and W19 rows were written.

| row | forecast (03:54) | actual | verdict |
|---|---|---|---|
| call 1 abs dz | 8e-2 (2e-2 to 3e-1) | 7.11e-2 | hit |
| call 1 dDelta | -7e-11 (-3e-11 to -1.5e-10) | -5.50e-11 | hit |
| call 1 abs F after | 1.3e-9 (1e-10 to 1e-8) | 8.70e-10 | hit |
| call 1 time | 2,100 s (1,750 to 2,500) | 2,233.7 s | hit |
| Newton calls | 1 (0.8) | 1 | hit |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7) | 7 taken, 0 rejected | hit |
| final abs F | 3e-28 (3e-29 to 9e-27) | 1.25e-27 | hit |
| Delta - Delta0 | -3.5195e-9 (-3.5230e-9 to -3.5150e-9) | -3.523865e-9 | MISS (8.7e-13 below the range) |
| walk-check diff to W15 | -2.5e-12 (-6.0e-12 to +1.5e-12) | -6.650e-12 | MISS (0.65e-12 below the range) |
| walk check yes | 0.97 | yes | hit |
| pilot wall | 2,300 s (2,000 to 2,700) | 2,447 s (03:56:03 to 04:36:50) | hit |

Delta - Delta0 (1e-9) by point: n=14 -3.516349, 15 -3.515966, 16 -3.517215, 17 -3.519495, 18 -3.523865; steps (1e-12) +0.383, -1.249, -2.280, -4.370; second differences -1.63, -1.03, -2.09. The two W17 forecasts that missed continued the steps by -1.2e-12 a point, and the step grew by 2.1e-12. The W18 and W19 Delta - Delta0 rows written at 04:36 (-3.5268e-9 and -3.5320e-9) assumed steps of -3.3e-12 and -4.3e-12 from a W17 value of -3.5225e-9; from the real W17 value -3.523865e-9 and the last step (-4.37e-12), repeating that step they would come to -3.5282e-9 and -3.5326e-9. They are not changed, and I score them as written.

## W18 and W19 builds scored, written 04:39 (read 04:38:06 for W18's gate, 04:39:17 for W19's)

| row | forecast (04:36) | W18 (lane A, n 19) | W19 (lane B, n 20) |
|---|---|---|---|
| controls sign, zero, keep | all rc 1 with their FAIL lines (0.95) | rc 1, 1, 1 (04:36:05, 04:36:21, 04:37:04); hit | rc 1, 1, 1 (04:37:05, 04:37:20, 04:38:07); hit |
| B1, B2, KEEP | pass (0.9); B1 W18 4.347e-4 (4.33e-4 to 4.36e-4), W19 4.273e-4 (4.26e-4 to 4.29e-4) | pass, 4.3465e-4; hit | pass, 4.2726e-4; hit |
| state 0 abs F | 4.5e-5 (2e-5 to 9e-5) | 4.765e-5 (state 0 line 4.76e-5 at 04:38:19); hit | 5.357e-5; hit |
| build wall with the controls | 128 s (110 to 250) | 120 s (build proper 44.5 s); hit | 138 s (build proper 60.7 s); hit |
| pilot start | W18 04:38 (04:37:30 to 04:40); W19 04:39 (04:38:20 to 04:41) | 04:37:49; hit | 04:39:08; hit |

2-step build state 0 abs F by point: W13 5.14e-5, W15 5.54e-5, W16 3.16e-5, W17 6.20e-5, W18 4.77e-5, W19 5.36e-5. B1 margin by point (1e-4): W16 4.4940, W17 4.4203, W18 4.3465, W19 4.2726; steps -7.37e-6, -7.38e-6, -7.39e-6.

## Second W19 forecast, written 05:18:43 (W18's check read at 05:18:18; W19's state 2 and check not read)

W18 (n=19) Delta - Delta0 is -3.532417e-9, 2.4e-12 below the forecast range (-3.5300e-9) written at 04:36. The steps (1e-12) n 15 to 19 are +0.383, -1.249, -2.280, -4.370, -8.552: since n=16 each step is 1.83, 1.92, 1.96 times the one before. Hypothesis: the step doubles at each point. Test on W19 (n=20): step -17.1e-12, so Delta - Delta0 -3.5495e-9 (-3.5450e-9 to -3.5540e-9), probability 0.6 (the 04:36 forecast, -3.5320e-9 with range -3.5370e-9 to -3.5280e-9, stands and is scored as written). W19's walk-check diff to W17 then is -25.6e-12 (-21e-12 to -30e-12), under the bar 5e-11. For W20 (n=21) the doubled step is -34.2e-12 and its diff to W18 is -51.3e-12, over the bar: if the hypothesis holds W20 fails its walk check (probability 0.5 given the hypothesis). No cause is claimed for the doubling.

## Forecast for W20 (lane A, n 21) and W21 (lane B, n 22), written 05:20:15

Written after W19's check (05:19:44) was read and before W20's or W21's gate line. W20's build (points 19, 18, 17, 16 = W18, W17, W16, W15) started 05:18:14 and its three controls had exited 1 by 05:19:32 (read at 05:19:53, so the controls row of W20 is not scored). W21's build (points 20, 19, 18, 17 = W19, W18, W17, W16) started 05:19:44.

| row | W20 | W21 |
|---|---|---|
| controls sign, zero, keep | all rc 1 with their FAIL lines (0.95) | same |
| B1, B2, KEEP | pass (0.9); B1 4.199e-4 (4.18e-4 to 4.21e-4) | pass (0.9); B1 4.125e-4 (4.11e-4 to 4.14e-4) |
| state 0 abs F | 5e-5 (2.5e-5 to 1e-4) | 5e-5 (2.5e-5 to 1e-4) |
| build wall with the controls | 130 s (110 to 250); pilot start 05:20:25 (05:19:55 to 05:22) | 130 s (110 to 250); pilot start 05:21:55 (05:21:20 to 05:24) |
| Newton calls | 1 (0.8) | 1 (0.8) |
| call 1 | abs dz 9e-2 (2e-2 to 3e-1), dDelta -6e-11 (-2.5e-11 to -1.5e-10), abs F after 7e-10 (1e-10 to 1e-8), 2,210 s (1,900 to 2,600) | the same |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7) | the same |
| final abs F | 3e-27 (1e-28 to 3e-26) | the same |
| Delta - Delta0 | -3.5510e-9 (-3.5470e-9 to -3.5550e-9) | -3.5610e-9 (-3.5550e-9 to -3.5670e-9) |
| walk-check diff to the lane's previous point | W18: -18.6e-12 (-14.6e-12 to -22.6e-12) | W19: -19.6e-12 (-13e-12 to -26e-12) |
| walk check yes | 0.93 | 0.93 |
| pilot wall | 2,430 s (2,100 to 2,800); end 06:01 (05:53 to 06:10) | 2,430 s (2,100 to 2,800); end 06:02 (05:54 to 06:11) |

The Delta - Delta0 rows take the step to be -9.5e-12 at n=21 and -10e-12 at n=22 (W19's was -9.03e-12 after -8.55e-12). The doubling hypothesis of 05:18 is dropped (see the W19 scoring).

## W18 and W19 scored, written 05:20 (W18 read at 05:18:18, W19 at 05:19:53)

| row | forecast (04:36) | W18 (n 19, lane A) | W19 (n 20, lane B) | verdict |
|---|---|---|---|---|
| call 1 abs dz | 6e-2 (1.5e-2 to 3e-1) | 9.37e-2 | 9.36e-2 | hit, hit |
| call 1 dDelta | -6.5e-11 (-2.5e-11 to -1.5e-10) | -5.58e-11 | -6.56e-11 | hit, hit |
| call 1 abs F after | 1.2e-9 (1e-10 to 1e-8) | 4.70e-10 | 9.03e-10 | hit, hit |
| call 1 time | 2,230 s (1,900 to 2,600) | 2,200.3 s | 2,213.6 s | hit, hit |
| Newton calls | 1 (0.8) | 1 | 1 | hit, hit |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7) | 6 taken, 0 rejected | 7 taken, 0 rejected | hit, hit |
| final abs F | 3e-27 (1e-28 to 3e-26) | 9.88e-27 | 5.93e-28 | hit, hit |
| Delta - Delta0 | W18 -3.5268e-9 (-3.5300e-9 to -3.5245e-9); W19 -3.5320e-9 (-3.5370e-9 to -3.5280e-9) | -3.532417e-9 | -3.541449e-9 | MISS (2.4e-12 below), MISS (4.4e-12 below) |
| second W19 forecast (05:18:43), doubling of the step | -3.5495e-9 (-3.5450e-9 to -3.5540e-9), probability 0.6 | | -3.541449e-9 | MISS: the step was -9.03e-12 (ratio 1.06), not -17.1e-12; the doubling hypothesis is dropped |
| walk-check diff | W18 to W16: -7.3e-12 (-10.5e-12 to -4.5e-12); W19 to W17: -9.5e-12 (-13e-12 to -6e-12) | -12.92e-12 | -17.58e-12 | MISS (2.4e-12 beyond), MISS (4.6e-12 beyond); the doubling forecast of the diff (-25.6e-12) also MISS |
| walk check yes | 0.97 | yes | yes | hit, hit |
| pilot wall | 2,400 s (2,100 to 2,800) | 2,424 s (04:37:49 to 05:18:13) | 2,436 s (04:39:08 to 05:19:44) | hit, hit |
| end time | W18 05:18 (05:10 to 05:27); W19 05:19 (05:11 to 05:28) | 05:18:13 | 05:19:44 | hit, hit |

Delta - Delta0 (1e-9) by point: n=14 -3.516349, 15 -3.515966, 16 -3.517215, 17 -3.519495, 18 -3.523865, 19 -3.532417, 20 -3.541449. Steps (1e-12): +0.383, -1.249, -2.280, -4.370, -8.552, -9.032; ratios from n=17 on 1.92, 1.96, 1.06. The three forecast misses of this scoring all lie on the same side: the steps were larger than I took them to be.

The cubic's error in the builds (build Delta minus converged Delta, 1e-12): W16 +2.80, W17 +5.10, W18 +10.74, W19 +11.02 (W14 +0.24, 1-step). A 2-step cubic's error is 5 times the fourth difference of Delta, so the fourth difference is about 0.56, 1.0, 2.1, 2.2 (1e-12) at those points; it was 0.2 to 0.6 at n 10 to 14. It has grown by 4 times since n=17. No cause is claimed.

The build's state 0 abs F did not follow it: 3.16e-5, 6.20e-5, 4.77e-5, 5.36e-5 for W16 to W19.

## W20 and W21 builds and state 0 scored, written 05:29 (read at 05:24:12)

| row | forecast (05:20:15) | W20 | W21 | verdict |
|---|---|---|---|---|
| controls sign, zero, keep | all rc 1 with their FAIL lines | not scored (read before the forecast) | rc 1, rc 1, rc 1, one FAIL line each | W21 hit |
| B1, B2, KEEP | pass; B1 W20 4.199e-4 (4.18e-4 to 4.21e-4), W21 4.125e-4 (4.11e-4 to 4.14e-4) | 4.1986e-4, pass | 4.1245e-4, pass | hit, hit |
| state 0 abs F | 5e-5 (2.5e-5 to 1e-4) | 3.10e-5 | 5.05e-5 | hit, hit |
| build wall with the controls | 130 s (110 to 250) | 123 s (05:18:14 to 05:20:17) | 160 s (05:19:44 to 05:22:24) | hit, hit |
| pilot start | W20 05:20:25 (05:19:55 to 05:22); W21 05:21:55 (05:21:20 to 05:24) | 05:20:17 | 05:22:24 | hit, hit |

The cubic's error did not show in the state 0 abs F again (3.10e-5 and 5.05e-5, against 5.36e-5 at W19). The calls, chord, Delta - Delta0 and diff rows of the 05:20:15 forecast are unscored until the runs end (about 06:01 and 06:02).

## Forecast for W19_newchart (D 3.0103125, n = 20), written 05:29, before its build exists

The job: t5's order received after the 05:20:45 report, a fresh-chart solve of W19 made the way W13_newchart was. Build: `build_start.sh` without `KEEP`, so `march_rn.py --build` without `--keep_chart` (h and h' designed afresh on the predicted state, the plan made again), from W17, W16, W15, W14 (Z1 to Z4), `--delta0 quad --hold_k 0 --z4`, sign and zero controls first, in the worktree choptuik-1153q (d069412f). W13_newchart's build ran at 6e2e7554; `git diff 6e2e7554 d069412f -- hp/i1153` changes the build only on the `--keep_chart` branches and a log helper, and the pilot only in a docstring, so the non-keep path is the same code. Pilot: `pjo_d.sh` with the lane's flags (`--tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30`, 10 threads, no `--D` or `--Delta0`). Where it runs: mm5 has no idle core (top at 05:28: 99% user, 0.0% idle, load 39 on 18 cores; two pilots at about 6 cores each), so in lane B after W21 (about 06:02), not as a third job.

| row | forecast |
|---|---|
| controls sign, zero | both rc 1 with a B1: FAIL line (0.95) |
| fresh design margin (B1, B2) | pass (0.9); 5.9e-4 (5.5e-4 to 6.3e-4); W13_newchart had 5.928e-4 |
| state 0 abs F | 3e-4 (8e-5 to 1e-3); W13_newchart had 3.417e-4; above 1e-3 fails the gate and the job does not run (0.1) |
| plan | 2,081 tilted steps (1,900 to 2,300), the figure of W13_newchart |
| build wall with the controls | 150 s (100 to 300) |
| Newton calls | 1 (0.8) |
| chord phase | 7 taken (5 to 9), 0 rejected (0.7) |
| final abs F | 3e-27 (1e-29 to 3e-26) |
| pilot wall | 2,340 s (2,100 to 2,900) |
| Delta(W19_newchart) - Delta(W19) | +4.40e-9 (+4.30e-9 to +4.60e-9) |
| Delta - Delta0 of W19_newchart, Delta0 the walk check's parabola for n = 20 | +8.6e-10 (+7.6e-10 to +1.06e-9); W13_newchart had +8.587e-10 |
| P(difference above 4.5e-9) | 0.2 |
| P(difference between 4.30e-9 and 4.45e-9) | 0.6 |

Reading of the number, set down before the run. Over n = 14 to 20 the kept chart's Delta - Delta0 moved by -2.5e-11 in all (-3.516349e-9 to -3.541449e-9). Against the pre-switch trend (steps about +1.9e-12 a point) it has fallen short by 3.7e-11 in all (shortfalls 1.5, 3.1, 4.2, 6.3, 10.5, 10.9 e-12 at n = 15 to 20). If that shortfall is the aging chart's effect and the fresh chart stays on the trend, the difference is 4.375e-9 + 0.037e-9 = 4.41e-9. If the chart is not the cause (the growth is in the solution), the fresh chart shows the same growth and the difference stays at 4.375e-9 apart from a smooth drift of the offset. The two readings differ by 3.7e-11, which is 0.8% of the offset. The offset can drift smoothly by more than that between n = 14 and n = 20 (the margin falls 1.6% a point), and W13_newchart is the only other fresh point. So a difference between 4.30e-9 and 4.45e-9 does not separate the readings. Only a value outside that band says something: above 4.5e-9, the chart's effect has grown by more than the whole shortfall; below 4.30e-9, it has shrunk.

## Forecast for W22 (lane A, D 3.01021875, n = 23), written 06:00, before its build output is read

The build started 06:00:17 (lane A, points 21, 20, 19, 18 = W20, W19, W18, W17, `--keep_chart`); I had not read any of its output when this was written. Walk-check reference: W20 (n = 21). Delta - Delta0 history in 1e-9: n18 -3.523865, n19 -3.532417, n20 -3.541449, n21 -3.553416; steps (1e-12) -4.37, -8.55, -9.03, -11.97.

| row | forecast |
|---|---|
| controls sign, zero, keep | all rc 1 with their FAIL lines (0.95) |
| B1, B2, KEEP | pass (0.9); B1 4.05e-4 (4.03e-4 to 4.07e-4); the bar is 4.0e-4, so a margin under it falls back to the copy start |
| state 0 abs F | 5e-5 (2.5e-5 to 1.2e-4) |
| build wall with the controls | 140 s (110 to 250) |
| pilot start | 06:02:40 (06:02:10 to 06:05) |
| Newton calls | 1 (0.85) |
| call 1 | abs dz 1e-1 (3e-2 to 3e-1); dDelta -7e-11 (-1.5e-10 to -2.5e-11); abs F after 5e-10 (1e-10 to 1e-8); 2,250 s (1,900 to 2,800) |
| chord phase | 6 taken (4 to 8), 0 rejected (0.85) |
| final abs F | 1e-27 (1e-29 to 1e-26) |
| Delta - Delta0 | -3.5834e-9 (-3.5720e-9 to -3.6000e-9); step to n = 22 about -14e-12, to n = 23 about -16e-12 |
| diff to W20 (the check) | -30e-12 (-22e-12 to -50e-12); walk check yes (0.85) |
| end of the run | 06:43 (06:38 to 06:55) |

## W20 and W21 scored, and W22's build and state 0, written 06:02 (W20 read at 06:00:27, W21 at 06:02:17, W22 gate at 06:02:12 and state 0 at 06:02:23)

| row | forecast (05:20:15) | W20 (n 21, lane A) | W21 (n 22, lane B) | verdict |
|---|---|---|---|---|
| Newton calls | 1 (0.8) | 1 | 1 | hit, hit |
| call 1 abs dz | 9e-2 (2e-2 to 3e-1) | 7.79e-2 | 9.94e-2 | hit, hit |
| call 1 dDelta | -6e-11 (-1.5e-10 to -2.5e-11) | -4.78e-11 | -6.26e-11 | hit, hit |
| call 1 abs F after | 7e-10 (1e-10 to 1e-8) | 3.52e-10 | 7.17e-10 | hit, hit |
| call 1 time | 2,210 s (1,900 to 2,600) | 2,161.0 s | 2,175.5 s | hit, hit |
| chord phase | 6 taken (5 to 8), 0 rejected (0.7) | 6 taken, 0 rejected | 6 taken, 0 rejected | hit, hit |
| final abs F | 3e-27 (1e-28 to 3e-26) | 5.14e-28 | 4.77e-27 | hit, hit |
| Delta - Delta0 | W20 -3.5510e-9 (-3.5470e-9 to -3.5550e-9); W21 -3.5610e-9 (-3.5550e-9 to -3.5670e-9) | -3.553416e-9 | -3.565181e-9 | hit, hit |
| walk-check diff | W20 -18.6e-12 (-14.6e-12 to -22.6e-12); W21 -19.6e-12 (-13e-12 to -26e-12) | -21.00e-12 | -23.73e-12 | hit, hit |
| walk check yes (0.93) | | yes | yes | hit, hit |
| pilot wall | 2,430 s (2,100 to 2,800) | 2,399 s | 2,386 s | hit, hit |
| end of the run | W20 06:01 (05:53 to 06:10); W21 06:02 (05:54 to 06:11) | 06:00:16 | 06:02:10 | hit, hit |

The steps of Delta - Delta0 (1e-12): n = 20 -9.03, n = 21 -11.97, n = 22 -11.77. The forecast step for n = 21 and 22 was -9.5 and -10; both came out larger and the diffs sit at the lower side of their ranges.

W22 (written 06:00): controls sign, zero, keep rc 1 with their FAIL lines (hit). B1 and B2 4.0503e-4 (forecast 4.05e-4, 4.03e-4 to 4.07e-4), KEEP pass (hit). State 0 abs F 4.248e-5 (forecast 5e-5, 2.5e-5 to 1.2e-4; hit). Build wall with the controls 126 s, 06:00:17 to 06:02:23 (forecast 140 s, 110 to 250; hit). Pilot start 06:02:23 (forecast 06:02:40, 06:02:10 to 06:05; hit). The B1 margin is 0.5e-5 above the bar 4.0e-4. At 7.3e-6 a point the margin at n = 24 (lane B's W23) is forecast at 3.98e-4 and at n = 25 (lane A's W24) at 3.90e-4, both under the bar, so those builds fall back to the copy start by design.

## Forecast for W24 (lane A, D 3.01015625, n = 25), written 06:42, before its build output is read

The build started 06:41:41 (lane A, points 23, 22, 21, 20 = W22, W21, W20, W19, `--keep_chart`); I had not read any of its output when this was written. W22 is converged (walk check yes, diff -25.35e-12, wall 2,358 s; read 06:41:41; it is scored below with W19_newchart). Converged margins (1e-4): n21 4.199, n22 4.125, n23 4.050. Delta - Delta0 history in 1e-9: n21 -3.553416, n22 -3.565181, n23 -3.578766; steps (1e-12) -11.97, -11.77, -13.59.

| row | forecast |
|---|---|
| controls sign, zero | rc 1 with their FAIL lines (0.95) |
| B1 on the predicted state | 3.90e-4 (3.87e-4 to 3.93e-4); P(below the 4.0e-4 bar) 0.95 |
| gate | BUILD no (0.95), and the lane falls back to the copy start from W22's state, by design |
| pilot start | 06:43:20 (06:42:50 to 06:46) |
| copy start state 0 abs F | 3e-2 (5e-3 to 2e-1); W12's copy start (two points ahead) had 4.11e-2 |
| Newton calls | 4 (3 to 6); W12 took 4 calls and 6,082 s |
| pilot wall | 5,400 s (3,600 to 7,500), end 08:14 (07:45 to 09:00) |
| Delta - Delta0 | -3.6103e-9 (-3.6000e-9 to -3.6250e-9) |
| diff to W22 (the check) | -31.5e-12 (-25e-12 to -42e-12); walk check yes (0.85) |

## Forecast for W16_newchart (D 3.01040625, n = 17), written 06:43, before its build exists

Released by t5's band rule: W19_newchart minus W19 = +4.472497e-9, outside 4.30e-9 to 4.45e-9 (read 06:42:15; scored below). The job is the same as W19_newchart at n = 17: `build_start.sh` without `KEEP`, from points 15, 14, 13, 12 = W14, W13, W12, W11, the pilot with the same flags, in lane B's slot (lane B stays stopped until t5 answers). Offset history (fresh chart minus kept chart): n = 14 +4.375e-9 (W13_newchart), n = 20 +4.4725e-9, so +9.7e-11 in 6 points. The kept chart's cumulative shortfall against the pre-switch trend was 8.8e-12 at n = 17 of 3.65e-11 at n = 20.

| row | forecast |
|---|---|
| controls sign, zero | both rc 1 with a B1: FAIL line (0.95) |
| fresh design margin (B1, B2) | pass (0.9); 5.93e-4 (5.6e-4 to 6.3e-4); W13_newchart 5.928e-4, W19_newchart 5.940e-4 |
| state 0 abs F | 4.3e-4 (1e-4 to 1e-3); W13_newchart 3.417e-4, W19_newchart 5.183e-4 |
| plan | 2,075 tilted steps (1,900 to 2,300); W13_newchart 2,081, W19_newchart 2,068 |
| build wall with the controls | 135 s (100 to 300) |
| Newton calls | 1 (0.8) |
| chord phase | 8 taken (5 to 10), 0 rejected (0.7) |
| final abs F | 3e-27 (1e-29 to 3e-26) |
| pilot wall | 2,300 s (2,050 to 2,900) |
| Delta(W16_newchart) - Delta(W16) | +4.41e-9 (+4.38e-9 to +4.48e-9); P(inside 4.30e-9 to 4.45e-9) 0.7; P(above 4.4725e-9) 0.1; P(below 4.375e-9) 0.1 |

Reading of the number, set down before the run. Three shapes of the offset between n = 14 and 20 predict different values at n = 17: linear in n, 4.4236e-9; proportional to the kept chart's cumulative shortfall, 4.398e-9; all of the growth before n = 17, 4.4725e-9; none of it before n = 17, 4.375e-9. A value within 1.5e-11 of the linear one (4.409e-9 to 4.439e-9) says the offset drifts smoothly, with no onset at n = 15. At or below 4.40e-9 it says the growth is concentrated at n = 18 to 20; at or above 4.46e-9, at n = 15 to 17, near the break in the walk's steps. The offset is the difference of two charts' truncation errors, not the walk's error; it does not by itself say which chart is closer to the exact Delta.

## W19_newchart, W22 and W24's build scored, written 06:44 (W19_newchart read at 06:42:15, W22 at 06:41:41, W24's build at 06:43:53)

| row | forecast (05:29) | W19_newchart | verdict |
|---|---|---|---|
| controls sign, zero | both rc 1 with a B1: FAIL line (0.95) | rc 1, rc 1 | hit |
| fresh design margin (B1, B2) | pass (0.9); 5.9e-4 (5.5e-4 to 6.3e-4) | 5.9400e-4, pass | hit |
| state 0 abs F | 3e-4 (8e-5 to 1e-3) | 5.183e-4 | hit |
| plan | 2,081 tilted steps (1,900 to 2,300) | 2,068 | hit |
| build wall with the controls | 150 s (100 to 300) | 132 s (06:02:12 to 06:04:24) | hit |
| Newton calls | 1 (0.8) | 1 | hit |
| chord phase | 7 taken (5 to 9), 0 rejected (0.7) | 8 taken, 0 rejected | hit |
| final abs F | 3e-27 (1e-29 to 3e-26) | 1.14e-27 | hit |
| pilot wall | 2,340 s (2,100 to 2,900) | 2,263 s (call 1 2,059 s) | hit |
| Delta(W19_newchart) - Delta(W19) | +4.40e-9 (+4.30e-9 to +4.60e-9) | +4.472497e-9 | hit |
| Delta - Delta0 of W19_newchart | +8.6e-10 (+7.6e-10 to +1.06e-9) | +9.310e-10 | hit |
| P(above 4.5e-9), 0.2 | | no | |
| P(between 4.30e-9 and 4.45e-9), 0.6 | | no, 2.25e-11 above the top | miss |

Call 1 of W19_newchart moved Delta by +1.32e-9 with abs dz 1.05 and left abs F 1.47e-7; there was no forecast row for it.

The band rule fired: +4.472497e-9 is outside 4.30e-9 to 4.45e-9, so W16_newchart is released and lane B stays stopped (chain7 exit 2, W19_newchart_outside_band.txt). The offset (fresh chart minus kept chart) was +4.375e-9 at n = 14 and is +4.472497e-9 at n = 20, a growth of +9.7e-11. The kept chart's cumulative shortfall against the pre-switch trend over n = 15 to 20 is 3.65e-11, so the offset grew 2.7 times as much. If the kept chart's error were all of the shortfall and the fresh chart stayed on the trend, the offset would have grown by 3.65e-11, to about 4.412e-9. The check line of W19_newchart in check.txt reads no by construction (it compares to W18, two points back in the kept lane).

W22 (lane A, n 23), forecast written 06:00:

| row | forecast | W22 | verdict |
|---|---|---|---|
| Newton calls | 1 (0.85) | 1 | hit |
| call 1 | abs dz 1e-1 (3e-2 to 3e-1); dDelta -7e-11 (-1.5e-10 to -2.5e-11); abs F after 5e-10 (1e-10 to 1e-8); 2,250 s (1,900 to 2,800) | 8.98e-2; -6.02e-11; 3.76e-10; 2,162.1 s | hit |
| chord phase | 6 taken (4 to 8), 0 rejected (0.85) | 6 taken, 0 rejected | hit |
| final abs F | 1e-27 (1e-29 to 1e-26) | 2.00e-27 | hit |
| Delta - Delta0 | -3.5834e-9 (-3.5720e-9 to -3.6000e-9) | -3.578766e-9 | hit |
| diff to W20 | -30e-12 (-22e-12 to -50e-12); walk check yes (0.85) | -25.35e-12; yes | hit |
| end of the run | 06:43 (06:38 to 06:55) | 06:41:41 (2,358 s) | hit |

Steps of Delta - Delta0 (1e-12): n = 21 -11.97, n = 22 -11.77, n = 23 -13.59.

W24's build (forecast 06:42, written before its output was read): controls sign and zero rc 1 (hit); B1 on the predicted state 3.9014e-4 (forecast 3.90e-4, 3.87e-4 to 3.93e-4; hit), under the bar (hit); the gate said BUILD no (hit), with the reason "control keep did not fail at KEEP: (rc 1)" since the keep control fails at B1 first. Pilot start 06:42:25 (forecast 06:43:20, 06:42:50 to 06:46; miss, early: the failed gate skipped the state 0 evaluation of the build, which I had counted). Copy start state 0 abs F 4.33e-2 (forecast 3e-2, 5e-3 to 2e-1; hit). The calls, wall, Delta - Delta0 and diff rows are unscored until the run ends (about 08:15).

## Forecast for W23 (lane B, D 3.0101875, n = 24), written 07:26, before its build output is read

chain9 started lane_b4.sh B 10 24 at about 07:25:3x, so the lane's build may already be running; I have read none of its output (probe_stop.txt, lane_B5.out, W23/).

| Row | Forecast | Range |
|---|---|---|
| keep-chart build | BUILD no (B1 falls under 4.0e-4), P 0.9; reason string "control keep did not fail at KEEP: (rc 1)" P 0.8 | |
| B1 margin of the predicted state | 3.976e-4 (midpoint of n23 4.0503e-4 and n25 3.9014e-4) | 3.95e-4 to 4.00e-4 |
| pilot start (copy start from W21) | 07:26:15 | 07:25:50 to 07:27:30 |
| state 0 \|F\| of the copy start | 4.3e-2 | 4.0e-2 to 4.6e-2 |
| Newton calls | 4 | 3 to 6 |
| wall | 5,400 s | 3,600 s to 7,500 s |
| end | 08:57 | 08:30 to 09:40 |
| Delta - Delta0 | -3.5938e-9 | -3.5900e-9 to -3.5970e-9 |
| diff to W21 (n22) | -28.6e-12 | -24e-12 to -36e-12 |
| walk check | yes (P 0.85) | |

Basis: the margin falls 7.4e-6 a point, the Delta - Delta0 steps were -11.97, -11.77, -13.59 e-12 at n21 to n23 and I take -15e-12 for n24.
Machine: W24 (call 2 since 07:18) and W23 share it, two pilots of 10 threads, so calls take about 2,080 s as W24's call 1 did.

## W16_newchart (D 3.01040625, n = 17) scored, written 07:26

| Row | Forecast | Actual | |
|---|---|---|---|
| build margin B1/B2 | 5.93e-4 | 5.9243e-4 | hit |
| state 0 \|F\| | 4.3e-4 (1e-4 to 1e-3) | 3.954e-4 | hit |
| plan steps | 2,075 (1,900 to 2,300) | 2,058 | hit |
| build wall | 135 s | 101 s (build line), 151 s with controls | miss on the line, near on the total |
| Newton calls | 1 | 1 (call 1 2,046 s, |F| 3.95e-4 to 1.04e-7) | hit |
| chord steps | 8 (5 to 10), 0 rejected | 8 taken, 0 rejected | hit |
| final \|F\| | 3e-27 | 2.91e-28 | miss by 10 |
| pilot wall | 2,300 s (2,050 to 2,900) | 2,328 s | hit |
| W16_newchart minus W16 | +4.41e-9 (+4.38e-9 to +4.48e-9) | +4.579718e-9 | miss, 1.0e-10 above the range |
| inside t5's band 4.30e-9 to 4.45e-9 | P 0.7 | no (above) | miss |
| above 4.4725e-9 | P 0.1 | yes | miss |

Reading rules (written 06:43): linear 4.4236e-9, shortfall-proportional 4.398e-9, early 4.4725e-9, late 4.375e-9. The actual value lies above all four, by 1.56e-10, 1.82e-10, 1.07e-10 and 2.05e-10. None fits. The rules assumed a monotone offset; the three offsets are non-monotone: n14 +4.375e-9, n17 +4.580e-9, n20 +4.4725e-9.

## W23's build and start scored, written 07:27

| Row | Forecast | Actual | |
|---|---|---|---|
| BUILD | no, P 0.9 | no | hit |
| reason string | "control keep did not fail at KEEP: (rc 1)", P 0.8 | same | hit |
| B1 margin of the predicted state | 3.976e-4 (3.95e-4 to 4.00e-4) | 3.9759e-4 | hit |
| pilot start (copy start from W21) | 07:26:15 (07:25:50 to 07:27:30) | 07:26:34 | hit |
| state 0 \|F\| | 4.3e-2 (4.0e-2 to 4.6e-2) | 4.31e-2 | hit |

The calls, wall, end, Delta - Delta0, diff and walk check rows are unscored until W23 ends. Its Newton call 1 started 07:27:18.

## W24 (lane A, D 3.01015625, n = 25) scored, written 08:38

Converged 08:34:10 from the copy start (W22), Delta 2.0670856329631065606802690753391848771072796138545, |F| 3.23e-28.

| Row | Forecast | Actual | |
|---|---|---|---|
| BUILD | no | no ("control keep did not fail at KEEP: (rc 1)") | hit |
| Newton calls | 4 (3 to 6) | 3 solves, numbered 1, 2 and 4 in the log (the chord phase after call 2 took the number 3; 1 taken, 1 rejected) | in range |
| wall | 5,400 s (3,600 to 7,500) | 6,705 s (calls 2,079 s, 1,982 s, 2,177 s) | in range, 24% above the point value |
| end | 08:14 (07:45 to 09:00) | 08:34:10 | in range |
| chord steps after the last call | not forecast | 6 taken, 0 rejected | |
| Delta - Delta0 | -3.6103e-9 (-3.6000e-9 to -3.6250e-9) | -3.603124e-9 | hit |
| diff to W22 | -31.5e-12 (-25e-12 to -42e-12) | -24.36e-12 | miss, 0.6e-12 outside the range |
| walk check | yes (P 0.85) | yes, bar 50e-12 | hit |

The walk-check diffs (e-12) are W20 -21.00, W21 -23.73, W22 -25.35 and W24 -24.36: the first fall since W18. The Delta - Delta0 step per point from n23 to n25 is -12.2e-12 against -13.59e-12 at n23, so the growth of the steps I had assumed (-15e-12) did not continue.
W23's forecast (-3.5938e-9, diff -28.6e-12) was written at 07:26 on that growth and stays as written.

## Forecast for W25 (lane B, D 3.010125, n = 26) and W26 (lane A, D 3.01009375, n = 27), written 08:38, before either build exists

W23 (n24) has not ended (call 2 done 08:37:31, a chord phase 1 taken and 1 rejected at |F| 2.5e-7, call 4 started about 08:38:50, due about 09:10), and both lanes wait for it, so both builds start at its end, 4 threads each.
W25 builds from points 24, 23, 22, 21 and its copy start is W23; W26 builds from points 25, 24, 23, 22 and its copy start is W24.

| Row | W25 (n26) | W26 (n27) |
|---|---|---|
| BUILD | no (B1 under 4.0e-4), P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | same |
| B1 margin of the predicted state | 3.827e-4 (3.80e-4 to 3.85e-4) | 3.753e-4 (3.72e-4 to 3.78e-4) |
| build to pilot start | 70 s (45 s to 130 s) after W23's end | same |
| state 0 \|F\| of the copy start | 4.3e-2 (4.0e-2 to 4.6e-2) | 4.3e-2 (4.0e-2 to 4.6e-2) |
| Newton solves | 3 (2 to 4), P 0.6 for 3 | same |
| wall, two pilots running together | 6,600 s (5,400 s to 7,800 s) | 6,600 s (5,400 s to 7,800 s) |
| Delta - Delta0 | -3.6153e-9 (-3.6100e-9 to -3.6210e-9) | -3.6277e-9 (-3.6200e-9 to -3.6360e-9) |
| diff to the lane's previous point | -24.4e-12 (-18e-12 to -32e-12), to W23 | -24.5e-12 (-17e-12 to -33e-12), to W24 |
| walk check | yes (P 0.85) | yes (P 0.85) |

Basis: W24's Delta - Delta0 step per point from n23 to n25, -12.2e-12, carried on from n25 (-3.603124e-9), with the n26 and n27 uncertainty growing by about 2e-12 a point.

## W23 (lane B, D 3.0101875, n = 24) scored, written 09:04

Converged 09:03:35 from the copy start (W21), Delta 2.0675813147787512567815632998508896542418369197310, |F| 2.33e-27.

| Row | Forecast | Actual | |
|---|---|---|---|
| BUILD, reason, B1 margin, pilot start, state 0 \|F\| | scored 07:27 | all hit | hit |
| Newton solves | 4 (3 to 6) | 3, numbered 1, 2 and 4 in the log (calls 2,154 s, 1,992 s and 1,346 s; the chord phase after call 2 took 1 step and rejected 1) | in range |
| wall | 5,400 s (3,600 to 7,500) | 5,821 s | in range, 8% above |
| end | 08:57 (08:30 to 09:40) | 09:03:35 | in range |
| Delta - Delta0 | -3.5938e-9 (-3.5900e-9 to -3.5970e-9) | -3.591464e-9 | hit |
| diff to W21 (n22) | -28.6e-12 (-24e-12 to -36e-12) | -26.28e-12 | hit |
| walk check | yes (P 0.85) | yes, bar 50e-12 | hit |

Call 4 took 1,346 s, not about 2,100 s: W23 ran alone on the machine from 08:34 (W24 had ended), and the call time falls from about 2,100 s with two pilots to 1,350 s with one.
The Delta - Delta0 steps per point are n22 to n23 -13.59e-12, n23 to n24 -12.70e-12, n24 to n25 -11.66e-12: they now fall by about 1e-12 a point, where W23's and W25/W26's forecasts assumed they stayed at -15e-12 and -12.2e-12.
The walk-check diffs (e-12), by n: W20 (n21) -21.00, W21 (n22) -23.73, W22 (n23) -25.35, W23 (n24) -26.28, W24 (n25) -24.36.

## W25 and W26 builds and starts scored, written 09:05

| Row | W25 forecast | W25 actual | W26 forecast | W26 actual |
|---|---|---|---|---|
| BUILD, reason string | no, "control keep did not fail at KEEP: (rc 1)" | same | same | same |
| B1 margin | 3.827e-4 (3.80e-4 to 3.85e-4) | 3.8268e-4 | 3.753e-4 (3.72e-4 to 3.78e-4) | 3.7521e-4 |
| pilot start after W23's end (09:03:35) | 70 s (45 s to 130 s) | 45 s (09:04:20) | 70 s (45 s to 130 s) | 55 s (09:04:30) |
| state 0 \|F\| | 4.3e-2 (4.0e-2 to 4.6e-2) | 4.35e-2 | 4.3e-2 (4.0e-2 to 4.6e-2) | 4.37e-2 |

All hit. The calls, wall, Delta - Delta0, diff and walk-check rows stay unscored until the runs end; both Newton call 1s started 09:04:51 (W25) and 09:05:00 (W26).

## Forecast for W27 (lane B, D 3.0100625, n = 28), written 11:01:17, before its build output is read

W25 (n26) converged at 11:00:43 and lane B's W27 build began then (builds from points 26, 25, 24, 23; copy start W25); I have read none of its output. W26's value is not out yet; W28 (lane A) gets its own forecast when it is.
W25's Delta - Delta0 is -3.612300e-9 and the walk-check diff -20.84e-12. The Delta - Delta0 step per point was -13.59, -12.70, -11.66 and -9.18e-12 at n23, n24, n25, n26, falling faster; I take -8.0e-12 for n27 and -7.0e-12 for n28.

| Row | W27 (n28) | Range |
|---|---|---|
| BUILD | no, P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | |
| B1 margin of the predicted state | 3.678e-4 | 3.65e-4 to 3.70e-4 |
| pilot start after W25's end | 70 s | 45 s to 130 s |
| state 0 \|F\| | 4.3e-2 | 4.0e-2 to 4.7e-2 |
| Newton solves | 3 | 2 to 4 |
| wall, two pilots together | 6,900 s | 5,600 s to 8,000 s |
| Delta - Delta0 | -3.6273e-9 | -3.6220e-9 to -3.6330e-9 |
| diff to W25 (n26) | -15e-12 | -10e-12 to -20e-12 |
| walk check | yes (P 0.9) | |

## Forecast for W28 (lane A, D 3.01003125, n = 29), written 11:01:37, before its build output is read

W26 (n27) converged at 11:01:07, Delta - Delta0 -3.619528e-9, so the step at n27 was -7.23e-12 (the steps at n23 to n27: -13.59, -12.70, -11.66, -9.18, -7.23e-12). Lane A's W28 build began then (points 27, 26, 25, 24; copy start W26); I have read none of its output.
The steps fall by about 2e-12 a point and by a factor 0.8 per point over the last two; I take -5.6e-12 for n28 and -4.2e-12 for n29.

| Row | W28 (n29) | Range |
|---|---|---|
| BUILD | no, P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | |
| B1 margin of the predicted state | 3.603e-4 | 3.58e-4 to 3.62e-4 |
| pilot start after W26's end | 55 s | 45 s to 130 s |
| state 0 \|F\| | 4.3e-2 | 4.0e-2 to 4.7e-2 |
| Newton solves | 3 | 2 to 4 |
| wall, two pilots together | 6,900 s | 5,600 s to 8,000 s |
| Delta - Delta0 | -3.6293e-9 | -3.6250e-9 to -3.6340e-9 |
| diff to W26 (n27) | -9.8e-12 | -6e-12 to -14e-12 |
| walk check | yes (P 0.9) | |

W27's forecast above (written 11:01:17, before W26's value) stays as written; with n27's actual step it implies Delta - Delta0 -3.6251e-9 at n28, inside its range.

## W25 and W26 scored, written 11:01:37

| Row | W25 (n26) forecast | W25 actual | W26 (n27) forecast | W26 actual |
|---|---|---|---|---|
| Newton solves | 3 (2 to 4) | 3 (calls 1, 2 and 4 of the log: 2,225 s, 2,207 s, 2,232 s) | 3 (2 to 4) | 3 (2,228 s, 2,208 s, 2,245 s) |
| wall | 6,600 s (5,400 to 7,800) | 6,983 s | 6,600 s (5,400 to 7,800) | 6,997 s |
| end | | 11:00:43 | | 11:01:07 |
| Delta - Delta0 | -3.6153e-9 (-3.6100 to -3.6210) | -3.612300e-9 | -3.6277e-9 (-3.6200 to -3.6360) | -3.619528e-9, 0.5e-12 above the range |
| diff to the lane's previous point | -24.4e-12 (-18 to -32), to W23 | -20.84e-12 | -24.5e-12 (-17 to -33), to W24 | -16.40e-12, 0.6e-12 outside |
| walk check | yes (P 0.85) | yes, bar 50e-12 | yes (P 0.85) | yes |

Chord after the last call: 6 taken, 0 rejected in both. In both runs the chord phase after call 2 took 1 step and rejected 1 (the log numbers the next call 4), as in W23 and W24.
The walk-check diffs (e-12) by n: n21 -21.00, n22 -23.73, n23 -25.35, n24 -26.28, n25 -24.36, n26 -20.84, n27 -16.40. The Delta - Delta0 step per point falls: -13.59 (n23), -12.70, -11.66, -9.18, -7.23 (n27). My forecasts assumed -12.2e-12 a point for n26 and n27, so the diffs of W25 and W26 were the part of those forecasts that missed (W26's two rows by 0.5e-12 and 0.6e-12).

## W27 and W28 builds and starts scored (W28's state 0 not yet out), written 11:02

| Row | W27 forecast | W27 actual | W28 forecast | W28 actual |
|---|---|---|---|---|
| BUILD, reason string | no, "control keep did not fail at KEEP: (rc 1)" | same | same | same |
| B1 margin | 3.678e-4 (3.65e-4 to 3.70e-4) | 3.6773e-4 | 3.603e-4 (3.58e-4 to 3.62e-4) | 3.6023e-4 |
| pilot start after the previous point's end | 70 s (45 s to 130 s) | 46 s (11:01:29) | 55 s (45 s to 130 s) | 47 s (11:01:54) |
| state 0 \|F\| | 4.3e-2 (4.0e-2 to 4.7e-2) | 4.38e-2 | 4.3e-2 (4.0e-2 to 4.7e-2) | pending |

All scored rows hit. The Newton call 1 of W27 started 11:01:59.

W28's state 0 |F| (written 11:02): 4.40e-2 against 4.3e-2 (4.0e-2 to 4.7e-2), a hit. Its Newton call 1 started 11:02:31.

## Forecast for W29 (lane B, D 3.01, n = 30), written 12:58:25, after its build began (12:57:51) and before I read any of its output

Read before this forecast: W27's end (n28: Delta - Delta0 -3.621882e-9, diff to W25 -9.582e-12) and W28's chord 5 line (12:57:33); not yet read: W28's walk-check line, any W29 build output.
The step of Delta - Delta0 per point fell from -7.23e-12 (n27) to -2.35e-12 (n28). The steps by n23 to n28: -13.59, -12.70, -11.66, -9.18, -7.23, -2.35 (e-12). The drop at n28 is larger than the earlier trend (second differences 0.9, 1.0, 2.5, 2.0, 4.9e-12), so the next steps are uncertain in sign: I take -0.5e-12 for n29 and +1e-12 for n30, each with a spread of 4e-12.

| Row | W29 (n30) | Range |
|---|---|---|
| BUILD | no, P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | |
| B1 margin of the predicted state | 3.527e-4 (the margin fell 7.50e-6 from W27 to W28) | 3.51e-4 to 3.545e-4 |
| pilot start after W27's end | 47 s | 44 s to 130 s |
| state 0 \|F\| | 4.4e-2 | 4.0e-2 to 4.7e-2 |
| Newton solves | 3 | 2 to 4 |
| wall, two pilots together | 7,000 s | 5,800 s to 8,000 s |
| Delta - Delta0 | -3.6222e-9 | -3.6270e-9 to -3.6170e-9 |
| diff to W27 (n28) | -0.5e-12 | -8e-12 to +9e-12 |
| walk check | yes (P 0.95) | |

## Forecast for W30 (lane A, D 3.00996875, n = 31), written 12:58:37, after its build began (12:58:10) and before I read any of its output

Disclosure: written after W28's end line (n29: Delta - Delta0 -3.619443e-9, diff to W26 +0.0858e-12) was out. W29's forecast above (12:58:25) was written before that line was read; its n29 step assumption was -0.5e-12 and the actual step is +2.44e-12 (inside the 4e-12 spread).
The series by n27 to n29: -3.619528, -3.621882, -3.619443 (e-9); the steps were -2.354e-12 (n28) and +2.439e-12 (n29). The trend of falling steps has ended: the series peaked in magnitude at n28. I take +1.5e-12 for the steps at n30 and n31, spread 4e-12 each.

| Row | W30 (n31) | Range |
|---|---|---|
| BUILD | no, P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | |
| B1 margin of the predicted state | 3.452e-4 | 3.43e-4 to 3.47e-4 |
| pilot start after W28's end | 47 s | 44 s to 130 s |
| state 0 \|F\| | 4.4e-2 | 4.0e-2 to 4.7e-2 |
| Newton solves | 3 | 2 to 4 |
| wall, two pilots together | 7,000 s | 5,800 s to 8,000 s |
| Delta - Delta0 | -3.6164e-9 | -3.6250e-9 to -3.6080e-9 |
| diff to W28 (n29) | +3e-12 | -6e-12 to +12e-12 |
| walk check | yes (P 0.95) | |

## W27 and W28 scored, written 12:58:54

| Row | W27 (n28) forecast | W27 actual | W28 (n29) forecast | W28 actual |
|---|---|---|---|---|
| Newton solves | 3 (2 to 4) | 3 (calls 1, 2, 4 of the log: 2,228 s, 2,209 s, 2,213 s) | 3 (2 to 4) | 3 (calls 1, 2, 4: 2,237 s, 2,195 s, 2,207 s) |
| wall | 6,900 s (5,600 to 8,000) | 6,982 s (11:01:29 to 12:57:51) | 6,900 s (5,600 to 8,000) | 6,976 s (11:01:54 to 12:58:10) |
| final \|F\| | no forecast | 9.92e-28 | no forecast | 4.49e-27 |
| Delta - Delta0 | -3.6273e-9 (-3.6220 to -3.6330) | -3.621882e-9, 0.12e-12 outside (low side of magnitude) | -3.6293e-9 (-3.6250 to -3.6340) | -3.619443e-9, 5.6e-12 outside, a miss |
| diff to the lane's previous point | -15e-12 (-10 to -20), to W25 | -9.582e-12, 0.42e-12 outside | -9.8e-12 (-6 to -14), to W26 | +0.0858e-12, 6.1e-12 outside, a miss |
| walk check | yes (P 0.9) | yes, bar 50e-12 | yes (P 0.9) | yes |

The W27 forecast was written before W26's value (11:01:17) and assumed steps of -8.0 and -7.0e-12 at n27 and n28. The W28 forecast was written 11:01:37, before n28 was known, and assumed -5.6e-12 (n28) and -4.2e-12 (n29).
Actual steps of Delta - Delta0 by n: n23 -13.59, n24 -12.70, n25 -11.66, n26 -9.18, n27 -7.23, n28 -2.354, n29 +2.439 (e-12). The series reached its largest magnitude at n28 (-3.621882e-9) and turned back at n29 (-3.619443e-9). No forecast of mine assumed a turn; the falling-step trend was extrapolated linearly, and it reversed sign two points later.
Walk-check diffs (e-12) by n: n24 -26.28, n25 -24.36, n26 -20.84, n27 -16.40, n28 -9.58, n29 +0.086.
Read-in-order disclosures: W29 pilot start and B1 margin (12:58:37) hit: B1 3.5273e-4 against 3.527e-4 (3.51e-4 to 3.545e-4), start 46 s after W27's end against 47 s (44 s to 130 s). W30's B1 and start not yet read.

W30 build and start scored (written 12:59:13): B1 margin 3.4521e-4 against 3.452e-4 (3.43e-4 to 3.47e-4), a hit; pilot start 12:58:57, 47 s after W28's end against 47 s (44 s to 130 s), a hit; BUILD no with the forecast reason string, a hit. State 0 pending.

State 0 of W29 and W30 scored (written 12:59:39): W29 |F| 4.42e-2 against 4.4e-2 (4.0e-2 to 4.7e-2), W30 4.44e-2 against 4.4e-2: both hits. Newton call 1 started 12:59:07 (W29) and 12:59:32 (W30).

## Forecast for W31 (lane B, D 3.0099375, n = 32) and W32 (lane A, D 3.00990625, n = 33), written 14:15:59, before either W29 or W30 has ended

Neither run has a final value yet. The last known: n29 Delta - Delta0 -3.619443e-9. W29 (n30) and W30 (n31) forecasts above stand (-3.6222e-9, -3.6164e-9). W31 builds from points 30, 29, 28, 27 and walks against W29; W32 builds from points 31, 30, 29, 28 (so it waits for both W29 and W30) and walks against W30. Both are expected on the copy start (B1 margin falls 7.5e-6 a point).
The steps of Delta - Delta0 by n27 to n29 were -7.23, -2.35, +2.44 (e-12); the series is turning, so I take +1e-12 a point from n30 on, spread 4e-12 a point, the spread adding in quadrature.

| Row | W31 (n32) | W32 (n33) | Range W31 | Range W32 |
|---|---|---|---|---|
| BUILD | no, P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | same | | |
| B1 margin of the predicted state | 3.377e-4 | 3.302e-4 | 3.36e-4 to 3.395e-4 | 3.285e-4 to 3.32e-4 |
| pilot start after the end of the run it follows | 47 s | 47 s | 44 s to 130 s | 44 s to 130 s |
| state 0 \|F\| | 4.46e-2 | 4.48e-2 | 4.0e-2 to 4.9e-2 | 4.0e-2 to 4.9e-2 |
| Newton solves | 3 | 3 | 2 to 4 | 2 to 4 |
| wall, two pilots together | 7,000 s | 7,000 s | 5,800 s to 8,000 s | 5,800 s to 8,000 s |
| Delta - Delta0 | -3.6170e-9 | -3.6160e-9 | -3.6280e-9 to -3.6060e-9 | -3.6300e-9 to -3.6020e-9 |
| diff to the lane's previous point (W29 for W31, W30 for W32) | +2e-12 | +2e-12 | -8e-12 to +12e-12 | -8e-12 to +12e-12 |
| walk check | yes (P 0.95) | yes (P 0.95) | | |

## W29 and W30 scored, written 14:55:58

| Row | W29 (n30) forecast | W29 actual | W30 (n31) forecast | W30 actual |
|---|---|---|---|---|
| Newton solves | 3 (2 to 4) | 3 (calls 1, 2, 4 of the log: 2,231 s, 2,211 s, 2,249 s) | 3 (2 to 4) | 3 (2,238 s, 2,197 s, 2,221 s) |
| wall | 7,000 s (5,800 to 8,000) | 7,026 s (12:58:37 to 14:55:43) | 7,000 s (5,800 to 8,000) | 6,998 s (12:58:57 to 14:55:35) |
| final \|F\| | no forecast | 5.48e-27 | no forecast | 4.85e-28 |
| chord steps after call 4 | no forecast | 7 taken, 0 rejected | no forecast | 7 taken, 0 rejected |
| Delta - Delta0 | -3.6222e-9 (-3.6270 to -3.6170) | -3.613864e-9, 3.1e-12 above the range, a miss | -3.6164e-9 (-3.6250 to -3.6080) | -3.601542e-9, 6.5e-12 above the range, a miss |
| diff to the lane's previous point | -0.5e-12 (-8 to +9), to W27 | +8.018e-12, inside | +3e-12 (-6 to +12), to W28 | +17.90e-12, 5.9e-12 above the range, a miss |
| walk check | yes (P 0.95) | yes, bar 50e-12 | yes (P 0.95) | yes |

Steps of Delta - Delta0 by n (e-12): n28 -2.354, n29 +2.439, n30 +5.579, n31 +12.322. The steps now grow: +2.44, +5.58, +12.32 (each about 2.2 times the last). The series is leaving its n28 minimum (-3.621882e-9) at an accelerating rate, so the forecasts that took a constant +1e-12 a point are low by the growth, and the W31 and W32 forecasts (written 14:15:58, +1e-12 a point) will probably miss in the same direction.
Walk-check diffs (e-12) by n: n24 -26.28, n25 -24.36, n26 -20.84, n27 -16.40, n28 -9.58, n29 +0.09, n30 +8.02, n31 +17.90. They rise by about 8 to 10e-12 a point from n28; the bar 50e-12 would be passed at about n35 or n36 on that rate.

## W31 and W32 builds and starts scored (W32 state 0 pending), written 14:57:17

| Row | W31 (n32) forecast | W31 actual | W32 (n33) forecast | W32 actual |
|---|---|---|---|---|
| BUILD, reason string | no, "control keep did not fail at KEEP: (rc 1)" | same | same | same |
| B1 margin | 3.377e-4 (3.36e-4 to 3.395e-4) | 3.3767e-4 | 3.302e-4 (3.285e-4 to 3.32e-4) | 3.3013e-4 |
| pilot start after the end of the run it follows | 47 s (44 s to 130 s) | 45 s (14:56:28, after W29's end 14:55:43) | 47 s (44 s to 130 s) | 69 s after W29's end (14:55:43, the later of the two ends it waits for; 77 s after W30's), 22 s over the point forecast, inside the range |
| state 0 \|F\| | 4.46e-2 (4.0e-2 to 4.9e-2) | 4.47e-2 | 4.48e-2 (4.0e-2 to 4.9e-2) | pending |

The W32 build began 14:56:05, 22 s after W29's end: lane A waits on both W29 and W30 and polls, so the wait is the lane's polling delay, not the build (46 s, as before). W31's Newton call 1 started 14:56:58.

W32 state 0 (written 14:57:49): |F| 4.49e-2 against 4.48e-2 (4.0e-2 to 4.9e-2), a hit. Its Newton call 1 started 14:57:29.

## Forecast for the acceptance of chk_rp_c.py (t5's order of 15:05), written 15:05:17, before any run of it

The script was written from t5's heredoc; its sha256 printed cd877bd5...558bb, equal to the one given (15:05:08).
Expected, from t5's message: n29, n30, n31 print "yes" with the fields of W28/W29/W30's check.txt up to "diff" unchanged, and d6 -1.148e-12, 1.791e-12, -1.769e-12. Controls on n31: --plant 6e-11 prints "no" (d6 5.823e-11), --plant -6e-11 "no" (-6.177e-11), --plant 4e-11 "yes" (3.823e-11). My own probability that every line matches at the printed digits: 0.85 (the likelier slip is a trailing digit of d6 or a field of check.txt that the old check wrote with a different format).

chk_rp_c.py acceptance scored (written 15:05:51): every line matched, a hit (P 0.85 forecast). n29 d6 -1.148e-12, n30 1.791e-12, n31 -1.769e-12, all "yes", fields up to "diff" equal to the check.txt of W28, W29 and W30. Controls on n31: --plant 6e-11 "no" (d6 5.823e-11), --plant -6e-11 "no" (-6.177e-11), --plant 4e-11 "yes" (3.823e-11). Installed: chk_rp_b.py sha256 cd877bd5697feda8b54d693e2f4a36ee39441ffa321699048d46e138144558bb (as ordered); chk_rp_b_parabola.py holds the old file, e4938ef17e0e2995b83e0669c355ecd110075d363e8a1bcd887263e2b27d9ccb. The installed name run on n31 prints "yes". The "no" lines exit 0: the lanes read the first word (case "$ok" in yes*), so the exit code does not matter.

## Forecast for the acceptance of chk_rp_c.py v2 (t5's order of 15:10, the wait for points N-1..N-6), written 15:09:05, before any run of v2

v2 was written from t5's heredoc; its sha256 printed 007d9c80...c5570, equal to the one given (15:08:49 by the clock). The v1 copy I had made for the record went to the Trash (v1 is in raw commit a0bc029a4b).
Expected, from t5's message: n29, n30, n31 "yes" with d6 -1.148e-12, 1.791e-12, -1.769e-12 and "waited 0"; fields up to "diff" as before. --plant 6e-11 "no" (5.823e-11), --plant -6e-11 "no" (-6.177e-11), --plant 4e-11 "yes" (3.823e-11). --mark 30:pending --wait_cap 40 "no" after 40 s (range 39 to 42 s wall, the line says "after waiting 40 s"), --mark 30:failed "no" at once ("waited 0"), --mark 24:failed "yes" (d6 -1.769e-12). P that every line matches at the printed digits 0.85; the likelier slip is the 40 s wall or one printed field.

chk_rp_c.py v2 acceptance scored (written 15:10:05): every line matched, a hit (P 0.85). n29, n30, n31 "yes", d6 -1.148e-12, 1.791e-12, -1.769e-12, "waited 0"; --plant 6e-11 no (5.823e-11), --plant -6e-11 no (-6.177e-11), --plant 4e-11 yes (3.823e-11); --mark 30:pending --wait_cap 40 no, "points 30 pending after waiting 40 s; d6 not formed", wall 40 s (forecast 39 to 42 s); --mark 30:failed no at once, "points 30 failed its walk check after waiting 0 s"; --mark 24:failed yes (d6 -1.769e-12). Installed at 15:09: chk_rp_b.py sha256 007d9c80f044af59cff12fef4edac706e96c221816d969d8d247d93991f5c570 (equal to the given one); chk_rp_b_parabola.py unchanged (e4938ef1...). Live state read from lane_tools.py ok: ok(31) 0, ok(32) 1 and ok(33) 1 (W31 and W32 have no check.txt yet), so the pending path is the one W32's check will meet if W31 is late.

## Forecast for W33 (lane B, D 3.009875, n = 34) and W34 (lane A, D 3.00984375, n = 35), written 16:53:53, after their builds began (16:53:14 and 16:53:16) and before I read any of their output

Read before this forecast: the W31 and W32 walk-check lines (new check, d6) and the two build-start lines. Not read: any build or pilot output of W33 and W34.
Delta - Delta0 (e-9) by n29 to n33: -3.619443, -3.613864, -3.601542, -3.586473, -3.565803. Steps (e-12): n30 +5.58, n31 +12.32, n32 +15.07, n33 +20.67; the increments alternate (+6.7, +2.8, +5.6), about +4 a point on average. I take +24e-12 for n34 and +28e-12 for n35, spread 5e-12 each. d6 (e-12) by n29 to n33: -1.148, +1.791, -1.769, +1.311, -1.079; the sign alternates by lane, magnitude about 1.5.

| Row | W33 (n34) | W34 (n35) | Range W33 | Range W34 |
|---|---|---|---|---|
| BUILD | no, P 0.95; reason "control keep did not fail at KEEP: (rc 1)", P 0.8 | same | | |
| B1 margin of the predicted state | 3.226e-4 | 3.151e-4 | 3.21e-4 to 3.24e-4 | 3.135e-4 to 3.165e-4 |
| pilot start after the end of the run it follows | 47 s | 47 s | 44 s to 130 s | 44 s to 130 s |
| state 0 \|F\| | 4.50e-2 | 4.52e-2 | 4.0e-2 to 4.9e-2 | 4.0e-2 to 4.9e-2 |
| Newton solves | 3 | 3 | 2 to 4 | 2 to 4 |
| wall, two pilots together | 7,000 s | 7,000 s | 5,800 s to 8,000 s | 5,800 s to 8,000 s |
| Delta - Delta0 | -3.5418e-9 | -3.5138e-9 | -3.5480e-9 to -3.5360e-9 | -3.5240e-9 to -3.5040e-9 |
| diff to the lane's previous point (the old check's column, record only) | +44.7e-12 | +52e-12 | +38e-12 to +52e-12 | +42e-12 to +62e-12 |
| d6 | +1.5e-12 | -1.5e-12 | -4e-12 to +4e-12 | -4e-12 to +4e-12 |
| walk check (bar 5e-11 on d6) | yes (P 0.95) | yes (P 0.95) | | |
| waited | 0 s (P 0.9) | 0 s (P 0.55); else 30 s to 90 s if W33 ends after W34 | | |

## Scoring of W31 (n32, lane B) and W32 (n33, lane A) against the 14:15:58 forecast, and of the W33/W34 build rows, scored 16:54:39

The walk check of both runs was the new d6 check (v2), so the "diff" row is the old check's column and is record only.

| Row | W31 forecast | W31 actual | W32 forecast | W32 actual | Score |
|---|---|---|---|---|---|
| Delta - Delta0 | -3.6170e-9 (-3.6280 to -3.6060) | -3.586473e-9 | -3.6160e-9 (-3.6300 to -3.6020) | -3.565803e-9 | both MISS, 19.5e-12 and 36.2e-12 above the range tops |
| diff to the lane's previous point | +2e-12 (-8 to +12) | +27.39e-12 | +2e-12 (-8 to +12) | +35.74e-12 | both MISS |
| wall | 7,000 s (5,800 to 8,000) | 7,006 s | 7,000 s (5,800 to 8,000) | 6,984 s | both hit |
| Newton solves | 3 (2 to 4) | 3 (calls 1, 2, 4) | 3 (2 to 4) | 3 (calls 1, 2, 3) | both hit |
| walk check | yes (P 0.95) | yes, d6 +1.311e-12, bar 5e-11, waited 0 | yes (P 0.95) | yes, d6 -1.079e-12, bar 5e-11, waited 0 | both hit |

Not in the forecast, recorded: final |F| 7.91e-27 (W31), 3.61e-27 (W32); chord steps after the last Newton call 7 taken / 0 rejected (W31) and 8 / 0 (W32). W32's chord phase after call 2 took 0 steps and rejected 1 (|F| 1.71e-6 to 8.70e-7), where W23 to W31 took 1 and rejected 1; W32 therefore numbered its last Newton call 3, not 4. Its call 3 (2,207 s) ended at |F| 6.74e-9, above the 1.6e-9 to 2.9e-9 of the other runs, and the chord phase took 8 steps, one more than the usual 6 to 7.

Delta - Delta0 steps (e-12): n32 +15.07, n33 +20.67. The steps keep growing, now about 1.4x a point after the 2.2x of n29 to n31. The miss is the same one as W27 to W30: I extrapolated the falling-step trend of n23 to n28, and the steps turned and grew.

### W33 (n34, lane B) and W34 (n35, lane A) build rows, forecast 16:53:53

| Row | W33 forecast | W33 actual | W34 forecast | W34 actual | Score |
|---|---|---|---|---|---|
| BUILD | no, reason "control keep did not fail at KEEP: (rc 1)" | no, that reason | same | no, that reason | both hit |
| B1 margin | 3.226e-4 (3.21e-4 to 3.24e-4) | 3.2257e-4 | 3.151e-4 (3.135e-4 to 3.165e-4) | 3.1500e-4 | both hit |
| pilot start after the end of the run it follows | 47 s (44 to 130) | 47 s (16:54:01) | 47 s (44 to 130) | 47 s (16:54:03) | both hit |

State 0 |F|, Newton solves, wall, Delta - Delta0, diff, d6, walk check and waited are not yet scored.

### W33/W34 state 0, scored 16:54:43

| Row | W33 forecast | W33 actual | W34 forecast | W34 actual | Score |
|---|---|---|---|---|---|
| state 0 \|F\| | 4.50e-2 (4.0e-2 to 4.9e-2) | 4.51e-2 (16:54:36) | 4.52e-2 (4.0e-2 to 4.9e-2) | 4.53e-2 (16:54:34) | both hit |

Delta0 (walk check, 6 P(n-1) - 8 P(n-2) + 3 P(n-3)): W33 2.0626023724393907134375403591290331580908667646048, W34 2.0621017569124443095978524580915524585741865635212.

### Slip, 16:55:15
The first hc of the W31/W32 report (16:55:02) went to the mistyped address "nathan-macbook-air-m5-3/t5" (no "s"), rc 4, "unknown machine"; resent to nathans-macbook-air-m5-3/t5 at 16:55:11, rc 0. The same slip as 23:30:24.

The memory entry written at 16:55:29 was stamped 16:56; corrected to 16:55 at 16:55:32.

## W33/W34 call 1, scored 17:33:15 (no forecast was written for these rows; the pattern of W23 to W32 was the only expectation)

| Row | W33 | W34 |
|---|---|---|
| Newton call 1 end | 17:32:31, \|F\| 2.92e-4, 2,245 s | 17:32:33, \|F\| 2.96e-4, 2,252 s |

## Forecast for W33/W34 call 2 and last call, and for W35 (lane B, D 3.0098125, n = 36) and W36 (lane A, D 3.00978125, n = 37), written 17:33:15, before W33/W34 call 2 ends and before any W35/W36 output exists

Lane B's W35 builds from points 34, 33, 32, 31 and starts 47 s after W33 ends. Lane A's W36 builds from points 35, 34, 33, 32 and starts 47 s after W34 ends. B1 margin falls 7.5e-6 a point (3.1500e-4 at n35).

| Row | Forecast | Range |
|---|---|---|
| W33 call 2 end | 18:09:15, \|F\| 1.65e-6 | 18:08:30 to 18:10:30; 1.0e-6 to 2.5e-6 |
| W34 call 2 end | 18:09:20, \|F\| 1.65e-6 | 18:08:30 to 18:10:30; 1.0e-6 to 2.5e-6 |
| chord phase after call 2 (each) | 1 taken, 1 rejected (P 0.65); else 0 taken, 1 rejected | |
| last Newton call end \|F\| (each) | 3e-9 | 1e-9 to 8e-9 |
| W33, W34 final \|F\| | 3e-27 | 5e-28 to 1e-26 |
| W35 B1 margin | 3.076e-4 | 3.06e-4 to 3.09e-4 |
| W36 B1 margin | 3.001e-4 | 2.985e-4 to 3.015e-4 |
| W35, W36 BUILD | no, "control keep did not fail at KEEP: (rc 1)" (P 0.95) | |
| W35, W36 pilot start after the end of the run it follows | 47 s | 44 s to 130 s |
| W35, W36 state 0 \|F\| | 4.5e-2 | 4.0e-2 to 4.9e-2 |
| W35 Delta - Delta0 (n36) | -3.4800e-9 | -3.5000e-9 to -3.4550e-9 |
| W36 Delta - Delta0 (n37) | -3.4400e-9 | -3.4750e-9 to -3.4000e-9 |
| W33, W34 Delta - Delta0 (n34, n35), stands from 16:53:53 | -3.5418e-9, -3.5138e-9 | see that forecast |
| d6 at n34, n35, n36, n37 | +1.3e-12, -1.2e-12, +1.3e-12, -1.2e-12 (sign alternates with n, as n29 to n33 did: -, +, -, +, -) | each -4e-12 to +4e-12; the sign claim P 0.7 |
| walk check W33, W34, W35, W36 | yes (P 0.9 each) | |

The ranges for n36 and n37 are wide on purpose: the n29 to n33 steps grew by +2.4, +5.6, +12.3, +15.1, +20.7e-12 and I have no cause for the growth, so a linear continuation (+4e-12 a point) gives -3.4797e-9 at n36 and -3.4430e-9 at n37, and a geometric one (x1.3) gives -3.4586e-9 and -3.3996e-9. The point forecasts follow the linear one; the geometric one is inside the n36 range and 0.4e-12 outside the n37 range top. (Corrected in place at 17:33:28: the sentence first written here gave -3.49e-9 and -3.47e-9, an arithmetic slip; the table above it was not changed.)

## Scoring of W33 (n34, lane B) and W34 (n35, lane A), scored 18:53:01, against the 16:53:53 and 17:33 forecasts

The walk check of both was the d6 check (v2).

| Row | W33 forecast | W33 actual | W34 forecast | W34 actual | Score |
|---|---|---|---|---|---|
| call 2 end | 18:09:15, 1.65e-6 (18:08:30 to 18:10:30; 1.0e-6 to 2.5e-6) | 18:10:10, 1.76e-6 | 18:09:20, 1.65e-6 (same ranges) | 18:10:25, 1.80e-6 | both hit (W34 5 s inside the range end) |
| chord phase after call 2 | 1 taken, 1 rejected (P 0.65) | 1 taken, 1 rejected | same | 0 taken, 1 rejected (the alternative) | W33 hit, W34 the stated alternative |
| last Newton call end \|F\| | 3e-9 (1e-9 to 8e-9) | 8.49e-10 (call 4) | 3e-9 (1e-9 to 8e-9) | 1.02e-8 (call 3) | both MISS, one each side |
| final \|F\| | 3e-27 (5e-28 to 1e-26) | 3.55e-27 (6 chord steps after call 4) | 3e-27 (same) | 2.94e-27 (9 chord steps after call 3) | both hit |
| Newton solves | 3 (2 to 4) | 3 | 3 (2 to 4) | 3 | both hit |
| wall | 7,000 s (5,800 to 8,000) | 7,045 s | 7,000 s (same) | 7,066 s | both hit |
| Delta - Delta0 | -3.5418e-9 (-3.5480 to -3.5360) | -3.542142e-9 | -3.5138e-9 (-3.5240 to -3.5040) | -3.513828e-9 | both hit (W34 to 0.03e-12) |
| diff to the lane's previous point (old column, record only) | +44.7e-12 (+38 to +52) | +44.33e-12 | +52e-12 (+42 to +62) | +51.98e-12 | both hit |
| d6 | +1.3e-12 (-4 to +4) | +0.627e-12 | -1.2e-12 (-4 to +4) | -0.217e-12 | both hit; the sign claim (+ at n34, - at n35) held |
| walk check | yes (P 0.9) | yes | yes (P 0.9) | yes | both hit |
| waited | 0 s (P 0.9) | 0 s | 0 s (P 0.55) | 0 s | both hit |

Record: W34's old-style diff, +51.98e-12, is above the old parabola check's 50e-12 bar. The old check would have stopped lane A at W34; the d6 check passes it with d6 -0.217e-12, since the diff is the smooth wave t5 described. Delta - Delta0 steps (e-12): n34 +23.66, n35 +28.31 (n32 +15.07, n33 +20.67); increments +3.0 and +4.65, so the growth is about linear at +4 a point, not geometric (x1.14, x1.20 now). The forecast steps (linear +24.7, +28.7) were close.

## W35 (n36, lane B) and W36 (n37, lane A) build rows, scored 18:53:01

| Row | W35 forecast | W35 actual | W36 forecast | W36 actual | Score |
|---|---|---|---|---|---|
| BUILD | no, "control keep did not fail at KEEP: (rc 1)" | no, that reason | same | no, that reason | both hit |
| B1 margin | 3.076e-4 (3.06e-4 to 3.09e-4) | 3.0742e-4 | 3.001e-4 (2.985e-4 to 3.015e-4) | 2.9982e-4 | both hit |
| pilot start after the end of the run it follows | 47 s (44 to 130) | 49 s (18:52:15) | 47 s (44 to 130) | 50 s (18:52:39) | both hit |
| state 0 \|F\| | 4.5e-2 (4.0e-2 to 4.9e-2) | 4.55e-2 | 4.5e-2 | not yet read | W35 hit |

Delta0 (6 P(n-1) - 8 P(n-2) + 3 P(n-3)): W35 2.0616006431507357079416033549916565986269788292198, W36 2.0610990303003429742220450106882111466103829205602.

W36 state 0 |F| 4.57e-2 (forecast 4.5e-2, range 4.0e-2 to 4.9e-2): hit. Read at 18:53:16 output, scored 18:53:26.

Slip, 18:53:34: the hc of the W33/W34 report was headed "18:54 UTC" and sent at 18:53:26 (rc 0).

## Forecast for W37 (lane B, n = 38: D 3.00975) and W38 (lane A, n = 39: D 3.00971875), and the old-style diff of W35/W36, written 18:53:51, before W35/W36 end and before any W37/W38 output exists

D(n) = 3.0109375 - n x 3.125e-5: n38 is D 3.00975, n39 is D 3.00971875. W37 builds from points 36, 35, 34, 33 and starts after W35 ends; W38 builds from points 37, 36, 35, 34 and starts after W36 ends. W35/W36 call 2 and last-call rows are not forecast separately: the W33/W34 pattern (call 2 ends about 2,200 s after call 1; last call 2,200 s) stands. The Delta - Delta0 rows of W35/W36 stand from 17:33; I add here the old-style diff they imply (Delta(n) - Delta(n-2)): W35 +62e-12 (+50 to +75), W36 +74e-12 (+60 to +90), record only.

Delta - Delta0 steps (e-12): n33 +20.67, n34 +23.66, n35 +28.31. Increments +3.0, +4.65. I take steps +33 (n36), +38 (n37), +43 (n38), +48 (n39), which gives the n36 and n37 rows already written and -3.3998e-9 at n38, -3.3518e-9 at n39.

| Row | W37 (n38) | W38 (n39) | Range W37 | Range W38 |
|---|---|---|---|---|
| BUILD | no, "control keep did not fail at KEEP: (rc 1)" (P 0.95) | same | | |
| B1 margin | 2.922e-4 | 2.846e-4 | 2.905e-4 to 2.94e-4 | 2.83e-4 to 2.865e-4 |
| pilot start after the end of the run it follows | 49 s | 49 s | 44 s to 130 s | 44 s to 130 s |
| state 0 \|F\| | 4.55e-2 | 4.57e-2 | 4.0e-2 to 4.9e-2 | 4.0e-2 to 4.9e-2 |
| Newton solves | 3 | 3 | 2 to 4 | 2 to 4 |
| last Newton call end \|F\| | 3e-9 | 3e-9 | 3e-10 to 2e-8 | 3e-10 to 2e-8 |
| wall | 7,050 s | 7,050 s | 5,800 s to 8,000 s | 5,800 s to 8,000 s |
| Delta - Delta0 | -3.3998e-9 | -3.3518e-9 | -3.4250e-9 to -3.3700e-9 | -3.4000e-9 to -3.3100e-9 |
| diff to the lane's previous point (old column, record only) | +84e-12 | +92e-12 | +65e-12 to +105e-12 | +70e-12 to +115e-12 |
| d6 | +1.0e-12 | -1.0e-12 | -4e-12 to +4e-12 | -4e-12 to +4e-12 |
| walk check, waited | yes (P 0.9), 0 s (P 0.9) | yes (P 0.9), 0 s (P 0.55) | | |

## Scoring of W35 (n36, lane B) and W36 (n37, lane A), scored 20:51:47, against the 17:33 and 18:53:51 forecasts

The walk check of both was the d6 check (v2).

| Row | W35 forecast | W35 actual | W36 forecast | W36 actual | Score |
|---|---|---|---|---|---|
| call 1 end | not forecast | 19:30:39, \|F\| 2.99e-4, 2,240 s | not forecast | 19:31:12, \|F\| 3.03e-4, 2,244 s | record |
| call 2 end | not forecast (pattern) | 20:08:20, \|F\| 1.85e-6 | not forecast (pattern) | 20:08:41, \|F\| 1.90e-6 | record |
| chord phase after call 2 | not forecast | 1 taken, 1 rejected | not forecast | 0 taken, 1 rejected | record |
| last Newton call end \|F\| | not forecast (W33/W34 forecast was 3e-9, 1e-9 to 8e-9) | 5.54e-9 (call 4) | same | 1.62e-8 (call 3) | record; W35 inside that range, W36 above it |
| final \|F\| | not forecast | 6.63e-28 (8 chord steps after call 4) | not forecast | 1.10e-27 (9 after call 3) | record |
| Newton solves | 3 (the pattern) | 3 | 3 | 3 | hit |
| wall | 7,000 s (W33/W34 pattern) | 7,071 s | 7,000 s | 7,065 s | both hit (the 5,800 to 8,000 range of W33/W34) |
| Delta - Delta0 | -3.4800e-9 (-3.5000 to -3.4550) | -3.481544e-9 | -3.4400e-9 (-3.4750 to -3.4000) | -3.445768e-9 | both hit |
| diff to the lane's previous point (old column, record only) | +62e-12 (+50 to +75) | +60.60e-12 | +74e-12 (+60 to +90) | +68.06e-12 | both hit |
| d6 | +1.3e-12 (-4 to +4) | -0.0356e-12 | -1.2e-12 (-4 to +4) | -0.371e-12 | both hit the range; the "sign alternates with n" claim (+ at n36) MISSED at n36: -0.036e-12 is tiny and negative; n37 matched (-) |
| walk check | yes (P 0.9) | yes | yes (P 0.9) | yes | both hit |
| waited | 0 s | 0 s | 0 s (P 0.55) | 0 s | both hit |

Record: the old-style diffs +60.60e-12 and +68.06e-12 are both above the old check's 50e-12 bar; the old check would have stopped each lane at n36 and n37. Delta - Delta0 steps (e-12): n36 +32.28, n37 +35.78 (forecast +33, +38); increments +3.97, +3.49 after +3.0, +4.65: linear +4 a point holds. d6 for n29 to n37 (e-12): -1.148, +1.791, -1.769, +1.311, -1.079, +0.627, -0.217, -0.036, -0.371: the magnitude falls and the alternation ended at n36.

## W37 (n38, lane B) and W38 (n39, lane A) build rows, scored 20:51:47, against the 18:53:51 forecast

| Row | W37 forecast | W37 actual | W38 forecast | W38 actual | Score |
|---|---|---|---|---|---|
| BUILD | no, "control keep did not fail at KEEP: (rc 1)" | no, that reason | same | no, that reason | both hit |
| B1 margin | 2.922e-4 (2.905e-4 to 2.94e-4) | 2.9222e-4 | 2.846e-4 (2.83e-4 to 2.865e-4) | 2.8460e-4 | both hit |
| pilot start after the end of the run it follows | 49 s (44 to 130) | 48 s (20:50:54) | 49 s (44 to 130) | 50 s (20:51:14) | both hit |
| state 0 \|F\| | 4.55e-2 (4.0e-2 to 4.9e-2) | 4.59e-2 | 4.57e-2 | not yet read | W37 hit |

Delta0 (6 P(n-1) - 8 P(n-2) + 3 P(n-3)): W37 2.0605969175179640503440730458361974437050100364835, W38 2.0600943039697643314993288536000026300605420930402.

W38 state 0 |F| 4.61e-2 (forecast 4.57e-2, range 4.0e-2 to 4.9e-2): hit. Scored 20:51:53.

## Forecast for W39 (n = 40, lane B, D 3.0096875) and W40 (n = 41, lane A, D 3.00965625), and revised Delta - Delta0 rows for W37/W38, written 20:52:41, before W37/W38 end and before any W39/W40 output exists

W39 builds from points 38, 37, 36, 35 and starts after W37 ends (W37 started 20:50:54, ends about 22:48:45). W40 builds from points 39, 38, 37, 36 and starts after W38 ends (started 20:51:14, ends about 22:49:00).

The 18:53:51 rows for W37/W38 stand and will be scored as written (-3.3998e-9 and -3.3518e-9). They assumed steps +43 and +48e-12; n36 and n37 came in at +32.28 and +35.78 (increments +3.97, +3.49), so those rows now look high. The revised rows below take steps +39.5, +43.2, +46.9, +50.6e-12 for n38 to n41 (+3.7e-12 a point) from Delta - Delta0 = -3.445768e-9 at n37, and will be scored as a separate row.

| Row | W37 (n38) revised | W38 (n39) revised | W39 (n40) | W40 (n41) |
|---|---|---|---|---|
| Delta - Delta0 | -3.4063e-9 (-3.4143 to -3.3983) | -3.3631e-9 (-3.3751 to -3.3511) | -3.3162e-9 (-3.3300 to -3.3020) | -3.2656e-9 (-3.2820 to -3.2490) |
| diff to the lane's previous point (old column, record only) | +75e-12 (+65 to +85) | +83e-12 (+70 to +95) | +90e-12 (+75 to +105) | +97e-12 (+80 to +115) |
| d6 | -0.3e-12 (-2e-12 to +2e-12) | -0.3e-12 (same) | -0.3e-12 (-3e-12 to +3e-12) | -0.3e-12 (same) |
| BUILD | (started) | (started) | no, "control keep did not fail at KEEP: (rc 1)" (P 0.95) | same |
| B1 margin | 2.9222e-4 (read) | 2.8460e-4 (read) | 2.770e-4 (2.755e-4 to 2.785e-4) | 2.694e-4 (2.68e-4 to 2.71e-4) |
| pilot start after the end of the run it follows | | | 49 s (44 to 130) | 49 s (44 to 130) |
| state 0 \|F\| | 4.59e-2 (read) | 4.61e-2 (read) | 4.62e-2 (4.0e-2 to 4.9e-2) | 4.64e-2 (4.0e-2 to 4.9e-2) |
| Newton solves | 3 (2 to 4) | 3 (2 to 4) | 3 (2 to 4) | 3 (2 to 4) |
| last Newton call end \|F\| | 6e-9 (5e-10 to 3e-8) | 6e-9 (same) | 6e-9 (same) | 6e-9 (same) |
| final \|F\| | 3e-27 (3e-28 to 1e-26) | same | same | same |
| wall | 7,050 s (5,800 to 8,000) | same | same | same |
| walk check | yes (P 0.9) | yes (P 0.9) | yes (P 0.9) | yes (P 0.9) |
| waited | 0 s (P 0.9) | 0 s (P 0.7) | 0 s (P 0.9) | 0 s (P 0.7) |

The last Newton call's |F| has now missed or sat at the edge four times in a row (8.49e-10, 1.02e-8, 5.54e-9, 1.62e-8), so I widened the range and take the geometric middle.

## W37 and W38 scored, 22:50:36 UTC (W37 ended 22:48:55, W38 ended 22:49:22; W39 started 22:49:46, W40 started 22:50:15)

Each row is scored against the 18:53:51 forecast ("orig") and, where the 22:32 forecast revised it, against that ("rev").

| Row | W37 actual | W37 orig | W37 rev | W38 actual | W38 orig | W38 rev |
|---|---|---|---|---|---|---|
| Newton solves | 3 (calls 1, 2, 3) | hit | | 3 (calls 1, 2, 4) | hit | |
| last Newton call end \|F\| | 3.98e-8 | MISS (above 2e-8) | MISS (above 3e-8) | 3.76e-8 | MISS | MISS |
| final \|F\| | 9.18e-28 | | hit | 2.35e-27 | | hit |
| wall | 7,081 s | hit | | 7,088 s | hit | |
| Delta - Delta0 | -3.407101e-9 | in range, 7.3e-12 off the point | hit, 0.8e-12 off | -3.365797e-9 | in range, 14e-12 off | hit, 2.7e-12 off |
| old-style diff | +74.44e-12 | in range | hit | +79.97e-12 | in range | hit |
| d6 | +5.117e-13 | hit | in range, sign missed | -1.790e-12 | hit | in range |
| walk check | yes | hit | | yes | hit | |
| waited | 0 s | hit | | 0 s | hit | |

The last Newton call's |F| ended above its range at W37 and W38 (3.98e-8 and 3.76e-8); the W33 to W36 values (8.49e-10, 1.02e-8, 5.54e-9, 1.62e-8) are scored in their own sections above. Both calls here ended near 4e-8, higher than those four.
In-place fix at 22:50:46 UTC: this paragraph first said the call 'missed above its range six times in the last six calls' and then corrected itself; the count was wrong (written without re-reading the earlier scores), so both sentences were replaced by the one above.
Steps per point: n38 +38.67e-12, n39 +41.30e-12 (increments +2.89, +2.64e-12), slower than the +3.7e-12 a point I assumed. The old-style diffs (74.44 and 79.97e-12) are above the old 50e-12 bar, as at n35 to n37; d6 stays under 2e-12.
W39 and W40: BUILD no on both (hit, "control keep did not fail at KEEP: (rc 1)"). Pilot starts 51 s and 53 s after the run each follows (forecast 49 s, 44 to 130: hit, hit).
The build of main 55e8acb2 (I1294-mm5) ran from 22:33:45 on the same cores. W37 and W38's walls (7,081 and 7,088 s) are 31 s and 38 s over the point forecast and inside the range; I cannot separate the build's share from the usual scatter (7,065 to 7,071 s at W35 and W36, no build).

## W39 and W40 build rows and state 0 scored, 22:51:22 UTC (read after the forecast above)

| Row | W39 (n40, lane B) forecast | actual | W40 (n41, lane A) forecast | actual |
|---|---|---|---|---|
| BUILD | no | no ("control keep did not fail at KEEP: (rc 1)"), hit | no | no, hit |
| B1 margin | 2.770e-4 (2.755e-4 to 2.785e-4) | 2.7696e-4, hit | 2.694e-4 (2.68e-4 to 2.71e-4) | 2.6932e-4, hit |
| pilot start after the run it follows | 49 s (44 to 130) | 51 s, hit | 49 s (44 to 130) | 53 s, hit |
| state 0 \|F\| | 4.62e-2 (4.0e-2 to 4.9e-2) | 4.63e-2, hit | 4.64e-2 (4.0e-2 to 4.9e-2) | 4.65e-2, hit |

State 0 took 30 s at W39 and 41 s at W40 (32 s at W37 and W38 before the build); the build of main 55e8acb2 was running at 4 jobs beside them.
Delta0 of W39: 2.0595911888361539634557728998906412401150575867475. Delta0 of W40: 2.0590875713006209446338004579864048805100296832448.

## Forecast for W41 (n = 42, lane B, D 3.009625) and W42 (n = 43, lane A, D 3.00959375), and revised rows for W39/W40, written 23:20:01 UTC, before W39/W40 call 1 ends (expected 23:27 to 23:28) and before any W41/W42 output exists

The 20:52:41 rows for W39/W40 stand and are scored as written (-3.3162e-9 and -3.2656e-9; last Newton call 6e-9). New data since then: n38 and n39 came in at steps +38.67 and +41.30e-12, increments +2.89 and +2.64e-12, slower than the +3.7e-12 a point those rows used. The revised rows below take the increments to fall by about 0.25e-12 a point (a geometric fall at ratio 0.88 gives the same to 0.1e-12): steps +43.6, +45.7, +47.5, +49.1e-12 for n40 to n43, from Delta - Delta0 = -3.365797e-9 at n39. A constant increment of 2.63e-12 is the high edge (+43.9, +46.6, +49.2, +51.8). They are scored as a separate row. The old-style diff is the sum of two consecutive steps (it reproduces +74.44 and +79.97e-12 at n38 and n39).

| Row | W39 (n40) revised | W40 (n41) revised | W41 (n42, lane B) | W42 (n43, lane A) |
|---|---|---|---|---|
| Delta - Delta0 | -3.3222e-9 (-3.3280 to -3.3170) | -3.2765e-9 (-3.2845 to -3.2685) | -3.2290e-9 (-3.2400 to -3.2180) | -3.1799e-9 (-3.1940 to -3.1660) |
| diff to the lane's previous point (old column, record only) | +85e-12 (+80 to +90) | +89e-12 (+83 to +96) | +93e-12 (+86 to +101) | +97e-12 (+88 to +106) |
| d6 | -0.3e-12 (-3e-12 to +3e-12) | same | same | same |
| BUILD | no, "control keep did not fail at KEEP: (rc 1)" (read, hit) | no (read, hit) | no (P 0.95) | no (P 0.95) |
| B1 margin | 2.7696e-4 (read) | 2.6932e-4 (read) | 2.6168e-4 (2.600e-4 to 2.630e-4) | 2.5404e-4 (2.525e-4 to 2.555e-4) |
| pilot start after the end of the run it follows | 51 s (read) | 53 s (read) | 50 s (44 to 130) | 50 s (44 to 130) |
| state 0 \|F\| | 4.63e-2 (read) | 4.65e-2 (read) | 4.67e-2 (4.0e-2 to 5.1e-2) | 4.69e-2 (4.0e-2 to 5.1e-2) |
| state 0 wall | 30 s (read) | 41 s (read) | 32 s (28 to 45) | 32 s (28 to 45) |
| call 1 end | 23:27:38 (23:26:30 to 23:29:30) | 23:28:18 (23:27:10 to 23:30:10) | not forecast | not forecast |
| call 1 end \|F\| | 3.0e-4 (1.5e-4 to 5e-4) | same | same | same |
| call 2 end | 00:04:30 (00:03:15 to 00:06:30) | 00:05:10 (00:04:00 to 00:07:10) | | |
| call 2 end \|F\| | 2.3e-6 (1.4e-6 to 3.5e-6) | same | same | same |
| Newton solves | 3 (2 to 4); last call is call 3 or 4, P 0.5 each | same | same | same |
| last Newton call end \|F\| | 2.5e-8 (3e-9 to 1e-7) | same | same | same |
| final \|F\| | 2e-27 (3e-28 to 1e-26) | same | same | same |
| end | 00:47:41 (00:47:00 to 00:49:30) | 00:48:10 (00:47:30 to 00:50:00) | | |
| wall | 7,075 s (7,030 to 7,160) | same | same | same |
| walk check | yes (P 0.9) | yes (P 0.9) | yes (P 0.9) | yes (P 0.9) |
| waited | 0 s (P 0.85) | 0 s (P 0.8) | 0 s (P 0.85) | 0 s (P 0.85) |

The last Newton call's |F| over the six calls since W33: 8.49e-10, 1.02e-8, 5.54e-9, 1.62e-8, 3.98e-8, 3.76e-8, rising; the revised point 2.5e-8 follows the last two and the range keeps the geometric middle (1e-8) inside. The wall point 7,075 s sits between the no-build W35/W36 values (7,065 to 7,071 s) and the build-overlapped W37/W38 (7,081, 7,088 s); the build ended 23:16:50, 27 min into call 1 of W39/W40. W41 starts after W39 ends (about 00:48:30) and W42 after W40 ends (about 00:49:00); the call and end times of W41 and W42 are not forecast. The walk check at W41 reads points 41 to 36, of which W40's (n41) is pending until about 00:48; W41 starts after it, so waited is 0.
The four Delta - Delta0 rows assume the growth in steps continues to slow. They would fail together if the step growth stops slowing or if the fresh-chart offset scatter (untested, listed open in the notes) shows up.

## W39 and W40 call 1 scored, 23:30:18 UTC (W39 call 1 ended 23:29:04, W40 call 1 ended 23:29:44), against the 23:20:01 forecast

| Row | W39 (n40) forecast | actual | W40 (n41) forecast | actual |
|---|---|---|---|---|
| call 1 end | 23:27:38 (23:26:30 to 23:29:30) | 23:29:04, in range, 86 s after the point | 23:28:18 (23:27:10 to 23:30:10) | 23:29:44, in range, 86 s after the point |
| call 1 end \|F\| | 3.0e-4 (1.5e-4 to 5e-4) | 3.14e-4, hit | same | 3.17e-4, hit |

Call 1 durations (call start to state 1, from the run logs): W33 2,275 s, W34 2,279, W35 2,271, W36 2,276, W37 2,279, W38 2,283, W39 2,326, W40 2,326. The 20:52 and 23:20 point rows used about 2,240 s, which is 35 to 43 s below the logged 2,271 to 2,283 s of the last six runs (a calibration slip of mine: I took the figure from memory, not from these logs). W39 and W40 ran another 43 to 55 s over those six, while the build of main 55e8acb2 (4 jobs, I1294-mm5) ran for 27 of their 39 minutes; I cannot separate the build's share from scatter with two points. The call 1 |F| at the end has risen by about +0.035e-4 a point since W33 (2.92, 2.96, 2.99, 3.03, 3.06, 3.10, 3.14, 3.17e-4).
Consequence for the rows still open: the call 2 end (00:04:30, range 00:03:15 to 00:06:30) and the end (00:47:41 and 00:48:10) were set from the 2,240 s call. The wall point of 7,075 s came from the end-to-end walls of W35 to W38 and is not affected by that figure, but the 43 to 55 s of the build's share is. I do not change these rows; they are scored as written.

## W39 and W40 call 2 scored, 00:07:38 UTC (W39 call 2 ended 00:06:37, W40 call 2 ended 00:07:11), against the 23:20:01 forecast

| Row | W39 (n40) forecast | actual | W40 (n41) forecast | actual |
|---|---|---|---|---|
| call 2 end | 00:04:30 (00:03:15 to 00:06:30) | 00:06:37, MISS, 7 s above the range | 00:05:10 (00:04:00 to 00:07:10) | 00:07:11, MISS, 1 s above the range |
| call 2 end \|F\| | 2.3e-6 (1.4e-6 to 3.5e-6) | 2.61e-6, hit | same | 2.69e-6, hit |

Call 2 durations (state 1 to state 2): W33 2,259 s, W34 2,272, W35 2,261, W36 2,249, W37 2,259, W38 2,246, W39 2,253, W40 2,247. Both of this pair sit inside the earlier six (2,246 to 2,272 s): the build is over and cost nothing in call 2. My point row used 2,212 s, 34 to 60 s below the logged runs, the same kind of slip as call 1 (taken from memory, not from these logs); the two ends missed their ranges by 7 s and 1 s because call 1 had already run 86 s later than the point, so the misses are mine, not the build's.
Chord after call 2: W39 "chord 0: max|F| 2.61e-06 -> 1.76e-06 rejected" at 00:07:05 (0 taken, 1 rejected), so Newton call 3 started 00:07:05 and is the last Newton call by the earlier runs' pattern. The 0.5/0.5 split of "last call is call 3 or 4" resolves to call 3 at W39 if call 3 is the last. W40's chord line is scored in the next section.
Open rows: the last Newton call end |F|, final |F|, wall, ends (00:47:41 and 00:48:10), Delta - Delta0, diff, d6, walk check, waited. W39 projected end: call 3 start 00:07:05 plus the 2,483 s that W37 took from call 3 start to end (22:07:32 to 22:48:55 incl. 3 Newton solves with chord 28 s) is 00:48:28, inside the range (00:47:00 to 00:49:30).

## W39 and W40 end scored, 00:49 UTC (W39 ended 00:48:28, W40 ended 00:48:54), against the 23:20:01 revised rows, and the original 20:52:41 rows

W40's chord after call 3: 11 taken, 0 rejected (W39 the same, 11 taken, 0 rejected), final |F| 8.86e-28. Both pairs were "0 taken, 1 rejected" after call 2, so call 3 was the last Newton call, as for W33 to W38.

| Row | W39 (n40) forecast | actual | W40 (n41) forecast | actual |
|---|---|---|---|---|
| last Newton call end \|F\| | 2.5e-8 (3e-9 to 1e-7) revised; 6e-9 (5e-10 to 3e-8) original | 5.02e-8, hit in the revised range, 2.0 times the revised point, above the original range | same | 4.48e-8, hit in the revised range, 1.8 times the revised point, above the original range |
| final \|F\| | 2e-27 (3e-28 to 1e-26) | 1.07e-27, hit | same | 8.86e-28, hit |
| Delta - Delta0 | -3.3222e-9 (-3.3280 to -3.3170) revised; -3.3162e-9 original | -3.325285e-9, hit, 3.1e-12 below the revised point | -3.2765e-9 (-3.2845 to -3.2685) revised; -3.2656e-9 original | -3.279904e-9, hit, 3.4e-12 below the revised point |
| diff to the lane's previous point | +85e-12 (+80 to +90) | +81.82e-12, hit | +89e-12 (+83 to +96) | +85.89e-12, hit |
| d6 | -0.3e-12 (-3e-12 to +3e-12) | +1.94e-12, hit | same | -0.17e-12, hit |
| walk check | yes | yes | yes | yes |
| waited | 0 s | 0 s, hit | 0 s | 0 s, hit |
| end | 00:47:41 (00:47:00 to 00:49:30) | 00:48:28, hit, 47 s after the point | 00:48:10 (00:47:30 to 00:50:00) | 00:48:54, hit, 44 s after the point |
| wall | 7,075 s (7,030 to 7,160) | 7,121.7 s, hit | same | 7,118.9 s, hit |

The steps of Delta - Delta0 by point (e-12): n36 +32.28, n37 +35.78, n38 +38.67, n39 +41.30, n40 +40.51, n41 +45.38. The 20:52 and 23:20 rows assumed the steps keep slowing (increments +3.50, +2.89, +2.64). The n40 step is 0.79 below the n39 step and the n41 step is 4.87 above the n40 step, so the increments are now -0.79 and +4.87, not a smooth +2.4. The two points sit on opposite lanes (n40 lane B, n41 lane A), and each is a hit against a range of about 10e-12 wide, so this forecast cannot tell a lane offset of a few e-12 from scatter. d6 stays inside 2e-12 against the bar 5e-11.
The wall of both runs, 7,119 to 7,122 s, is 31 to 57 s above W33 to W38's (7,065 to 7,088 s). The m381 build overlapped call 1 of both and cost 43 to 55 s there (call 1 lasted 2,326 s against 2,271 to 2,283 s); the rest of the difference is inside the spread of the earlier walls.

## W41 and W42 starts scored, 00:50 UTC (W41 started 00:49:15, W42 00:49:43, on venv-1294), against the 23:20:01 forecast

| Row | W41 (n42, lane B) forecast | actual | W42 (n43, lane A) forecast | actual |
|---|---|---|---|---|
| BUILD | no (P 0.95) | no, "control keep did not fail at KEEP: (rc 1)", hit | no (P 0.95) | no, same, hit |
| pilot start after the end of the run it follows | 50 s (44 to 130) | 47 s, hit | 50 s (44 to 130) | 49 s, hit |
| state 0 \|F\| | 4.67e-2 (4.0e-2 to 5.1e-2) | 4.68e-2, hit | 4.69e-2 (4.0e-2 to 5.1e-2) | 4.70e-2, hit |
| state 0 wall | 32 s (28 to 45) | 27 s, MISS, 1 s below the range | 32 s (28 to 45) | 37 s, hit |
| state 0 Delta - Delta0 | not forecast | +8.55e-17 | not forecast | -1.01e-16 |
| venv, kernel, script | not forecast (the plan: venv-1294, so ef0caf8d) | venv-1294, .so ef0caf8d680c6dfebf27e6ec44aefa8b624e11cb19c1ebf4e59a535122c4d942, pjo_d.sh 39a2fedc... (read from run_W41.out.venv) | same | same (run_W42.out.venv) |

Delta0 of the walk checks: W41 2.05858345056607125683, W42 2.05807882584924807090. The state 0 margins, 2.736e-4 (W41) and 2.659e-4 (W42), are those of the copy starts at the new D; the B1 margin rows of the 23:20 table are of the converged states and are open.
Hold: touched h22/lane_stop.txt at 00:50:12, after both starts, so each lane exits at its loop top when its run and walk check end (lane_b4.sh lines 27 and 31), for the bench of PR #1295 (t5 m388). The file is excluded from push5.sh's rsync.

t5 m390 (00:58 UTC): the walls of W41 and W42 are on venv-1294 (the PR #1294 engine), so they are not scored as a like-for-like speed against W39/W40. Their wall rows stay in the table for the record.

## W41 and W42 call 1 scored and call 2 and end forecast, 01:36 UTC (W41 call 1 ended 01:35:52, W42 01:36:09; call 2 of both started about 01:36 and no call 2 line is read yet)

| Row | W41 (n42) forecast | actual | W42 (n43) forecast | actual |
|---|---|---|---|---|
| call 1 end \|F\| | 3.0e-4 (1.5e-4 to 5e-4) | 3.21e-4, hit | same | 3.24e-4, hit |
| call 1 duration (call start to state 1) | 2,340 s (2,280 to 2,450), written 23:20 with the build "running throughout" | 2,770 s (00:49:42 to 01:35:52), MISS, 320 s above the range | same | 2,748 s (00:50:21 to 01:36:09), MISS, 298 s above |

Call 1 of W39 and W40 took 2,326 s with the m381 build running 27 min of it; W33 to W38 took 2,271 to 2,283 s with nothing beside them. W41/W42's call 1 is 420 to 500 s longer than those, and two things changed together: the PR #1295 build ran the whole call (4 jobs, 45+ min; rustc 8.4 GB; machine load 17.7 to 30) and the pilot now runs on venv-1294 (the PR #1294 engine; t5 says the walls are not like-for-like). One pair cannot separate them. Test: the build ends in the next 5 to 20 min, so call 2 sees it for only that part; if the engine is the cause, call 2 lasts about 2,750 s as call 1 did, and if the build is, about 2,300 to 2,500 s.

Forecast for the rows still open, written with call 2 about 5 min old:

| Row | W41 (n42) | W42 (n43) |
|---|---|---|
| call 2 duration | 2,450 s (2,250 to 2,800); engine-cause 2,750, build-cause 2,300 to 2,500 | same |
| call 2 end | 02:16:40 (02:13 to 02:23) | 02:17:00 (02:13 to 02:23) |
| call 2 end \|F\| | 2.7e-6 (1.6e-6 to 4e-6; W39 2.61e-6, W40 2.69e-6) | same |
| chord after call 2 | 0 taken, 1 rejected (P 0.6), else 1 taken, 1 rejected | same |
| last Newton call end \|F\| | 5e-8 (6e-9 to 2e-7) | same |
| final \|F\| | 1e-27 (3e-28 to 1e-26) | same |
| Delta - Delta0 | -3.2342e-9 (-3.2450 to -3.2230), step +45.7e-12 (+41 to +52) | -3.1862e-9 (-3.2020 to -3.1700), step +48e-12 (+41 to +55) |
| diff to the lane's previous point | +91e-12 (+85 to +98) | +94e-12 (+87 to +103) |
| d6 | 0 (-3e-12 to +3e-12) | same |
| wall | 7,900 s (7,200 to 8,600) | same |
| end | 03:01 (02:50 to 03:12) | 03:01 (02:50 to 03:12) |
| walk check | yes (P 0.9) | yes (P 0.9) |
| waited | 0 s | 0 s |

The Delta rows: W40's -3.279904e-9 plus the step. The steps of Delta - Delta0 (e-12) n36 to n41 were 32.28, 35.78, 38.67, 41.30, 40.51, 45.38; the point +45.7 holds the last step and the range covers a fall to 41 and a rise to 52. The bench starts when both end, so it starts about 03:02 against the 02:50 of its forecast.

## W41 and W42 call 2 scored, revised ends, 02:22 UTC (W41 call 2 ended 02:21:01, W42 02:21:24), against the 01:36 forecast

| Row | W41 (n42) forecast | actual | W42 (n43) forecast | actual |
|---|---|---|---|---|
| call 2 duration (01:35:52 / 01:36:09 to state 2) | 2,450 s (2,250 to 2,800) | 2,709 s, hit | same | 2,715 s, hit |
| call 2 end | 02:16:40 (02:13 to 02:23) | 02:21:01, hit, 4.4 min after the point | 02:17:00 (02:13 to 02:23) | 02:21:24, hit, 4.4 min after the point |
| call 2 end \|F\| | 2.7e-6 (1.6e-6 to 4e-6) | 2.19e-6, hit | same | 4.04e-6, MISS, 0.04e-6 above the range |
| chord after call 2 | 0 taken, 1 rejected (P 0.6) | 1 taken, 1 rejected (the other outcome; the pilot goes to Newton call 4) | same | 0 taken, 1 rejected (Newton call 3 started 02:21:51, the last call) |

Call durations on the venv-1294 pilot, W41 and W42 (s): call 1 2,770 and 2,748, call 2 2,709 and 2,715. On venv-1274, W33 to W38: call 1 2,271 to 2,283, call 2 2,246 to 2,272. The PR #1295 build (4 jobs) ran the whole of call 1 and the first 11.5 min (690 s) of call 2. The m381 build overlapped 1,620 s of W39/W40's call 1 and cost 43 to 55 s there, about 3% of the overlap. At that rate the build cost about 80 s of call 1 (2,770 s) and about 20 s of call 2, so it explains about 80 of call 1's 490 s and about 20 of call 2's 450 s excess. Call 2 spent 2,000 s with no build and still took 2,709 s, 19% above the venv-1274 runs. The engine of PR #1294 (venv-1294) is the likely cause, not separated from the machine's heavier load (the compile ran beside both lanes: 20 threads on 18 cores); the bench's base runs, which use venv-1294 alone, measure it as a time per step.

Open rows revised for the engine's pace (the last call and the chord phase of W33 to W39 took 2,433 to 2,483 s; times 1.19 is 2,900 to 2,960 s):

| Row | W41 (n42) | W42 (n43) |
|---|---|---|
| last Newton call | call 4, started about 02:22:15 | call 3, started 02:21:51 |
| last Newton call end \|F\| | 5e-8 (6e-9 to 2e-7) (unchanged) | same |
| final \|F\| | 1e-27 (3e-28 to 1e-26) (unchanged) | same |
| end | 03:10:30 (03:02 to 03:20), replaces 03:01 | 03:11:20 (03:03 to 03:21), replaces 03:01 |
| wall | 8,400 s (7,800 to 9,000), replaces 7,900 | 8,450 s (7,850 to 9,050) |
| Delta - Delta0, diff, d6, walk check, waited | unchanged from the 01:36 table | unchanged |

The bench starts after both have ended and I have pushed and reported them: about 03:15, replacing 03:02 (I1295-mm5/forecast.md revised below its table).

## W41 and W42 ended, scored, 03:11 UTC (W41 ended 03:10:44, W42 03:10:59), against the 01:36 table as revised at 02:22

| Row | W41 (n42) forecast | actual | W42 (n43) forecast | actual |
|---|---|---|---|---|
| last Newton call (W41 call 4, W42 call 3) duration | 2,433 to 2,483 s times 1.19 (about 2,900 s) with the chord phase | 2,724 s to its state, 4.5 min more with the chord phase | same | 2,721 s to its state |
| last Newton call end \|F\| | 5e-8 (6e-9 to 2e-7) | 4.70e-8, hit | same | 8.96e-8, hit |
| chord after the last call | not forecast | 10 taken, 0 rejected | not forecast | 13 taken, 0 rejected |
| final \|F\| | 1e-27 (3e-28 to 1e-26) | 4.91e-27, hit | same | 7.81e-28, hit |
| Delta - Delta0 | -3.2342e-9 (-3.2450 to -3.2230) | -3.234235e-9, hit; step +45.67e-12 vs +45.7 | -3.1862e-9 (-3.2020 to -3.1700) | -3.192566e-9, hit; step +41.67e-12 vs +48 |
| diff to the lane's previous point | +91e-12 (+85 to +98) | +91.05e-12, hit | +94e-12 (+87 to +103) | +87.34e-12, hit at the lower edge |
| d6 | 0 (+-3e-12) | -4.07e-12, MISS (1e-12 outside) | same | +7.93e-12, MISS (5e-12 outside) |
| wall | 8,400 s (7,800 to 9,000), revised 02:22 | 8,489 s, hit | 8,450 s (7,850 to 9,050) | 8,476 s, hit |
| end | 03:10:30 (03:02 to 03:20), revised 02:22 | 03:10:44, hit | 03:11:20 (03:03 to 03:21) | 03:10:59, hit |
| walk check | yes (P 0.9) | yes, hit | yes (P 0.9) | yes, hit |
| waited | 0 s | 0 s, hit | 0 s | 0 s, hit |

Rows scored in this block: 18; misses: 2 (both d6). With the call 1 (2), call 2 (2) and state 0 (1) misses already scored above: 7 misses of 40 rows for W41/W42.

Pace of the venv-1294 pilot, calls to their states (s): call 1 2,770 and 2,748, call 2 2,709 and 2,715, last call 2,724 and 2,721. The PR #1295 build ran during all of call 1 and the first 11.5 min of call 2, and its end left call 2's and the last call's durations unchanged to within 10 s (2,709/2,715 against 2,724/2,721). So the build cost at most about 40 s of call 1. Against W33 to W38 on venv-1274 (call 1 2,271 to 2,283 s, call 2 2,246 to 2,272 s, last call plus chord 2,433 to 2,483 s) the calls are 19% slower with the same pilot (d069412f), the same two lanes, the same threads and the same load. The one difference is the venv (hpkernel .so ef0caf8d against 2390544a). The cause is the engine of PR #1294 (multidouble 10.3.0 and its crates) unless something else on the machine changed; the bench measures a step on venv-1294 alone but has no venv-1274 arm. I ask t5 whether to add one (not run without release).

Delta - Delta0 and its steps by point (e-12 steps; d6 e-12):

| n | Delta - Delta0 (e-9) | step | d6 |
|---|---|---|---|
| 40 | -3.325285 | +40.51 | +1.94 |
| 41 | -3.279904 | +45.38 | -0.17 |
| 42 | -3.234235 | +45.67 | -4.07 |
| 43 | -3.192566 | +41.67 | +7.93 |

The two lanes' own steps (n38, n40, n42: +38.67, +40.51, +45.67; n39, n41, n43: +41.30, +45.38, +41.67) both rise then fall. d6 grows in size (2, 0.2, 4, 8e-12) but stays 6 to 25 times under the bar. The fresh-chart offset scatter is still a question.

The next pair W43 (n44, lane B, D 3.0095625) and W44 (n45, lane A, D 3.00953125) starts after the bench. Forecast then, from the steps above: Delta - Delta0 n44 -3.1446e-9 (-3.1600 to -3.1280), step +48e-12 (+40 to +56); n45 -3.1036e-9 (-3.1200 to -3.0870), step +41e-12 (+33 to +50) (-3.192566e-9 plus 48e-12, then plus 41e-12; the 03:11 text had -3.1441 and -3.1033, an arithmetic slip, corrected in place); d6 within 1e-11 of 0 (wider than the +-3e-12 that missed); wall on venv-1294 8,480 s (8,000 to 9,100) with no other job; call 1, 2 and the last call each 2,720 s (2,600 to 2,900) alone with the other lane.

## W43/W44 forecast revised for venv-1274, 06:40 UTC 2026-12-16, before they start (t5 m397: lanes resume on venv-1274)

Both lanes run `pjo_d.sh` on /Users/nathan/Source/venv-1274 (lane_venv.txt), the kernel of W33-W40; lane B starts W43 (n44, D 3.0095625), lane A starts W44 (n45, D 3.00953125), each with the other lane running and nothing else. The Delta - Delta0 forecast above stands (n44 -3.1446e-9, step +48e-12; n45 -3.1036e-9, step +41e-12; d6 within 1e-11 of 0). Times replace the venv-1294 ones above:

| Row | W43 | W44 |
|---|---|---|
| each Newton call | 2,270 s (2,200 to 2,400) | 2,270 s (2,200 to 2,400) |
| calls within 5% of W33-W38's 2,246 to 2,283 s | P 0.85 | P 0.85 |
| wall | 7,100 s (6,950 to 7,500) | 7,100 s (6,950 to 7,500) |
| final \|F\| | 1e-27 (3e-28 to 1e-26) | same |
| walk check | yes, P 0.9 | yes, P 0.9 |
| start after the build step | about 2 min | about 2 min |

The venv-1274 calls were 2,246-2,283 s and the walls 7,044-7,122 s (W33-W40); on venv-1294 W41/W42 took calls of 2,709-2,770 s and walls of 8,489 and 8,475 s (wall ratio 1.198). If W43/W44 on venv-1274 come back near 2,270 s, the slowdown of W41/W42 was the kernel at 10 threads and two lanes (the bench's 4.8% at 6 threads in one process did not show it); if they stay near 2,700 s, the cause is not the kernel.

## W43/W44 scored, 08:39 UTC 2026-12-16 (venv-1274, pilots 06:41:15 to 08:37:49 / 08:37:39, walk checks 08:37:49 / 08:38:09)

| Row | W43 forecast | W43 actual | W44 forecast | W44 actual |
|---|---|---|---|---|
| Delta - Delta0 | -3.1446e-9 (-3.1600 to -3.1280) | -3.139303e-9 hit | -3.1036e-9 (-3.1200 to -3.0870) | -3.095511e-9 hit |
| step from the point before | +48e-12 (+40 to +56) | +53.26e-12 hit | +41e-12 (+33 to +50) | +43.79e-12 hit |
| d6 within 1e-11 of 0 | | -8.205e-12 hit (inside by 18%) | | +3.548e-12 hit |
| each Newton call | 2,270 s (2,200 to 2,400) | 2,266, 2,218, 2,228 hit | 2,270 s (2,200 to 2,400) | 2,263, 2,238, 2,186 (last call 14 s under the range: miss) |
| calls within 5% of 2,246 to 2,283 s (P 0.85) | | yes hit | | yes hit |
| wall | 7,100 s (6,950 to 7,500) | 6,993.6 s hit | 7,100 s (6,950 to 7,500) | 6,983.9 s hit |
| final \|F\| | 1e-27 (3e-28 to 1e-26) | 2.84e-27 hit | same | 9.71e-27 hit (at the upper edge) |
| walk check yes (P 0.9) | | yes hit | | yes hit |
| pilot start after the build step, "about 2 min" | | 48 s: miss (the builds said BUILD no at B1, as on W37-W42, and the copy start follows at once) | | 48 s: miss |

Newton calls on venv-1274, from the logs: W43 2,266 / 2,218 / 2,228 s; W44 2,263 / 2,238 / 2,186 s (W44's third call is labeled call 4 because its chord 0 after call 2 was taken, 2.84e-6 to 1.38e-6, 1 taken and 1 rejected). Against W37-W40's 2,246 to 2,326 s the six calls are on average 1% lower (mean 2,233 s). W41/W42 on venv-1294 had 2,709 to 2,770 s. Walls 6,993.6 and 6,983.9 s (mean 6,989 s) against W33-W40's mean 7,082 s (-1.3%) and W41/W42's mean 8,482 s (-17.6%). The 19% of W41/W42 is the kernel (venv-1294) at 10 threads with two lanes: it is gone on venv-1274 under the same load. User CPU 58,462 and 58,502 s, sys 110 and 109 s, maximum resident set 2.91 and 2.93 GB (record peak_rss_mb 2,777 and 2,790).

## W45/W46 forecast, written 08:39 UTC 2026-12-16 AFTER their pilots started (disclosed): before any of their calls ended

The lanes continued on their own after W43/W44 (no stop file, no stop order at W44): lane B started W45 (n46, D 3.0095) at 08:38:33 and lane A W46 (n47, D 3.00946875) at 08:38:55, both from the copy start (BUILD no at B1 as before), venv-1274, 10 threads, nice 10. The forecast below was written about a minute after the starts, from the series of Delta - Delta0 steps in probe_stop.txt (n33 to n45: +20.7, +23.7, +28.3, +32.3, +35.8, +38.7, +41.3, +40.5, +45.4, +45.7, +41.7, +53.3, +43.8, in e-12; d6 alternates in sign with a growing amplitude: +0.5, -1.8, +1.9, -0.2, -4.1, +7.9, -8.2, +3.5, in e-12).

| Row | W45 (n46) | W46 (n47) |
|---|---|---|
| Delta - Delta0 | -3.0485e-9 (-3.0575 to -3.0395) | -3.0005e-9 (-3.0180 to -2.9830) |
| step from the point before | +47e-12 (+38 to +56) | +48e-12 (+38 to +58) |
| d6 | within 1.2e-11 of 0 (P 0.85), sign + if the alternation goes on | within 1.2e-11 of 0, sign - if it goes on |
| walk check yes | P 0.9 | P 0.9 |
| each Newton call | 2,240 s (2,150 to 2,350) | 2,240 s (2,150 to 2,350) |
| wall | 7,000 s (6,900 to 7,300), ends about 10:35 | 7,000 s (6,900 to 7,300), ends about 10:36 |
| final \|F\| | 3e-27 (3e-28 to 1e-26) | 3e-27 (3e-28 to 1e-26) |
| first call ends | about 09:16 | about 09:16 |

## W45/W46 scored, 10:37 UTC (the forecast above was written after their starts, disclosed there)

Lane records: W45 started 08:38:33, ended 10:35:28 (walk check 10:35:28); W46 started 08:38:55, ended 10:36:25. Both converged on tol, 3 Newton calls and 11 / 14 chords taken (0 rejected after call 3; each call's first chord rejected, as in W43/W44), rc 0, venv-1274, 10 threads, rev d069412f.

| Row | W45 (n46) forecast | W45 actual | W46 (n47) forecast | W46 actual |
|---|---|---|---|---|
| Delta - Delta0 | -3.0485e-9 (-3.0575 to -3.0395) | -3.049461e-9 hit | -3.0005e-9 (-3.0180 to -2.9830) | -3.001145e-9 hit |
| step from the point before (n45, n46) | +47e-12 (+38 to +56) | +46.05e-12 hit | +48e-12 (+38 to +58) | +48.32e-12 hit |
| d6 | within 1.2e-11 of 0, sign + | +1.086e-12 hit (the sign, see below) | within 1.2e-11 of 0, sign - | -3.250e-12 hit (the sign, see below) |
| call 1 (s) | 2,240 (2,150 to 2,350) | 2,290 hit | same | 2,300 hit |
| call 2 (s) | same | 2,231 hit | same | 2,210 hit |
| call 3 (s) | same | 2,224 hit | same | 2,225 hit |
| wall (s) | 7,000 (6,900 to 7,300) | 7,014.7 hit | same | 7,049.4 hit |
| ends | about 10:35 | 10:35:28 hit | about 10:36 | 10:36:25 hit |
| final \|F\| | 3e-27 (3e-28 to 1e-26) | 1.947e-27 hit | same | 1.749e-27 hit |
| walk check yes | P 0.9 | yes hit | P 0.9 | yes hit |

Miss in the d6 premise: the forecast said sign + for W45 "if the alternation goes on". The series before it ended n44 -8.205e-12 (W43), n45 +3.548e-12 (W44), so an alternation going on gives - at n46 and + at n47, the opposite of what I wrote. The signs I wrote happened, the alternation did not: d6 n44 to n47 is -8.205, +3.548, +1.086, -3.250 (e-12), the amplitude falls 8.2, 3.5, 1.1, 3.3 and n45, n46 share a sign. t5's reading of the alternation as a fixed offset between the lanes (about 1.3e-13 in Delta) predicts a sign alternating with every point (lanes B, A, B, A = n44, n45, n46, n47: -, +, -, +); n46 and n47 do not follow it. The offset reading is not supported by these two points, and I do not replace it with another cause.

Other numbers: peak_rss_mb 2,810.9 (W45) and 2,749.0 (W46); /usr/bin/time: user 58,419 and 58,513 s, sys 111.1 and 110.7 s, max resident 2.947 and 2.883 GB. Walls against W43/W44 (6,993.6 / 6,983.9): +21.1 s (+0.3%) and +65.5 s (+0.9%), with the six checks of the planchk running during call 1 and, for the point checks of W45/W46, during W47/W48's call 1. Own plan steps 2531 (W45) and 2601 (W46) against 2545 and 2549 (W43, W44), stored 2431: not monotone.

## W47/W48 forecast, written 10:40 UTC AFTER their starts (W47 10:36:15, W48 10:37:23; call 1 from 10:36:44 and 10:38:14), disclosed

Lanes go on by themselves (m401). W47 = lane B, n48, D 3.0094375; W48 = lane A, n49, D 3.00940625; both from the copy start (BUILD no at B1, as W37 on), venv-1274, 10 threads. Delta - Delta0 steps n44 to n47: +53.3, +43.8, +46.05, +48.32 (e-12), mean 47.9; the step has not stopped rising since n34 (+23.7) but the rise is slower.

| Row | W47 (n48) | W48 (n49) |
|---|---|---|
| Delta - Delta0 | -2.9531e-9 (-2.9620 to -2.9440) | -2.9041e-9 (-2.9180 to -2.8900) |
| step from the point before | +48e-12 (+39 to +57) | +49e-12 (+39 to +59) |
| d6 | within 1.2e-11 of 0 (P 0.85); sign not forecast (the alternation did not continue at n46, n47) | same |
| each call | 2,240 s (2,150 to 2,350) | same |
| wall | 7,030 s (6,900 to 7,300), ends about 12:33 | same, ends about 12:34 |
| final \|F\| | 3e-27 (3e-28 to 1e-26) | same |
| walk check yes | P 0.9 | P 0.9 |
| call 1 end | about 11:14 | about 11:15 |
| point check, own \|F\| | 5e-24 (5e-25 to 2e-22) | 1e-23 (1e-24 to 1e-21) |
| own above 1e-20 (stop file) | P 0.02 | P 0.04 |
| stored ratio within 10 | P 0.97 | P 0.97 |

## W47/W48 scored, 12:37 UTC (forecast written after their starts, disclosed above)

Lane records: W47 10:36:15 to 12:32:13, wall 6,958.2 s; W48 10:37:23 to 12:33:37, wall 6,973.9 s. Both converged on tol, 3 Newton calls, 17 chords taken and 0 rejected after call 3 (each call's first chord rejected as before), rc 0, venv-1274, 10 threads, rev d069412f.

| Row | W47 (n48) forecast | W47 actual | W48 (n49) forecast | W48 actual |
|---|---|---|---|---|
| Delta - Delta0 | -2.9531e-9 (-2.9620 to -2.9440) | -2.958690e-9 hit (5.6e-12 below the point) | -2.9041e-9 (-2.9180 to -2.8900) | -2.916984e-9 hit (1.0e-12 inside the lower edge) |
| step from the point before | +48e-12 (+39 to +57) | +42.46e-12 hit | +49e-12 (+39 to +59) | +41.71e-12 hit |
| d6 | within 1.2e-11 of 0 (P 0.85) | +1.623e-12 hit | same | +2.41e-13 hit |
| call 1 (s) | 2,240 (2,150 to 2,350) | 2,227 hit | same | 2,249 hit |
| call 2 (s) | same | 2,186 hit | same | 2,194 hit |
| call 3 (s) | same | 2,169 hit | same | 2,157 hit |
| wall (s) | 7,030 (6,900 to 7,300) | 6,958.2 hit | same | 6,973.9 hit |
| ends | about 12:33 | 12:32:13 hit | about 12:34 | 12:33:37 hit |
| final \|F\| | 3e-27 (3e-28 to 1e-26) | 1.462e-27 hit | same | 5.854e-28 hit |
| walk check yes | P 0.9 | yes hit | P 0.9 | yes hit |
| call 1 end | about 11:14 | 11:13:51 hit | about 11:15 | 11:15:43 hit |

The step has turned: n44 to n49 steps +53.3, +43.8, +46.05, +48.32, +42.46, +41.71 (e-12). My forecast wrote that the step "has not stopped rising"; both actual steps are inside the ranges but 5.5 and 7.3e-12 under the points, and under the three before them. Not a miss of a range, a miss of the tendency.
d6 n44 to n49: -8.205, +3.548, +1.086, -3.250, +1.623, +0.241 (e-12): 31 to 200 times under the bar 5e-11, the amplitude falling.
Call times drift down: call 3 of W37-W40 2,249 to 2,267 s, W43 to W46 2,186 to 2,228 s, W47/W48 2,169 and 2,157 s (call 3 has no overlap with a check in any of these). I do not know the cause; the six W45/W46 checks overlapping W47's call 1 did not lengthen it (2,227 s, against 2,290 s for W45's call 1).
CPU and memory: user 57,466 and 57,740 s, sys 106.4 and 106.5 s, max resident 2.92 and 2.87 GB (record peak_rss_mb 2,788 and 2,737). Own plan steps 2601 and 2654 (stored 2431).

## W49/W50 forecast, written 12:37 UTC AFTER their starts (W49 12:33:00, W50 12:34:51; call 1 from 12:33:28 and 12:35:42), disclosed

W49 = lane B, n50, D 3.009375; W50 = lane A, n51, D 3.00934375; both from the copy start (BUILD no at B1), venv-1274, 10 threads. Steps n46 to n49: +46.05, +48.32, +42.46, +41.71 (e-12), the last two falling.

| Row | W49 (n50) | W50 (n51) |
|---|---|---|
| Delta - Delta0 | -2.8760e-9 (-2.8840 to -2.8680) | -2.8360e-9 (-2.8520 to -2.8200) |
| step from the point before | +41e-12 (+33 to +49) | +40e-12 (+31 to +49) |
| d6 | within 1.2e-11 of 0 (P 0.88), sign not forecast | same |
| each call | 2,200 s (2,120 to 2,320) | same |
| wall | 6,980 s (6,850 to 7,250), ends about 14:29 | same, ends about 14:31 |
| final \|F\| | 1.5e-27 (2e-28 to 1e-26) | same |
| walk check yes | P 0.9 | P 0.9 |
| call 1 end | about 13:10 | about 13:12 |
| point check, own \|F\| | 4e-22 (4e-23 to 1e-20) | 7e-22 (5e-23 to 3e-20) |
| own above 1e-20 (stop file) | P 0.07 | P 0.12 |
| stored ratio within 10 | P 0.97 | P 0.97 |
| gate first fires at | W49 0.07, W50 0.08, W51 0.15, W52 0.15, W53 or later 0.55 | |

## W49/W50 scored, 14:36 UTC (forecast written after their starts, disclosed above)

Lane records: W49 12:33:00 to 14:29:30, wall 6,989.5 s (time -l real); W50 12:34:52 to 14:29:56, wall 6,904.8 s. Both converged on tol, 3 Newton calls, chords after call 3: 18 (W49) and 12 (W50), 0 rejected after call 3, rc 0, venv-1274, 10 threads, rev d069412f. Both walk checks say yes. Both lanes stopped on `lane_stop.txt` (t5 m404) and started no W51/W52.

| Row | W49 (n50) forecast | W49 actual | W50 (n51) forecast | W50 actual |
|---|---|---|---|---|
| Delta - Delta0 | -2.8760e-9 (-2.8840 to -2.8680) | -2.878802e-9 hit (2.8e-12 below the point) | -2.8360e-9 (-2.8520 to -2.8200) | -2.850754e-9 hit (14.8e-12 below the point, 1.2e-12 inside the lower edge) |
| step from the point before | +41e-12 (+33 to +49) | +38.18e-12 hit | +40e-12 (+31 to +49) | +28.05e-12 MISS (2.95e-12 below the range) |
| d6 | within 1.2e-11 of 0 (P 0.88) | -3.499e-12 hit | same | +3.888e-12 hit |
| call 1 (s) | 2,200 (2,120 to 2,320) | 2,187 hit | same | 2,228 hit |
| call 2 (s) | same | 2,215 hit | same | 2,207 hit |
| call 3 (s) | same | 2,177 hit | same | 2,158 hit |
| wall (s) | 6,980 (6,850 to 7,250) | 6,989.5 hit | same | 6,904.8 hit |
| ends | about 14:29 | 14:29:30 hit | about 14:31 | 14:29:56 (1 min early) hit |
| final \|F\| | 1.5e-27 (2e-28 to 1e-26) | 1.505e-27 hit (on the point) | same | 4.566e-27 hit |
| walk check yes | P 0.9 | yes hit | P 0.9 | yes hit |
| call 1 end | about 13:10 | 13:09:55 hit | about 13:12 | 13:12:50 hit |

The step series n44 to n51 (e-12): +53.3, +43.8, +46.05, +48.32, +42.46, +41.71, +38.18, +28.05. The forecast held the step near 40 to 41; W50's is the largest single drop of the series (10.1e-12) and under my range. I have no cause.
d6 n44 to n51 (e-12): -8.205, +3.548, +1.086, -3.250, +1.623, +0.241, -3.499, +3.888. Alternating signs again in the last two points, as they did at n44 to n47; amplitude 1e-12 to 4e-12, 13 to 14 times under the bar 5e-11. The d6 values from n44 to n51 do not settle into a decay or a growth; I do not forecast their sign.
Call 3 held: W47/W48 2,169 and 2,157 s, W49/W50 2,177 and 2,158 s (the downward drift stopped). No check overlapped any call 3.
CPU and memory: user 57,500.6 and 57,602.0 s, sys 105.6 and 106.1 s, max resident 2.92 and 2.88 GB (record peak_rss_mb 2,788.6 and 2,744.9). Own plan steps 2735 and 2725 (stored 2431).
The per-point check is scored in planchk/forecast.md. The probabilities I gave for the gate firing first at W49 (0.07) or W50 (0.08) are moot: it did not fire and the lanes stopped on t5's plan.

## W51/W52 forecast, 2026-12-16 15:13 UTC (written before the lanes start; t5 m407: restart on the old plan, lane_b4.sh B 10 52 and lane_a4.sh A 10 53, sources W49's and W50's npz)

Basis: W47 to W50 (calls 2,157 to 2,249 s, wall 6,904 to 7,049 s, 1 Newton call round 1 then chords), own |F| x3.66 per point (W43 to W50), step series n44..n51 +53.3 +43.8 +46.05 +48.32 +42.46 +41.71 +38.18 +28.05 (e-12).

| Row | W51 (lane B, n52) | W52 (lane A, n53) |
|---|---|---|
| build verdict | not passed (as W49/W50: KEEP control), copy start | same |
| calls 1 / 2 / 3 | 2,190 s (2,100 to 2,300) each | same |
| chords after call 3 | 12 (0 to 25) | 12 (0 to 25) |
| final \|F\| | below 1e-26, 3e-27 (1e-28 to 1e-26) | same |
| wall | 6,950 s (6,700 to 7,300) | 6,950 s (6,700 to 7,300) |
| step Delta-Delta0 (e-12) | +30 (+12 to +45) | +25 (+5 to +45) |
| d6 within the bar 5e-11 | P 0.95 | P 0.95 |
| walk check yes | P 0.95 | P 0.93 |
| own-plan \|F\| (point check) | 4.2e-21 (1.5e-21 to 1.2e-20) | 1.5e-20 (4e-21 to 5e-20) |
| own \|F\| <= 1e-20 (gate passes) | P 0.85 | P 0.30 |
| stored \|F\| within 10x of the record | P 0.97 | P 0.97 |

Then the gate fires after W52 with P 0.70 and the lanes stop for t5.

## W51/W52 scored, 17:20 UTC (forecast above written 15:13, before the lanes started; pilots 15:14:43 to 17:11:57 and 15:14:44 to 17:15:43)

| Row | forecast | W51 | W52 |
|---|---|---|---|
| build verdict | not passed, copy start | not passed (KEEP control), copy start: hit | same: hit |
| calls 1 / 2 / 3 | 2,190 s (2,100 to 2,300) | 2,228.9 / 2,207.2 / 2,197.0 s: hit | 2,223.8 / 2,226.6 / 2,210.9 s: hit |
| chords after call 3 | 12 (0 to 25) | 14 taken, 1 rejected: hit | 29 taken, 1 rejected: MISS (over; chord_max is 30) |
| final \|F\| | 3e-27 (1e-28 to 1e-26) | 2.818e-27: hit | 5.112e-27: hit |
| wall | 6,950 s (6,700 to 7,300) | 7,033.5 s: hit | 7,259.1 s: hit (top of the range) |
| step Delta-Delta0 | W51 +30e-12 (+12 to +45), W52 +25e-12 (+5 to +45) | +53.15e-12: MISS (8e-12 over) | +36.94e-12: hit |
| d6 within the bar 5e-11 | P 0.95 | -4.476e-12: hit | +3.103e-12: hit |
| walk check yes | P 0.95 / 0.93 | yes: hit | yes: hit |
| own-plan \|F\| | W51 4.2e-21 (1.5e-21 to 1.2e-20), W52 1.5e-20 (4e-21 to 5e-20) | 2.285e-21: hit (below the point) | 4.960e-20: hit at the top of the range (3.3x the point) |
| own \|F\| <= 1e-20 | P 0.85 / 0.30 | pass: hit | FAIL: as forecast (P 0.70 of a stop) |
| stored \|F\| within 10x of the record | P 0.97 | ratio 1.000: hit | ratio 1.000: hit |
| user CPU / max resident | | 58,584 s / 2.91 GB | 59,460 s / 2.92 GB |

Step series n44..n53 (e-12): +53.3 +43.8 +46.05 +48.32 +42.46 +41.71 +38.18 +28.05 +53.15 +36.94. d6 n44..n53 (e-12): -8.2 +3.5 +1.1 -3.3 +1.6 +0.24 -3.5 +3.9 -4.5 +3.1.
Own |F| W43 to W52: 1.321e-25 2.588e-24 2.534e-24 6.593e-24 8.048e-23 1.115e-22 5.536e-22 1.152e-21 2.285e-21 4.960e-20; the last step is x21.7 against x1.98 before it;
x3.75e5 over 9 points is 4.0x per point (geometric). The gate (1e-20) fired at W52; lane_stop.txt was rewritten by the check (the m408 text is kept in planchk/lane_stop_m408_copy.txt).

## W53 (lane B, n54, D 3.00925) and W54 (lane A, n55, D 3.00921875), forecast written 18:04 UTC, BEFORE the lanes start (lane_b5.sh / lane_a5.sh from raw 4257a4116, sha 00d0eef5f60db1bd / 1dff2c535f426b24)

Start: W51r's and W52r's replanned npz (plan 6,031 / 6,099 steps, valley 2,771 / 2,839, outer 3,260), copy start with --D and --Delta0 of the point, no build; every later point is lane_b4.sh's / lane_a4.sh's (build step, then copy start).
Basis: R4's call 1 took 2,429 s and 2,442 s on this plan (+9% against the old 2,229 s); the old W51/W52 wall less calls was 400 s (14 chords) and 598 s (29 chords), about 13 s per chord and 220 s of states.

| Row | W53 | W54 |
|---|---|---|
| calls 1 / 2 / 3 | 2,400 s each (2,300 to 2,520) | same |
| state 0 \|F\| (copy start) | 5e-2 (1e-2 to 2e-1) | same |
| chords after call 3 | 12 (0 to 29) | 12 (0 to 29) |
| final \|F\| | 3e-27 (1e-28 to 1e-26) | 3e-27 (1e-28 to 1e-26) |
| wall | 7,700 s (7,350 to 8,150) | 7,700 s (7,350 to 8,150) |
| end | about 20:16 (20:10 to 20:25) if started 18:08 | same |
| step, Delta-Delta0 against the previous point of its lane | +40e-12 (+20 to +60) | +36e-12 (+15 to +55) |
| d6 within the bar 5e-11 | P 0.93 | P 0.93 |
| walk check yes | P 0.93 | P 0.93 |
| point check: stored \|F\| within 10x of the record | P 0.97 | P 0.97 |
| own-plan \|F\| | 5e-27 (5e-28 to 5e-25) | 5e-27 (5e-28 to 5e-25) |
| own \|F\| <= 1e-20 (gate stays) | P 0.97 | P 0.97 |

The own-|F| point rests on the 4x per point growth of W43 to W52 and on R4's final |F| (6.6e-28, 1.1e-28) as the plan's age-0 value: two points of age give about x16, which is 1e-26 and 2e-27;
I take 5e-27 and widen the range because the old plan's age is not known. Nothing else is predicted from this plan's age.

## W53/W54 scored, 20:21 UTC (forecast above written 18:04:49, lanes started 18:05:24; ends 20:15:49 / 20:17:25; walk checks yes)

| Row | forecast | W53 | W54 |
|---|---|---|---|
| calls 1 / 2 / 3 | 2,400 s each (2,300 to 2,520) | 2,422.8 / 2,426.5 / 2,480.6 s: hit | 2,428.7 / 2,442.6 / 2,481.7 s: hit |
| state 0 \|F\| | 5e-2 (1e-2 to 2e-1) | 4.95e-2: hit | 4.98e-2: hit |
| chords after call 3 | 12 (0 to 29) | 16 taken, 1 rejected: hit | 18 taken, 1 rejected: hit |
| final \|F\| | 3e-27 (1e-28 to 1e-26) | 5.101e-27: hit | 4.836e-27: hit |
| wall | 7,700 s (7,350 to 8,150) | 7,825.6 s: hit | 7,921.5 s: hit |
| end | about 20:16 (20:10 to 20:25) | 20:15:49: hit | 20:17:25: hit |
| step, Delta-Delta0 against the previous point of its lane | W53 +40e-12 (+20 to +60), W54 +36e-12 (+15 to +55) | +16.26e-12: MISS (below) | -4.19e-12: MISS (below, negative) |
| d6 within the bar 5e-11 | P 0.93 | -3.453e-12: hit | +4.728e-12: hit |
| walk check yes | P 0.93 | yes: hit | yes: hit |
| stored \|F\| within 10x of the record | P 0.97 | 1.000: hit | 1.000: hit |
| own-plan \|F\| | 5e-27 (5e-28 to 5e-25) | 5.101e-27: hit | 4.836e-27: hit |
| own \|F\| <= 1e-20 | P 0.97 | pass: hit | pass: hit |
| user CPU / max resident | | 63,449 s / 3.01 GB | 64,091 s / 2.86 GB |

Overlap with the SME build (t5 m411; build start 19:25:37, "build checks pass" 20:11:44): call 3 of both runs (19:27:51 to 20:10:23 and about 19:28:15 to 20:10:47) lies inside the build; call 1 and 2 do not (call 2 overlaps the first 1.5 min).
Call 3 against call 2: +2.2% (W53), +1.6% (W54); against call 1: +2.4%, +2.2%; forecast +4% (0 to +12%): hit. The chords after call 3 ran 0 to 1.5 min beside the build's end.
The own plan (tol 1e-32) has 2,844 / 2,897 steps against the 2,771 / 2,839 used, and its own \|F\| equals the stored \|F\| to four digits: the plan's error is below the 5e-27 level of the final \|F\|.
Step series (e-12), n44..n55: +53.3 +43.8 +46.05 +48.32 +42.46 +41.71 +38.18 +28.05 +53.15 +36.94 +16.26 -4.19; the last two fall below my range after R4's replan. No cause found.
Wall against W51/W52 (7,033.5 / 7,259.1 s): +11.3% / +9.1%; user CPU +8.3% / +7.8%.

## W55 (lane B, n56, D 3.0091875) and W56 (lane A, n57, D 3.00915625), forecast written 20:22 UTC, AFTER both runs started (W55 build skipped, copy start 20:16:45, state 0 at 20:17:19; W56 build did not pass, copy start 20:18:54, state 0 at 20:19:54)

Disclosure: the lanes start the next point by themselves at the end of the last one (lane_b5.sh / lane_a5.sh loop); I wrote no forecast before 20:16 and write this one at 20:22 with their state 0 lines (|F| 5.00e-2 and 5.02e-2) seen. The rows below do not use anything else from the runs.
Start states: W53's and W54's own npz (plan 6,031 / 6,099 steps, valley 2,771 / 2,839 from R4). The smoke test (2 threads, 8 min) and later the SME A/B share the machine.

| Row | W55 | W56 |
|---|---|---|
| calls 1 / 2 / 3 | 2,440 s each (2,330 to 2,560) | same |
| chords after call 3 | 14 (0 to 29) | 14 (0 to 29) |
| final \|F\| | 3e-27 (1e-28 to 1e-26) | same |
| wall | 7,850 s (7,450 to 8,300) | same |
| end | about 22:28 (22:20 to 22:40) | about 22:30 (22:22 to 22:42) |
| step, Delta-Delta0 against the previous point of its lane | -10e-12 (-40 to +30) | -15e-12 (-45 to +25) |
| d6 within the bar 5e-11 | P 0.85 | P 0.85 |
| walk check yes | P 0.88 | P 0.88 |
| stored \|F\| within 10x of the record | P 0.97 | P 0.97 |
| own-plan \|F\| (plan age 4 points) | 3e-26 (5e-27 to 1e-24) | 3e-26 (5e-27 to 1e-24) |
| own \|F\| <= 1e-20 | P 0.97 | P 0.97 |

The step rows continue the fall of the last two (+53.15 then +16.26 in lane B; +36.94 then -4.19 in lane A) with wide ranges; I have no cause for the fall.

## W55/W56 scored, 23:17 UTC (forecast above written 20:22, AFTER both starts; W55 ended 22:28:32, W56 ended 23:12:31; walk checks yes; point check rc 0 at 23:16:49)

| Row | forecast | W55 | W56 |
|---|---|---|---|
| calls (Newton calls in the log) | 2,440 s each (2,330 to 2,560), three | 2,472 / 2,432 / 2,423 s, three: hit | 2,549 / 2,423 / 2,383 s, then call 5 (after chord 0) 2,298 s: four calls, MISS (the extra call) |
| state 3 \|F\| | not forecast | 3.06e-7 (W53 2.46e-7) | 5.75e-6 (W54 4.97e-7), 12x higher: the reason for the fourth call |
| chords | 14 (0 to 29) | 19 taken, 0 rejected: hit | 1 after call 3, 22 after call 5, 0 rejected: hit |
| final \|F\| | 3e-27 (1e-28 to 1e-26) | 1.23e-27: hit | 8.94e-27: hit |
| wall | 7,850 s (7,450 to 8,300) | 7,906 s: hit | 10,416 s: MISS (+33%) |
| end | about 22:28 (22:20 to 22:40) | 22:28:32: hit | 23:12:31 against about 22:30 (22:22 to 22:42): MISS |
| step, Delta-Delta0 against the previous point of its lane | -10e-12 (-40 to +30) | -19.72e-12: hit | -33.68e-12 (range -45 to +25): hit |
| d6 within the bar 5e-11 | P 0.85 | -3.636e-12: hit | +1.927e-12: hit |
| walk check yes | P 0.88 | yes: hit | yes: hit |
| stored \|F\| within 10x of the record | P 0.97 | 1.000: hit | 1.000: hit |
| own-plan \|F\| | 3e-26 (5e-27 to 1e-24) | 1.225e-27: MISS (below the range) | 8.936e-27: hit (low edge) |
| own \|F\| <= 1e-20 | P 0.97 | pass: hit | pass: hit |
| user CPU / max resident | | 63,613 s / 2.95 GB | 84,314 s / 2.92 GB |

W56's per-call time is normal (2,298 to 2,549 s); the +2,500 s is the extra call. Its call 3 cut \|F\| by 2.5x (1.43e-5 to 5.75e-6) where W54's call 3 cut it 11x and W53's 22x; I have no cause.
Own plans: 2,952 / 3,050 steps against 2,771 / 2,839 used (181 / 211 more), and own \|F\| equals the stored one to three or four digits. The plan error does not show at plan age 4 and 5 points (W51r's plan): the growth of 4x per point I used for the gate was on the stale plan.
Step series, Delta-Delta0 (e-9) in point order W51..W56: -2.825649, -2.813812, -2.809386, -2.818000, -2.829105, -2.851684: rises to a maximum at W53, then falls; steps by lane B +16.26, -19.72, by lane A -4.19, -33.68 (e-12).
Wall against W51 (7,033.5 s): W55 +12.4%.
Late reading: my waiter for both ends (until_both.sh, 2,700 s) timed out at 23:05:47, so I read W55's end 37 min after it happened (22:28:32; no effect on the run, the point check needs both points).

## W57 rerun (t5 m426 contingency), forecast written 2026-12-17 03:15 UTC, BEFORE the start
W57 ended at it_max after 8 steps with |F| 4.73e-15 (walk check no: converged False; d6 8.0e-13, inside the bar). m426: one rerun from its own last saved state (W57/nh309125h22w_D3.009125_M320_fail.npz, state 8), tag nh309125h22wc, --it_max 4, the lane's chord flags, folder W57, 10 threads, nice 10, no --D or --Delta0 (they would reset Delta to the parabola's and discard the state; the lane's built-start case passes neither). A forecast for W57's first run was not written (disclosed under W55/W56).
| Row | forecast |
|---|---|
| state 0 control | |F| 4.73e-15 (+-1e-17) and 2771 tilted steps, as state 8; otherwise stop and diagnose |
| call 1 | wall 2,900 s (2,300 to 3,500); |F| after it 5e-19 (1e-20 to 1e-17) |
| chords after call 1 | 1 to 3 taken; |F| 1e-20 (1e-22 to 1e-18) |
| steps used | 4 of 4 (call, chords, call, chords) |
| end | converged (floor or tol) P 0.55; it_max again P 0.40, |F| 1e-22 to 1e-18; other P 0.05 |
| final |F| if converged | 3e-27 (1e-27 to 1e-26) |
| wall | 6,000 s (4,800 to 7,500); end 05:00 UTC (04:35 to 05:30) |
| Delta change vs state 8 | 3e-16 (1e-17 to 1e-14) |
| walk check yes | P 0.50 (needs converged and |F| < 1e-26); d6 inside 5e-11: P 0.98 |

### Scoring of the W57 rerun forecast (scored 2026-12-17 04:11 UTC)
| Row | forecast | actual | |
|---|---|---|---|
| state 0 control | 4.73e-15, 2771 steps | 4.73e-15, 2771 | hit |
| call 1 wall | 2,900 s (2,300 to 3,500) | Newton step 3,036 s, state 1 at 04:08:04 (call 3,041 s from 03:16:23 incl. 64 s of state evaluation) | hit |
| \|F\| after call 1 | 5e-19 (1e-20 to 1e-17) | 1.01e-25 | MISS below: Newton in the small-\|F\| regime cut 4.7e-15 to 1e-25 (the f64 Jacobian's linear rate was 1e-4 at \|F\| 5e-11, 1e-10 here) |
| chords after call 1 | 1 to 3 taken, 1e-20 | 1 taken, 0 rejected, 5.56e-28 | MISS (fewer, and 1e-20 not reached as a stop) |
| steps used | 4 of 4 | 2 of 4 (stopped by tol: \|F\| 5.56e-28 < 1e-26, no Newton call) | MISS |
| end | converged P 0.55 | converged, reason tol | hit |
| final \|F\| | 3e-27 (1e-27 to 1e-26) | 5.56e-28 | MISS below |
| wall, end | 6,000 s (4,800 to 7,500), 05:00 (04:35 to 05:30) | 3,322 s, 04:10:38 | MISS early |
| Delta change vs state 8 | 3e-16 (1e-17 to 1e-14) | +1.135e-16 | hit |
| walk check yes | P 0.50; d6 inside bar P 0.98 | yes, d6 8.010e-13 | hit |

## W58 rerun (t5 m426, layout m431), forecast written 2026-12-17 04:17 UTC, BEFORE the start
W58 ended at it_max 04:17:20 after 8 steps, |F| 1.09e-14, wall 18,199 s (walk check no: converged False; d6 -2.0e-12, inside the bar). Rerun: from W58/nh30909375h22w_D3.009094_M320_fail.npz (state 8), tag nh30909375h22wc, --it_max 4, the lane's flags, 10 threads, nice 10, no --D or --Delta0, as W57's. Basis: the W57 rerun (start |F| 4.73e-15; call 1 3,036 s at load 25 to 32, to 1.01e-25; one chord to 5.56e-28; 3,322 s). Now the load is 10 and the rerun runs alone beside no lane.
| Row | forecast |
|---|---|
| state 0 control | |F| 1.09e-14 (+-1e-16), Delta (+1.52e-16), 2839 tilted steps, as state 8; otherwise stop and diagnose |
| call 1 | Newton step 2,500 s (2,200 to 3,000) at the lower load; state 1 \|F\| 1e-25 (1e-27 to 1e-22) |
| chords | 1 taken (0 to 2); \|F\| after 1e-27 (1e-28 to 1e-26) |
| steps used | 2 (2 to 4) |
| end | converged (tol or floor) P 0.80; it_max again P 0.10; other P 0.10 |
| wall, end | 2,750 s (2,400 to 3,500), end 05:05 UTC (04:58 to 05:17) |
| Delta change vs state 8 | +1e-16 (1e-17 to 1e-14) |
| walk check yes | P 0.75 (needs \|F\| < 1e-26 and converged); d6 inside 5e-11 P 0.98 |

### W58 rerun, scored 2026-12-17 04:51 UTC (ended 04:51:17)
| Row | forecast | actual | |
|---|---|---|---|
| state 0 control | 1.09e-14, +1.52e-16, 2839 steps | the same | hit |
| call 1 | 2,500 s (2,200 to 3,000); state 1 1e-25 (1e-27 to 1e-22) | 1,855 s; 1.24e-25 | wall MISS (fast), \|F\| hit |
| chords | 1 taken (0 to 2); after 1e-27 (1e-28 to 1e-26) | 1 taken, 0 rejected; 1.36e-28 | hit (at the low edge) |
| steps used | 2 (2 to 4) | 2 | hit |
| end | converged P 0.80 | converged, tol | hit |
| wall, end | 2,750 s (2,400 to 3,500), 05:05 (04:58 to 05:17) | 2,020 s, 04:51:17 | MISS (both, fast) |
| Delta change vs state 8 | +1e-16 (1e-17 to 1e-14) | +2.58e-16 | hit |
| walk check yes | P 0.75; d6 inside bar P 0.98 | yes, d6 -1.998e-12 | hit |
Call 1 ran 1.6x faster than W57's (3,036 s) at load 8 instead of 25 to 32: the lower range I took from W57 did not allow for the load drop that I had just seen.

## m439: the walk resumes on the old chart, W59 (lane B, point 60, D 3.0090625) and W60 (lane A, point 61, D 3.00903125); forecast written 2026-12-17 05:56 UTC, before any start, from W53-W58 and the W13-W22 builds
Inputs: copy starts at W53-W58 had state 0 |F| 4.95e-2 to 5.07e-2 and took 3, 3, 3, 5, 8+, 8+ Newton calls (W57, W58 ended at it_max, |F| 4.7e-15 and 1.09e-14, and were rerun). The kept chart's margin falls 7.4e-6 per point (W22 4.05e-4, W58 1.294e-4 converged), and its bars are B1 0.8 eps0 = 4.0e-4 and B2 0.7 eps0 = 3.5e-4 (eps0 5e-4). The keep-chart builds of W13-W22 had state 0 |F| 1.6e-5 to 6.2e-5 and a kernel margin equal to the model margin.
| Row | forecast (range) |
|---|---|
| W59 build wall, with its controls | 3 min (2 to 5) |
| W59 build state 0 \|F\| | 5e-5 (1e-5 to 5e-4); P(not above 1e-3) 0.93 |
| W59 build kernel margin = model margin | 1.22e-4 (1.15e-4 to 1.30e-4) |
| B1 (reported, not gated) | below its bar 4.0e-4: P 0.99 |
| B2 | FAILS on its own margin clause (kernel margin below 3.5e-4): P 0.97, so by the order W59 runs from the copy |
| W59 from the copy: state 0 \|F\| | 5.1e-2 (5.05e-2 to 5.2e-2) |
| W59 and W60 from the copy: end | it_max after 8 calls P 0.65, converged within 8 calls P 0.30, other P 0.05 |
| it_max end \|F\| | 1e-14 (1e-15 to 1e-12) |
| wall to it_max | 17,500 s (15,000 to 19,500); the rerun adds 2,000 to 3,300 s |
| call length at load about 24 threads + 4 foreign | 2,200 s (2,000 to 3,000) |
| W60 state 0 \|F\| / margin | 5.1e-2 (5.05e-2 to 5.2e-2) / 1.28e-4 (1.20e-4 to 1.35e-4) |
| W60 end of the first run | about 10:55 UTC (10:15 to 11:30); after its rerun about 11:50 |
| W59 end from the copy | about 11:30 UTC (10:50 to 12:10); after its rerun about 12:30 |
| W59 if the BUILT start is run (only if t5 lifts B2's margin clause) | 4 Newton calls (2 to 6) + chords; converged P 0.70; wall 9,500 s (6,500 to 15,000); end about 09:10 (08:15 to 10:30) |
| walk checks yes | P 0.95 each; d6 inside 5e-11 P 0.97 |
| per-point own \|F\| gate 1e-20 not fired | P 0.95 |

### W59 (built start, lane B, D 3.0090625), scored 2026-12-17 07:05 UTC (ended 07:02:31)
| Row | forecast | actual | |
|---|---|---|---|
| W59 build wall with controls | 3 min (2 to 5) | 4.5 min (05:57:51 to 06:02:24) | hit (near the edge) |
| build state 0 \|F\| | 5e-5 (1e-5 to 5e-4) | 1.286e-4 | hit |
| build kernel = model margin | 1.22e-4 (1.15e-4 to 1.30e-4) | 1.2148e-4 | hit |
| B1 below its bar P 0.99; B2 fails its margin clause P 0.97 | | below (0.24 eps0); B2 FAIL by the margin clause, consistency 0.00 | hit |
| built start run (needs t5's lifting of B2's margin clause) | | t5 m441: built | |
| Newton calls | 4 (2 to 6) + chords | 1 call (1.29e-4 -> 3.72e-9) + 8 chords (the 8th 6.58e-24 -> 9.26e-27) | MISS (far fewer) |
| converged at tol | P 0.70 | converged, 9.26e-27 (tol 1e-26 by a factor 1.1) | hit |
| wall | 9,500 s (6,500 to 15,000) | 3,453 s | MISS (fast) |
| end | about 09:10 (08:15 to 10:30) | 07:02:31 | MISS (early) |
| walk check yes P 0.95, d6 inside 5e-11 P 0.97 | | yes, d6 +3.77e-12, Delta-Delta0 -2.949771e-9 | hit |
| own-plan \|F\| gate 1e-20 not fired P 0.95 | | 1.489e-26 (stored 9.262e-27, ratio 1.000) | hit |
My Newton count came from the copy starts' weak cuts at 1e-5 (W58: a cut of 1.4 with max|dz| 2.3). Those steps were large because the copy sits far from the solution in z; the built start's first step was small, and one call went through the quadratic regime. |F| alone did not tell the distance.

### m445 (built starts for W61 and later; written 2026-12-17 07:19 UTC, before the restart of lane B; W61 copy run killed 07:19:10 in its first call)
Lane B restarts W61 (D 3.009, point 62) through lane_b6.sh, whose build step now runs build_start_m445.sh (shim). Lane A's W62 (point 63) uses the same shim at W60's end.
Points: W61 lane B (build points 60, 59, 58, 57); W63 (n 64) needs point 61 = W60, so lane B idles from W61's end until W60's end.
| Row | forecast |
|---|---|
| W61 build wall (3 controls + build + gate) | 5 min (4 to 8) |
| W61 build state 0 \|F\| | 1.3e-4 (3e-5 to 5e-4), P(<= 1e-3) 0.93 |
| W61 model margin = kernel margin | 1.07e-4 (1.00e-4 to 1.15e-4); B1 below its bar P 0.99; B2's margin clause below its bar P 0.99 |
| W61 gate passes (F, B2 consistency, KEEP) | P 0.90 |
| W61 Newton calls | 1 (P 0.55), 2 (P 0.30), 3 or more (P 0.15) + chords |
| W61 converged at tol 1e-26 | P 0.90 |
| W61 wall | 3,500 s (3,000 to 7,500) |
| W61 end | 08:35 (08:15 to 10:00) |
| W61 walk check yes; d6 inside 5e-11 | P 0.93; P 0.95 (W59 d6 3.8e-12) |
| own \|F\| gate 1e-20 not fired | P 0.95 |
| W60 (copy, lane A) end of first run | 10:55 (10:15 to 11:30); P(it_max at 8 calls) 0.65 as before |
| W62 (lane A, built) gate passes | P 0.90; wall 3,500 s (3,000 to 7,500); ends about 1.2 h after W60 |
| W63 and W65 (lane B), W64 and W66 (lane A) | each about 1.2 h; W66 ends about 14:20 (13:30 to 16:00), set by W60's end at 11:00 |
Idle: lane B waits about 2 h between W61's end and W60's end (W63's build needs point 61). Margin trend: about -7.4e-6 per point, so W66 (point 67) about 7e-5.

### m446 (W60 rebuilt; written 2026-12-17 07:25 UTC, before the restart of lane A; supersedes the W60, W62 and W66 end rows of m445)
Lane A restarts W60 (D 3.00903125, point 61) through lane_a6.sh and the shim (build points 59, 58, 57, 56). W60 copy run killed 07:25:45 in call 2.
| Row | forecast |
|---|---|
| W60 build wall | 5.5 min (4 to 8) |
| W60 build state 0 \|F\| | 1.5e-4 (3e-5 to 5e-4), P(<= 1e-3) 0.93 |
| W60 model margin = kernel margin | 1.14e-4 (1.07e-4 to 1.20e-4), both below their bars P 0.99 |
| W60 gate passes | P 0.90 |
| W60 Newton calls | 1 (P 0.55), 2 (P 0.30), 3 or more (P 0.15) + chords; converged P 0.90 |
| W60 wall | 3,500 s (3,000 to 7,500); end 08:40 (08:20 to 10:10) |
| W60 walk check yes; d6 inside 5e-11 | P 0.93; P 0.95 |
| W61 (lane B) | unchanged: end 08:35 (08:15 to 10:00) |
| W62 (lane A) and W63 (lane B) | start at W60's end, each about 1.2 h; W64, W65 about 1.2 h later; W66 ends about 12:15 (11:30 to 14:00) |
Lane A's W60 walk check waits for points 60 to 55 (all done).

### W60 and W61 (built starts), scored 2026-12-17 08:27 UTC (ended 08:22:43 and 08:18:28)
| Row | forecast (m445 for W61, m446 for W60) | W61 (lane B, D 3.009) | W60 (lane A, D 3.00903125) | |
|---|---|---|---|---|
| build wall | 5 to 5.5 min (4 to 8) | 5.5 min | 5.5 min | hit |
| build state 0 \|F\| | 1.3e-4 / 1.5e-4 (3e-5 to 5e-4) | 1.94e-4 | 1.28e-4 | hit |
| model = kernel margin | 1.07e-4 / 1.14e-4 | 1.0562e-4 | 1.1356e-4 | hit |
| gate passes (F, B2 consistency, KEEP) | P 0.90 | pass | pass | hit |
| Newton calls | 1 (P 0.55) | 1 (1.94e-4 -> 4.86e-9, 2,780 s) + 10 chords | 1 (1.28e-4 -> 9.01e-9, 2,788 s) + 9 chords | hit |
| converged at tol 1e-26 | P 0.90 | 1.70e-27 | 8.15e-27 | hit |
| wall | 3,500 s (3,000 to 7,500) | 3,220 s | 3,075 s | hit (low end) |
| end | W61 08:35 (08:15 to 10:00); W60 08:40 (08:20 to 10:10) | 08:18:28 | 08:22:43 | hit, both near the early edge |
| walk check yes; d6 inside 5e-11 | P 0.93; P 0.95 | yes, d6 -5.65e-12 | yes, d6 +1.57e-12 | hit |
| own-plan \|F\| gate 1e-20 not fired | P 0.95 | 1.558e-25 (stored 1.700e-27, ratio 1.000) | 2.610e-26 (stored 8.145e-27, ratio 1.000) | hit |
Three built starts in a row (W59, W60, W61) took one Newton call; after it |F| was 3.7e-9, 9.0e-9, 4.9e-9 and chords took 8, 9, 10 steps. The copy starts of W57 and W58 took 7 calls each. The central end times were 13 to 17 min late; the walls sit at the low end of my ranges.

## W62 and W63 scored, W64 and W65 forecast (written 09:23:00 UTC; W64/W65 builds had passed their controls and were building, no main run started)

Scored (W62 = point 63 lane A, W63 = point 64 lane B; the m445 row said "gate passes P 0.90; wall 3,500 s"):

| row | forecast | actual | |
|---|---|---|---|
| gate passes | P 0.90 | both pass (state 0 \|F\| 1.79e-4, 3.05e-4) | hit |
| Newton calls | 1 | 1 (7.51e-9 and 2.95e-8 at call 1's end) | hit |
| wall | 3,500 s | 3,155 s and 3,175 s | hit (below the point value) |
| walk check | yes, d6 < 5e-11 | d6 +7.80e-12 and +1.30e-12 | hit |
| point_check own-plan \|F\| | < 1e-20 | 8.10e-25 and 6.43e-23 | hit |

W64 (point 65, lane A) and W65 (point 66, lane B), both built starts:

| row | forecast | range |
|---|---|---|
| build state 0 \|F\| W64, W65 | 3e-4 each | 1.5e-4 to 8e-4; P(gate 1e-3 passes) 0.85 each |
| B1/B2 margin (reported) W64, W65 | 8.18e-5, 7.38e-5 (7.95e-6 per point) | 8.1e-5 to 8.3e-5; 7.3e-5 to 7.5e-5 |
| Newton calls | 1 + 10 to 12 chords | 1 call P 0.85, 2 calls P 0.15 |
| wall | 3,200 s | 3,000 to 3,600 s |
| end time | 10:18 UTC | 10:10 to 10:40 |
| walk check | yes, \|d6\| < 1e-11 | P 0.85; bar 5e-11 P 0.97 |
| point_check own-plan \|F\| | < 1e-22 | P 0.9 below 1e-20 |

W66 (point 67, lane A, last point): builds from points 65, 64, 63, 62 as soon as W64 ends; margin 6.58e-5; ends 11:15 UTC (11:05 to 11:45); both lanes stop by themselves (NMAX).

Disclosure (09:23:09 UTC): the heading above says no main run had started. That is wrong for W64. Its build passed and its main run started at 09:22:59, one second before the section was written at 09:23:00. I had not read the build result when I wrote it, but it was already in the log. The W64 build rows (state 0 \|F\| 2.118e-4, margin 8.1729e-5) are therefore not forecasts, and they are scored as read, not as hit or miss. The W64 rows for calls, wall, end time, walk check and point_check, and every W65 row, were written before their main runs' first Newton result (W65's build had not passed at 09:23:00).

## W64 and W65 scored (10:20:31 UTC)

| row | forecast | actual W64 | actual W65 | |
|---|---|---|---|---|
| build state 0 \|F\| | 1.5e-4 to 8e-4 | 2.118e-4 (as read) | 2.498e-4 | W65 hit |
| margin | 8.1e-5 to 8.3e-5; 7.3e-5 to 7.5e-5 | 8.173e-5 (as read) | 7.374e-5 | W65 hit |
| Newton calls | 1 call P 0.85 | 1 (3.34e-8) | 1 (4.20e-8) | hit |
| chords | 10 to 12 | 12 | 13 | W64 hit, W65 MISS by 1 |
| wall | 3,000 to 3,600 s | 3,190 s | 3,196 s | hit |
| end | 10:10 to 10:40 (point 10:18) | 10:16:10 | 10:16:37 | hit |
| walk check | \|d6\| < 1e-11 P 0.85; bar 5e-11 P 0.97 | -1.08e-11 | +1.645e-11 | MISS (both) for 1e-11; bar hit |
| point_check own-plan \|F\| | < 1e-22; P 0.9 below 1e-20 | 1.398e-21 | 8.621e-20 | MISS both rows for W65 (gate FAILED); W64 point value MISS, gate hit |

The own-plan row ignored the trend already in planchk/points.md: 1.5e-26 (W59), 2.6e-26, 1.6e-25, 8.1e-25, 6.4e-23, then 1.4e-21 and 8.6e-20, a rise of 20x to 80x per point since W58. The forecast should have read that column. d6 also grows with the point: +3.8e-12, +1.6e-12, -5.7e-12, +7.8e-12, +1.3e-12, -1.08e-11, +1.65e-11 (W59 to W65), alternating in sign; bar 5e-11.

## W66 forecast (written 10:20:31 UTC; W66's main run started 10:19:43, its build gate row and call 1 are read, not forecast)

| row | forecast | range |
|---|---|---|
| point_check own-plan \|F\| | 5e-18 | 1e-18 to 5e-17 (20x to 80x above W65's 8.6e-20 per point; gate 1e-20 fails again, P 0.97) |
| Newton calls | 1 + 11 to 14 chords | 1 call P 0.8 |
| wall | 3,200 s | 3,000 to 3,700 s |
| end | 11:13 UTC | 11:05 to 11:35 |
| walk check | d6 within the 5e-11 bar | P 0.8; \|d6\| above 1e-11 P 0.6 |
| end \|F\| (walk plan) | 5e-27 | 1e-28 to 1e-25 |
