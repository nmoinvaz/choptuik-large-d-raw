# Forecast: gamma at D 3.00975, M 320, 22-node state W37 (written 2026-12-15 23:51 UTC, before any check line)

Basis. `d3108125_m320_h22/` (W3, D 3.0108125, done), `d3105_m320_h22/` (W13, D 3.0105, in its factor), `d31025_m320_h22/` (W21, D 3.01025, in its factor). W37 has the same plan sizes as W21 (5691 steps, 2431 tilted in the valley), so the cost per step is the same. mm5 stopped W37 at the first chord below 1e-26 (its own |F| 9.18e-28, all 22 nodes' match at the outer end); rii matches at the valley node, so the start |F| is the valley-match offset of the discretization, not a floor: 1.578e-25 at W21 (own and stored plans agree to 4 digits), 3.0e-25 at W32 (t5). The offset grows as D falls; an exponential through those two points gives 4.0e-25 at 3.00975 (t5: about 4e-25). Newton step 1 at W21 cut 1.578e-25 to 2.565e-28 (615 times; dDelta -6.588e-29, 8,441 s), step 2 to 1.843e-29 (14 times; 8,005 s); W13 went 5.222e-27 to 1.554e-29 and then up to 6.353e-28 (step 2 stopped at the chord noise of the stored plan's residual, dDelta +3.8e-31). The step-1 level scales between linear (6.5e-28) and quadratic (1.6e-27) in the start |F|; step 2 sits at 1e-29 to 1e-27.
Load. This job starts when the second job has ended (its end forecast 04:50 UTC 16 Dec, range 03:30 to 07:45) and runs beside the third (factor line forecast 08:55, run end 09:35), each 10 threads on 20 logical CPUs: about 0.57 to 0.70 of solo speed. Times below are for a start S = 04:55 UTC; they move with the second job's real end. The build (venv-1294, main 55e8acb2) is untried in a job; hp_bits passed all 14 jobs (t5).

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, 2289 valley steps; information), max abs F | 4e-25 | 2e-25 to 8e-25; P(at most 1e-14) 0.97 | exponential in D through W21 1.578e-25 and W32 3.0e-25 |
| `stored` check, max abs F | 4e-25 | 2e-25 to 8e-25; P(at most 1e-14) 0.97; P(within 1.5 times of plain) 0.9 | W21: 1.578e-25 both; W13 0.2% apart |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.5e-4 | 1e-6 to 1e-3; P(above 1e-10) 0.97 | 2.342e-4 (W3), 2.341e-4 (W13) |
| check seconds, each | 60 | 35 to 110 | 39 to 74 s; beside two jobs |
| stop rule | go, P 0.95 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 1e-27 | 2e-28 to 5e-27; P(cut at least 3 times, the gate) 0.95 | W21 2.565e-28 from 1.578e-25; t5 5e-28 (1e-28 to 5e-27) |
| Newton max abs F after step 2 | 6e-29 | 5e-30 to 3e-27; P(at most 1e-26, the gate, given step 1 passed) 0.93 | 1.843e-29 (W21), 6.353e-28 (W13); t5 P 0.9 |
| the gate passes both steps | P 0.88 | | |
| Newton dDelta per step | step 1 about -2e-28 (3e-29 to 1e-27), step 2 about 1e-30 in magnitude, sign open | 1e-33 to 1e-28 for step 2 | -6.588e-29 and -1.324e-30 (W21): dDelta/|F| about 4e-4 at step 1 |
| Newton seconds per step | 8,400 (step 1), 7,500 (step 2) | 7,000 to 10,000 | 8,441 and 8,005 s (W21 beside the second job); the third job's factor ends about 09:35, inside step 2 |
| factor seconds | 23,000 solo | 20,000 to 30,000 | 20,700 to 25,000 s solo-equivalent (the first job); the second and third jobs' factors are not yet read |
| smallest / largest pivot of M(sigma) | 3e-5 / 1.4e3 | 5e-6 to 2e-4 / 5e2 to 1e5 | 2.86e-5 / 1.37e3 at W3 (sigma 1.22e-4 from lam) |
| lam | 8.9592 | 8.9582 to 8.9604 | sigma 8.9593 (t5's fit; its 5-to-10-reading fits give 8.9590 to 8.9603); the first job's sigma was 1.22e-4 above its lam; the second and third jobs will show whether the fits run high |
| gamma = 1/lam | 0.111617 | 0.111602 to 0.111632 | |
| iterations to tol 1e-15 | 4 | 3 to 5; P(at most 16) 0.97 | 4 at W3 (corrections 4.5e-5, 4.1e-11, 1.2e-15, 9.5e-20) |
| seconds per iteration | 330 solo, 500 to 650 shared | 250 to 450 solo | 470 to 652 s beside the second job at W3 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-25 to 1e-23 | 9.18e-25 (W3) |
| lam(after) - lam(before Newton), compare step | magnitude 3e-21 | 1e-23 to 1e-18 | +2.899e-21 (W3) |
| max resident set | 3.4 GB | 2.8 to 4.2 GB | 3.40 GB (W3); mm5's own Newton run 2.82 GB |
| end of the checks and the rule | 04:58 UTC (S + 3 min) | S + 2 to S + 7 min | 3 checks of about 1 min |
| Newton line 1 prints | 07:20 UTC (S + 2 h 25 min) | 06:50 to 08:15 | S + 8,400 s |
| Newton line 2 prints | 09:25 UTC (S + 4 h 30 min) | 08:45 to 11:30 | S + 8,400 + 7,500 s |
| factor line prints | 15:45 UTC | 12:30 to 21:30 | runs alone from about 09:35 (the third job ends): about 23,000 s solo after step 2 |
| end of the run | 16:15 UTC | 13:00 to 22:00 | 4 iterations and `--compare` about 27 min solo |
| exit code | 0 | P 0.85 | the gate or the rule stops it with P 0.12 |
