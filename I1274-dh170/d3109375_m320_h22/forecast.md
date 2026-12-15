# Forecast: gamma on the 22-node state R1fin of D 3.0109375, M 320 (written 2026-12-14 14:57 UTC, before any check line)

Machine dh170 (i7-7700, 4 cores / 8 threads, AVX2), 4 threads for this run, nice 10, beside c of #1153 h22fin (4 threads, nice 10): 8 busy threads on 4 cores.
Reference runs: macm3's 21-node `../../I1274-macm3/d3109375_m320/` (same sigma 8.7694, 8 threads): checks 47, 39, 23 s, Newton steps 5118 and 5296 s,
factor 38,000 s, iterations 290, 242, 193, 191 s, compare 192 s, wall 49,608 s, peak 3.671 GB, lam 8.7697928970142805871, gamma 0.11402777827746136984;
mm5's 22-node run `I1274-mm5/d31090625_m320_h22/` (10 threads): factor 15,685 s, wall 20,859 s, peak 4.002 GB, gamma22 - gamma21 -8.882e-8 for a Delta
shift of -1.2517e-6. My own dh170 job 2 (D 3.028, M 320, 8 threads, contended): Newton step 10,221 s, factor 40,646 s, iterations 840-1040 s, peak 2.83 GB.
Delta21 2.0793340200047195 (macm3's input), Delta22 2.0793332003708000 (R1fin): shift -8.196e-7.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 2.5e-27 | 1e-27 to 1e-9; P(at most 1e-14) 0.7 | equal to the stored one at D 3.01090625 (mm5), and at 21 nodes here |
| `stored` check, max abs F | 2.5e-27 | 1e-27 to 1e-26 | R1fin's own |F| 2.50e-27 |
| `control` (`--mutate=chart --plan stored`) | 2.3e-4 | 1e-6 to 1e-3 | 2.289e-4 (mm5 22 nodes), 2.215e-4 (21 nodes at this D) |
| check seconds (plain, stored, control) | 60, 40, 55 | 30 to 150 | 16 to 23 s on mm5 and 23 to 47 s on macm3; dh170 4 threads beside c is about 2.5 times macm3 |
| stop rule | go, P 0.93 | | |
| Newton seconds per step | 9,000 | 6,500 to 13,000 | macm3 5,118 and 5,296 s; job 2 here 10,221 s on 8 contended threads; 22 nodes +5% |
| Newton max abs F after step 1 | 1e-27 | 2e-28 to 1e-26 | start 2.5e-27 is at the step's noise |
| Newton max abs F after step 2 (stop rule bar 1e-26) | 1e-27 | 2e-28 to 1e-26; P(below 1e-26) 0.85 | |
| Newton dDelta per step | magnitude 3e-30, sign open | 1e-31 to 1e-27 | |
| factor seconds | 60,000 | 42,000 to 90,000 | macm3 38,000 s at 8 threads; job 2 here 40,646 s at 8 threads contended; 4 threads beside c is about 1.4 times slower; +6% for 22 nodes |
| pivots smallest / largest | 2.9e-5 / 1.3e3 | 1e-5 to 5e-5 / 7e2 to 2.5e3 | 2.89e-5 / 1.31e3 at 21 nodes |
| iterations to tol 1e-15 | 5 | 4 to 7 | sigma 8.7694 is 4.2e-4 below the 21-node lam; lam22 is further up, by about 4.5e-6 |
| seconds per iteration | 1,500 | 900 to 2,200 | job 2 here 840-1,040 s at 8 threads |
| gamma22 - gamma21 | -5.8e-8 | magnitude 5e-9 to 2e-6; P(negative) 0.8 | mm5's -8.882e-8 per Delta shift -1.2517e-6, scaled to -8.196e-7 |
| lam22 - lam21 | +4.5e-6 | +4e-7 to +1.5e-4 | lam^2 times the gamma shift (lam21 8.7697928970142805871; lam22 about 8.769797) |
| max abs M(lam)x / max abs x | 1e-23 | 1e-26 to 1e-15 | 9.1e-25 (mm5 22 nodes), 2.4e-21 (macm3 21 nodes) |
| lam(after) - lam(before Newton) | magnitude 1e-20 | 1e-22 to 1e-17 | 2.9e-21 (mm5) |
| max resident set | 3.7 GB | 3.0 to 4.3 | 4.0 GB mm5 22 nodes, 3.67 GB macm3 21 nodes, 2.83 GB job 2 |
| total wall | 88,000 s (24 h) | 62,000 to 125,000 s | checks 150 + 2 Newton 18,000 + factor 60,000 + iterations 7,500 + residual 300 + compare 1,500 |
| exit code | 0 | P 0.9 | |

Pass (t5): the control fires (above 1e-10), the stored check is at most 1e-14, Newton |F| below 1e-26 after each step, iterations reach 1e-15 within the 16-step cap.

## Scored: the checks and the stop rule (15:06 UTC; the chain read them at 15:06:30; the main run started right after)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check, max abs F | 2.5e-27 (1e-27 to 1e-9) | 2.504e-27 | hit (equal to R1fin's own |F|) |
| `stored` check, max abs F | 2.5e-27 (1e-27 to 1e-26) | 2.504e-27 | hit |
| `control`, max abs F | 2.3e-4 (1e-6 to 1e-3) | 2.213e-04 | hit (2.215e-4 at 21 nodes) |
| check seconds (plain, stored, control) | 60, 40, 55 (30 to 150) | 213, 128, 185 | miss: plain and control above the range, stored inside it; 4 threads beside c cost about 4 times what I took from 8-thread machines |
| stop rule | go, P 0.93 | go (stored 2.504e-27, control 2.213e-04) | hit |

The check seconds read 4 times my point, so my per-step and factor seconds are probably low too: the Newton 9,000 s and factor 60,000 s rows stay as written, to be scored against what happens.

## Scored: Newton step 1 (23:02 UTC; log line stamped 28,533 s after the run start, 22:57)

`newton 1: |F| 2.504e-27 -> 4.893e-28, dDelta +7.856e-32 (28366 s)`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 1 | 9,000 (6,500 to 13,000) | 28,366 | miss, 3.1 times the point: the step ran beside c's 4 threads (8 busy threads on 4 cores) until 22:58, and I scaled from 8-thread machines; the check seconds (3.5 times the forecast) had already shown it |
| Newton max abs F after step 1 | 1e-27 (2e-28 to 1e-26) | 4.893e-28 | hit, inside the range, below the stop bar 1e-26 by 20 times |
| Newton dDelta, step 1 | magnitude 3e-30 (1e-31 to 1e-27) | +7.856e-32 | miss, below the range by 1.3 times (mm5's 22-node step: +1.759e-31) |

Rows still to score: Newton step 2, factor, iterations, result. c has ended (22:58), so what follows runs with no other job of mine on the machine; step 2, the factor and the iterations should run faster than step 1, but I leave the written forecast rows as they are.

## Scored: Newton step 2 (01:54 UTC 15 Dec; log line stamped 38,888 s after the run start)

`newton 2: |F| 4.893e-28 -> 6.673e-28, dDelta -3.612e-31 (10355 s)`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 2 | 9,000 (6,500 to 13,000) | 10,355 | hit, inside the range, 15% above the point; this step ran alone (c ended 22:58), so 10,355 s is the uncontended 4-thread figure |
| Newton max abs F after 2 steps (bar 1e-26) | 1e-27 (2e-28 to 1e-26); P(below 1e-26) 0.85 | 6.673e-28 | hit, below the bar by 15 times |
| Newton dDelta, step 2 | magnitude 3e-30 (1e-31 to 1e-27) | -3.612e-31 | inside the range, at its low end |

Both Newton steps passed the stop rule (below 1e-26); the factor started at 01:54 UTC. Factor forecast 60,000 s (42,000 to 90,000): the line is expected about 18:30 UTC 15 Dec.

## Scored: the factor step (2026-12-15 14:46 UTC; log line stamped 85,176 s after the run start, 14:45 UTC 15 Dec)

`M(sigma) at 8.7694 (block): sign +0 ln|det| nan pivots 2.89e-05..1.31e+03 (46288 s)`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 60,000 (42,000 to 90,000) | 46,288 | hit, inside the range, 23% below the point (38,000 s on macm3 at 8 threads for 21 nodes; this one ran alone at 4 threads) |
| smallest / largest pivot | 2.9e-5 / 1.3e3 (1e-5 to 5e-5 / 7e2 to 2.5e3) | 2.89e-5 / 1.31e3 | hit (2.89e-5 / 1.31e3 at 21 nodes on macm3, the same pivots to 3 digits) |

Rest of the run, from the factor line: 5 iterations at 1,500 s each (900 to 2,200; alone at 4 threads I now expect about 700 to 1,000 s), residual check, compare step; the end is expected about 17:00 UTC (16:00 to 19:30).

## Scored: iterations, residual, compare step, resources (read 2026-12-15 15:06 UTC 15 Dec; the unit ended 15:06 UTC, rc 0)

Result: lam 8.7697970654883007274, gamma 0.11402772407759473957, sigma 8.7694, 4 iterations to correction 1.024e-17 (tol 1e-15), max|M(lam) x| / max|x| 3.286e-22, wall 86,397 s (23:59:57), peak resident set 3.049 GB.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| iterations to tol 1e-15 | 5 (4 to 7) | 4 (corrections 1.501e-4, 4.381e-10, 4.091e-14, 1.024e-17) | hit, at the low edge |
| seconds per iteration | 1,500 (900 to 2,200) | 306.9, 252.1, 205.9, 201.7 (mean 242; the first two carry 6 and 5 evaluations) | miss, 6 times below the range: alone, the iterations cost what macm3's did (290, 242, 193, 191 s), not job 2's |
| gamma22 - gamma21 (gamma21 0.11402777827746136984, macm3) | -5.8e-8 (5e-9 to 2e-6; P(negative) 0.8) | -5.4200e-8 (relative -4.75e-7) | hit, 7% below the point |
| lam22 - lam21 (lam21 8.7697928970142805871) | +4.5e-6 (+4e-7 to +1.5e-4) | +4.1685e-6 (lam^2 times the gamma shift gives 4.168e-6) | hit, 7% below the point |
| max abs M(lam)x / max abs x | 1e-23 (1e-26 to 1e-15) | 3.286e-22 | inside, 33 times above the point (macm3 21 nodes: 2.441e-21; mm5 22 nodes: 9.1e-25) |
| lam(after) - lam(before Newton) (compare step) | magnitude 1e-20 (1e-22 to 1e-17) | -1.031e-18 (the step moves lam by +1.031e-18; gamma +1.340e-20) | inside, 100 times the point |
| compare step seconds | | 203.1 | |
| max resident set | 3.7 GB (3.0 to 4.3) | 3.049 GB | hit, at the low edge |
| total wall | 88,000 s (62,000 to 125,000) | 86,397 | hit, 2% below the point, but by luck: Newton 1 ran 3.1 times over, the iterations 6 times under |
| exit code | 0 | 0 | hit |
| end of the run | about 15:00 UTC 15 Dec (forecast written for 24 h) | 15:06 UTC 15 Dec | hit |

Pass (t5): the control fires (2.213e-04), Newton |F| 4.893e-28 and 6.673e-28 are below 1e-26, the iterations reached 1e-15 within the 16-step cap (4). All three hold.
The 22nd node moves the growing mode at D 3.0109375 by gamma -5.420e-8 and lam +4.168e-6 against macm3's 21-node row at the same sigma. Its Delta shift is -8.196e-7, so gamma moves by 0.0661 per unit of Delta shift here against 0.0710 at D 3.01090625 (mm5: -8.882e-8 for -1.2517e-6).
