# Forecast for the 22-node re-solves a (D 3.01125) and b (D 3.0115), written 2026-12-14 08:16 UTC, before any run

Basis: mm5's runs of `I1153-mm5/frontier/h22/` (22-node pilot on 8 threads beside a 10-thread job): calls of 2150 to 2270 s at 2013 to 2431 tilted steps, start |F| and calls to 1e-26:

| run | D | start max\|F\| | call 1 | call 2 | Delta22 - Delta21 | last term of the horizon series at u0 (t5) |
|---|---|---|---|---|---|---|
| R2 | 3.011 | 1.106e-3 | 1.476e-9 | 1.134e-16 | -3.84e-7 | 2.1e-3 |
| R1 | 3.0109375 | 4.325e-3 | 4.621e-8 | 8.701e-14 | -8.20e-7 | |
| F | 3.01090625 | 7.369e-3 | 8.991e-8 | 9.771e-13 (call 3 2.94e-20, call 4 1.23e-27, converged) | -1.25e-6 | 1.3e-2 |
| C | 3.016 | 8.168e-16 | 5.56e-28 (converged) | | below 1e-16 | 2.5e-19 |

Start |F| is about 0.55 times the last term (R2, F). For a and b the last term is 3.2e-4 (a: log-linear in D between 3.011, 2.1e-3, and 3.0115, 4.9e-5) and 4.9e-5 (b, t5). Call 1 gives about 1.5e-3 x start^2, call 2 about 50 x call1^2, and the floor of |F| is about 1e-27.
Step counts: stored steps 4639 (a) and 4178 (b) against 5239 for the D 3.0109375 state, whose pilot ran 2366 tilted steps, so about 2100 (a) and 1900 (b). Time per tilted step on macm3: 1.0 to 1.2 s on 8 threads (rii.py Newton steps and M 384 calls scaled), times 1.25 for 6 threads: 1.4 s.

| quantity | a | b |
|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | P 0.9 |
| node_half time | 90 s (45 to 240) | 90 s (45 to 240) |
| block between the new node and x0 (= start max\|F\|) | 1.8e-4 (3e-5 to 1e-3) | 2.7e-5 (3e-6 to 2e-4) |
| tilted steps | 2100 (1800 to 2500) | 1900 (1600 to 2300) |
| pilot call time (6 threads, nice 10) | 50 min (35 to 75) | 45 min (32 to 68) |
| max\|F\| after call 1 | 5e-11 (1e-12 to 1e-9) | 1e-12 (1e-14 to 1e-10) |
| max\|F\| after call 2 | 2e-19 (1e-22 to 1e-15) | 6e-26 (1e-29 to 1e-20) |
| calls to converge (\|F\| below 1e-26) | 3 (3 to 4) | 3 (2 to 4); P(2 calls) 0.3 |
| final max\|F\| | 1e-27 (3e-28 to 3e-27) | 1e-27 (3e-28 to 3e-27) |
| Delta22 - Delta21 | -6e-8 (-1e-8 to -2e-7) | -9e-9 (-1e-9 to -4e-8) |
| t5's Delta22 - Delta21 | -1.6e-8 (5e-9 to 1e-7) | -6e-10 (1e-10 to 5e-9) |
| point wall (node_half, start, calls) | 2.9 h (2.0 to 4.3) | 2.4 h (1.7 to 3.7) |
| peak resident set | 2.8 GB (2.4 to 3.5) | 2.7 GB (2.3 to 3.4) |
| gate (max\|F\| below 1e-3 after call 3) passes | P 0.97 | P 0.98 |

Where mine differs from t5's Delta shifts: shift taken proportional to the horizon tail to the power p. Near the wall the three shifts give p = 0.64 (3.011 to 3.01090625), t5's exponential extrapolation of the shifts' growth gives p = 1.6, and the proportional regime that I expect once the tail is small is p = 1, which sets my centre. The range covers p = 0.64 to 1.6 for a (1.9e-8 to 1.1e-7 from 3.011's -3.84e-7), and for b it covers 9e-10 to 3.5e-8 with the p = 1.6 end at t5's value.
Total: a then b about 5.3 h (3.7 to 8), so from the start at about 08:40 UTC the end is about 14:00 UTC (12:20 to 16:40).

## Scored: point a (D 3.01125), written 2026-12-14 12:00 UTC from a/*.jsonl, a/run_nh.out, a/*.log

| quantity | forecast (range) | got | in range |
|---|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | pass, exit 0 | yes |
| node_half time | 90 s (45 to 240) | 56.3 s | yes |
| start max\|F\| (block between the new node and x0) | 1.8e-4 (3e-5 to 1e-3) | 3.433e-4 | yes |
| tilted steps | 2100 (1800 to 2500) | 2058 | yes |
| pilot call time | 50 min (35 to 75) | 73.1, 74.7, 73.7 min (4386, 4484, 4419 s) | yes, at the top; 2.1 s per step against the 1.4 s I used |
| max\|F\| after call 1 | 5e-11 (1e-12 to 1e-9) | 1.395e-10 | yes |
| max\|F\| after call 2 | 2e-19 (1e-22 to 1e-15) | 1.069e-18 | yes |
| calls to converge | 3 (3 to 4) | 3 | yes |
| final max\|F\| | 1e-27 (3e-28 to 3e-27) | 3.949e-29 | no, 8 times below the low end |
| Delta22 - Delta21 | -6e-8 (-1e-8 to -2e-7) | +2.8036e-8 | no, the sign is wrong |
| t5's Delta22 - Delta21 | -1.6e-8 (5e-9 to 1e-7 in size) | +2.8036e-8 | no, the sign is wrong |
| point wall (08:16 to 11:59 UTC, node_half included) | 2.9 h (2.0 to 4.3) | 3.72 h | yes |
| peak resident set | 2.8 GB (2.4 to 3.5) | 2.58 GB | yes |
| gate (max\|F\| below 1e-3 after call 3) | P 0.97 | passes | yes |

