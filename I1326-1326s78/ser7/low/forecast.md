# forecast.md: 1326s78, solutions 7 and 8 on a grid (written 2026-12-25 16:35 UTC)

Basis: win2's I1326-win2-ladder REPORT.md (6 marched at M 48, 4 threads, about 4 to 8 min a point; 7 at M 48 never converged),
notes/ECHO_LADDER.md section 7, and the index start run here at D 74 (7: Delta 1.633125, +7.4e-4 from the old M 32 state).

| item | forecast |
|---|---|
| Delta of 7 at D 74 | 1.6338 +- 2e-4 (series); an M 32 solve lands near 1.6325 (win2) |
| Delta of 8 at D 74 | 1.6354 +- 2e-4 (series) |
| M 32 stage run, D 74 | 20 to 40 min on 1 thread |
| M 48 lift, D 74 | unknown; win2's attempts stalled with gains 1e17 and up. Chance it converges at first try: 25% |
| D in the list | 50 values; 7 and 8 each need about 50 solved points plus walk steps, so about 120 rows in all |
| time per walk point | 10 to 20 min at M 48 on 2 threads (5 threads: two walks side by side) |
| total if no wall | 120 x 15 min / 2 walks = 15 h, so the cap (16 h) allows about the D 45 to 1291 range at best |

Score of each line goes in REPORT.md.

## Series walk of 7 and 8 (written 2026-12-25 20:12 UTC)
Pilot: 7 at D 74, M 25 -> 41 steps 1.8e-7 (M 33 -> 41); one solve takes 5 to 10 min at M 33-41 (628 s, 633 s), a re-solve at M 25 100 s, D 82 M 25 552 s under load.
Four chains (7 up, 7 down, 8 up, 8 down), each D at M 33, 41, 49, 57 until the step is below 1e-9 (or 1e-7 past 30 min per solve).
Forecast: 30-60 min per D, so 7 up reaches D 1291 (13 D) by about 08:00 UTC tomorrow only if large D converges faster; D 100000 is out of reach within the cap.
Expect error 1e-7 to 1e-8 at M 49 and a J check (J + 30) to show a 1e-9 shift at one D above 250.

## Status 2026-12-25 21:02 UTC (notes for the REPORT)
- Chains: t7, t8 (top, D 1e5 down to 82, 2 threads each, J 99/106, Ms 25,33,41,49), d7 (7, D 68 down, J 160, 1 thread). d8 (J 180) not started: 5-thread cap. Old four J 130/150 chains killed at 20:26 (their D 82 M33 row: 7, 1.582487886546, 1207 s, in ser/old).
- -DMUTATE control (BINMUT, 7 at D 74 M 25 J 130 from the README state): no convergence, exit 1, 1695 s. Unmutated BIN: Delta 1.633809126491, residual 1.8e-14, exit 0.
- series_to_grid.py compare, series 7 D 74 M 25 vs stored grid states (all exit 1, tol 1e-6): ladder/states/7_D74.npz (M32, Delta 1.63238) largest rel diff 1.76e-3; win2 seven/m48_7_74.last (M48) 3.58e-3; my a74/e7_k11.npz (Delta 1.633399, |F| 5e-7) 6.3e-3. These are near states, not solutions; the series is not confirmed by the grid at D 74. D 66-70 compare waits for the d7 states.

## 16-node walk, fast solver (written 2026-12-25 22:55 UTC, before the runs)
Order of t5 22:43: solutions 7 and 8, nodes D = inf, 917.2, 233.3, 106.7, 62.45, 42, 30.94, 24.33, 20.11, 17.28, 15.33, 13.98, 13.06, 12.45, 12.11, 12; held out 300, 50, 16.
Fast solver (FL 4, IL 2): 11 s for 7 at D 74 M 25 J 130 on 2 threads. M 49 J 200: guess 60-200 s a solve on 4 threads at load 20; per node three solves (M 41, M 49, J + 30 shifted).
Start J = 200 (7) and 220 (8), M 49 and 41, a of the inf state, fixed along the walk. J step at every node (not only every fourth).
Forecast: J step below 1e-9 down to D 106.7; at D 62.45 it is 1e-9 to 1e-7 with J 200 (J 160 gave 2e-11 at D 68, M 33 old program), and J must grow to about 300 by D 20; the series fails somewhere between D 20 and D 12 for 8 first.
Time: 16 nodes in 2-3 hours per solution if the walk converges.

## Nodes of 7 at M 49 (written 00:45 UTC 26 Dec, before the run)

Run: `ladder_nodes.py nodes m7 7 130 49 <16 D> --a2=0.036`, 3 threads, load about 30 on 12 cores.
Per node 5 solves (M 41, M 49, M 49 J 160, M 49 a 0.036, plus the guess); forecast 5-10 min per solve at M 49, so 30-50 min per node and 8-13 h for 16 nodes.
That does not fit before 10:00 UTC with 8 also to do, so expect the error of M 41 vs 49 to be the larger part of the time, and the order of the nodes (high D first) to
decide what is done. Forecast for the error column: M step 1e-6 to 1e-5 at M 41 to 49 (M 25 to 17 at D 52 was 6.6e-6), J step below 1e-9, a step below 1e-6.
Fold of 7: D_c about 49.45 from the 0.1-step probe, so D_low 50 is the lowest node; 8 is not yet known.

## Fold test of 7 (written 00:55 UTC 26 Dec, before the run; t5 item 2)

Run: `fold7.py`, 1 thread. Configs (M, J 170, a): (25, .03), (33, .03), (25, .05), (33, .05). Each lifts the states D 63, 59, 55, 50 (stored, M 17 J 130 a .03) to the config, then solves D 49.9, 49.7, 49.6, 49.55.
a goes .03 -> .036 -> .043 -> .05 at M 17 J 130 (r <= 1.2), then M and J are lifted at the new a.
Forecast: one solve at M 25 J 170 about 3-6 min on 1 thread under load 30, M 33 about 8-15 min; 8 solves per config -> M 25 about 40 min, M 33 about 100 min, all four about 4.5 h.
Result forecast: zero of slope^-2 stays within 0.1 in D of 49.45 between M 25 and M 33 (my 0.1-step probe at M 17 J 130 had 49.45).

## March of 7 below D 49.55 (written 02:55 UTC 26 Dec, before the run; t5 item 3)

Run: `march7.py`, 2 threads, M 33 J 210 a 0.03, states lifted from the M 33 J 170 fold test (D 55, 50, 49.7, 49.55), steps of 0.5 in D (halved to 0.05 on a miss over 1e-3 of the cubic or a failed solve), stop at D 40, at a solve over 20 min, or at a failed step of 0.05.
Forecast: 4 lifts at 3-4 min, then about 4 min per point; 19 points reach D 40 in about 1.5 h if no fold. The M 25 slope^-2 line (zero at D 38.2) says the first break is near D 38-40, so D 40 should solve and the slope there should be about 0.0165*(1 + small): Delta(40) about 2.05-2.1.

## March of 7 below D 40 (04:30 UTC 26 Dec), M 33 J 270, 1 thread, a 0.03 to D 40, 0.05 below (t5)
- slope^-2 at D 49 is 3560 and at D 40 is 1446: a straight line through them reaches 0 at D 33.9. Forecast: the slope grows without bound near D 34 ± 3 (a turn of D at fixed branch, not a failed solve).
- Each point 3-6 min at 1 thread; 19 points to D 30.5 take about 1.5-2 h. Points past D 36 may need a step of 0.25.
- Delta at D 36 is about 2.21 ± 0.03.

## a test at D 34 (t5, 06:53 UTC 26 Dec)
Four processes, 1 thread each, FAST35 (IL=3): a 0.040, 0.046, 0.052, 0.058 at D 34 from the D 34 a 0.04 M 33 J 210 state, a raised in <= 0.01 stages, then M 41 J 210 and J 250.
Forecast: 50-90 min for the a 0.052 and 0.058 chains; Delta(a) agrees to 1e-5 in all four (no fold, a was the limit) with the J 250 step falling as a rises; the a 0.058 J 250 solve may overflow (then J 210 only).
March below D 34 (07:40): M 33, a = 0.046 at J 250 from D 34, then +0.002 every 2 D, J 290 from a 0.05, J 330 from 0.054, 3 threads, step 0.5. Forecast: 200-400 s per point at J 250; a guess miss near 1e-8 per point if a is right; D 22 reached by about 10:00 only if the points stay under 300 s (no: expect D 26 at the cap).

## Series below D 34 again (09:05 UTC 26 Dec)
J 330 at D 22 (a 0.058) was 1.3e-3 low (J 450 gives 3.0354679433, J 600 3.0354679453: step 2e-9), so the march states from D 31 down were biased. Redo with J(D) = 250 + 18 (34 - D) to D 22, then 466 (19/(D-3))^1.71, a = 0.046 + 0.002 per 2 D, M 33, 3 threads, dd build.
Forecast: 100-300 s a point to D 22, 300-900 s at J 600-1000 (D 17), D 12 reached by 15:00 UTC; a guess miss near 1e-7 per point if J is enough.

## March from D 18.5 (10:30 UTC 26 Dec)
D 19: J 700 3.408127789, J 900 3.4081277971 (step 8e-9): J 700 is enough, the growing guess miss (1.1e-4 to 5.5e-4 from D 19.5 to 18.5) is the cubic guess in e, not J. Step 0.25 now.
Forecast: 60-250 s a point, D 12 reached by 14:00 UTC (J 1500 there, 600-1500 s a point); the guess miss stays below 1e-4 at step 0.25.

## Second restart (10:50 UTC 26 Dec)
D 18.5, a 0.06: J 700 3.489092649, J 900 3.4890954000, J 1100 3.4890953987 (steps 2.8e-6, 1.3e-9): J 700 was low there (8e-9 at D 19). March from D 19 at J 1020 (700 x 1.45 below D 19.5), a 0.06, step 0.25.
Forecast: no guess miss above 1e-5 at J 1020; 150-400 s a point at 3 threads; D 16 by 13:00 UTC.

## M 41 march from D 18.5 (12:30 UTC 26 Dec)
M 41 minus M 33 (J 1020, a 0.06): D 20 +5.1e-3 (M33 J700), 19.5 ?, 19 +3.5e-3, 18.5 -5.1e-4. Reading: the M 33 curve bends at D 18.3 (guess miss -5e-3), an M 33 artifact; M 41 should pass D 18.25 with guess miss below 1e-5. Forecast: yes if M 41 slope stays below -0.2 at D 18; 300-600 s a point at 3 threads.

## 19:19 UTC 26 Dec: D 14.75 at J 1500, M 41 J step, second a, then M 49 to 73 (checked41_1475.log, 2 threads)
Forecast: J step (+25%) 2e-7 to 1e-6 (D 15 gave 1.5e-7); second a 1e-7 to 1e-6; M steps 41-49 about 5e-2, 49-57 5e-4, 57-65 3e-6, 65-73 1e-8.
Time: 35 min for the second a, 15-25 min for each M solve; the M 73 row ends near 21:30. Stop at 21:50 if M 65 is not done.