Delta22 = 2.0841497015732285940688798988719118779861993426759 (call 3, `converged True`, 3 steps, 13335 s). Delta22 - Delta21 is 2.80361980e-8 against the order's Delta 2.0841496735370306, and 2.80361978e-8 against the start state's own Delta (2.08414967353703083540...). Delta moved by 2.8034e-8 in call 1, 1.8e-12 in call 2 and 1.4e-20 in call 3, so the sign and the first eight digits are fixed by call 2. Per-call contraction: call 1 |F| = 1.18e-3 x start^2 (forecast 1.5e-3), call 2 = 55 x call 1^2 (forecast 50). The final |F| of 3.9e-29 is below mm5's 1.2e-27 floor at D 3.01090625.
The pilot ends with "the converged state's own plan: 1626 tilted steps, 2058 used": the plan of the converged state has fewer steps than the 2058 the calls ran on.

## Point b revision, written 2026-12-14 12:00 UTC, before b's pilot call 1 ends

Point a ran at 2.1 s per tilted step on 6 threads, not 1.4. For b the call time becomes 1900 steps x 2.1 s = 67 min (60 to 76), and the pilot wall 3 x 67 min plus 1 min, about 3.4 h, the b end at about 15:30 UTC (15:00 to 16:10). The other b numbers stay as first written. The sign of Delta22 - Delta21 for b is now open: a's was positive while the three 22-node shifts nearer the wall were negative, so I give P 0.5 for a positive shift at b, magnitude between 1e-10 and 3e-8.

## Scored: point b (D 3.0115), written 2026-12-14 15:22 UTC from b/*.jsonl, b/run_nh.out, b/*.log

| quantity | forecast (range) | got | in range |
|---|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | pass, exit 0 | yes |
| node_half time | 90 s (45 to 240) | 58.3 s | yes |
| start max\|F\| (block between the new node and x0) | 2.7e-5 (3e-6 to 2e-4) | 1.989e-5 | yes |
| tilted steps | 1900 (1600 to 2300) | 1827 | yes |
| pilot call time | 67 min as revised (60 to 76); first written 45 min (32 to 68) | 65.2, 65.5, 65.9 min (3910, 3931, 3954 s) | yes for the revised value; the first-written range 32 to 68 min also holds, at the top |
| max\|F\| after call 1 | 1e-12 (1e-14 to 1e-10) | 8.678e-13 | yes |
| max\|F\| after call 2 | 6e-26 (1e-29 to 1e-20) | 7.871e-23 | no, 790 times above the point and 8 times above the top |
| calls to converge | 3 (2 to 4); P(2 calls) 0.3 | 3 | yes |
| final max\|F\| | 1e-27 (3e-28 to 3e-27) | 7.534e-28 | yes |
| Delta22 - Delta21 | -9e-9 (-1e-9 to -4e-8) as first written; revised P(positive) 0.5, magnitude 1e-10 to 3e-8 | +5.8066e-9 | no for the first-written value (sign); the revised magnitude range holds |
| t5's Delta22 - Delta21 | -6e-10 (1e-10 to 5e-9 in size) | +5.8066e-9 | no, the sign is wrong and the size is just above the top |
| point wall (11:59 to 15:18 UTC, node_half included) | 2.4 h (1.7 to 3.7); revised about 3.4 h (3.0 to 3.8) | 3.32 h | yes |
| end of b | revised about 15:30 UTC (15:00 to 16:10) | 15:18 | yes |
| peak resident set | 2.7 GB (2.3 to 3.4) | 2.57 GB | yes |
| gate (max\|F\| below 1e-3 after call 3) | P 0.98 | passes | yes |

Delta22 = 2.0879698707968720550135848971468071895692154892086 (call 3, `converged True`, 3 steps, 11840 s). Delta22 - Delta21 is 5.80663e-9 against the order's Delta 2.0879698649902436, and 5.80663e-9 against the start state's own Delta (2.0879698649902436466...). Delta moved by 5.8066e-9 in call 1, 5.8e-15 in call 2 and 2.8e-24 in call 3. Per-call contraction: call 1 |F| = 2.2e-3 x start^2 (a: 1.2e-3; forecast 1.5e-3), call 2 = 104 x call 1^2 (a: 55; forecast 50).
The pilot ends with "the converged state's own plan: 1591 tilted steps, 1827 used".
Across the two points the shift is not proportional to the start |F|: a/b is 4.83 in Delta22 - Delta21 and 17.3 in the start |F| (exponent 0.55). The shifts of the order, at the three 22-node rows nearer the wall (-3.84e-7 at D 3.011, -8.20e-7, -1.25e-6), are negative, and a (D 3.01125) and b (D 3.0115) are positive.
