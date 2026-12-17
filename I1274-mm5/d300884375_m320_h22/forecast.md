# Forecast: gamma on the walk state W66r, D 3.00884375, M 320, 22 nodes (written 2026-12-17 12:40 UTC, before any check line)

Reference run: `../d31090625_m320_h22/` (22 nodes, D 3.01090625, 10 threads, rii.py of 449a5924): checks 23, 16, 20 s; Newton steps 1,998 and 1,942 s; factor 15,685 s (pivots 2.89e-05..1.19e+03); 5 iterations of 227.9, 212.8, 212.3, 171.7 and 170.2 s (first change +5.907e-04 against sigma); compare step 174.0 s; wall 20,858.88 s; user cpu 195,114 s, sys 258 s; max resident set 4.002 GB; lam 8.7745492982671458771, gamma 0.11396596748251062839.
Scale: W66r's plan has 7,496 total steps against 5,691 for the reference state (the walk cost model's own-plan steps), so the times go with 1.317. Beside the run: two or three 4-thread check-only evaluations of m457 (about 1 min each, nice 10) while the Newton steps run, nothing else on the 18 cores (both walk lanes stopped).

| quantity | forecast | range | basis |
|---|---|---|---|
| check seconds (plain, stored, control) | 30, 21, 26 | 20 to 60 each | 23, 16, 20 s x 1.317 |
| `plain` check (own plan), max abs F | 1.65e-27 | 5e-28 to 1e-26 | R5: W66r's own-plan point check read 1.651e-27 |
| `stored` check, max abs F | 2.7e-28 | 1e-28 to 2e-27 | R5: 2.745e-28 on the stored plan |
| plain / stored | 6 | 1 to 20; P(within 10x) 0.85 | the two R5 numbers; t5: ratio 6.0 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 | 1e-4 to 1e-3 | 2.289e-04 on the reference |
| stop rule (stored at most 1e-14, control above 1e-10, ratio within 10x) | go, P 0.88 | | the ratio is the weakest leg |
| Newton seconds, step 1 / step 2 | 2,630 / 2,560 | 2,300 to 3,200 | 1,998 and 1,942 s x 1.317 |
| Newton max abs F after step 1 | 3e-28 | 1e-28 to 2e-27 | the reference's steps moved |F| by x0.13 and x3.3 around the floor |
| Newton max abs F after step 2 | 5e-28 | 1.5e-28 to 3e-27; P(below 1e-26) 0.95 | t5's bar is below 1e-26 |
| Newton dDelta per step | magnitude 3e-32, sign open | 1e-33 to 1e-30 | +1.76e-31 and +6.1e-32 at the reference |
| factor seconds | 20,650 | 18,500 to 26,000 | 15,685 s x 1.317 |
| smallest / largest pivot of M(sigma) | 2e-5 / 1.5e3 | 5e-6 to 1e-4 / 5e2 to 5e3 | 2.89e-5 / 1.19e3 at the reference; sigma is 4% higher and D 0.002 lower |
| iterations to tol 1e-15 | 5 | 4 to 6; P(4) 0.3, P(5) 0.4, P(6) 0.2, P(7 or more) 0.1 | 5 at the reference; a worse sigma costs one |
| first iterate, lam - sigma | 1e-3 in magnitude | 1e-4 to 1e-2; P(above 1e-3) 0.5 | 5.9e-4 at the reference, whose sigma came from lower-D values; t5's fit is an extrapolation |
| seconds per iteration | 300, 280, 280, 226, 224 | mean 262; 200 to 380 | the reference x 1.317 |
| residual check, max abs M(lam)x / max abs x | 1e-24 | 1e-27 to 1e-15 | 9.134e-25 at the reference |
| compare step | 230 s | 190 to 300 | 174.0 s x 1.317 |
| gamma | 0.1097 | 0.1090 to 0.1105 | 1/9.1177 = 0.10968; the reference's gamma is 1/lam to 20 digits |
| total wall | 27,500 s | 24,500 to 34,000 | 20,859 s x 1.317 |
| user cpu / sys | 257,000 s / 340 s | 230,000 to 300,000 / 250 to 600 | 195,114 s and 258 s x 1.317 |
| max resident set | 5.3 GB | 4.8 to 6.0 | 4.002 GB x 1.317 (the blocks scale with the steps) |
| exit code | 0 | P 0.9 | |
| end of the run | about 20:30 UTC | 18:30 to 23:00 | start about 12:50 |

Calls: P(stored at most 1e-14) 0.95, P(control above 1e-10) 0.97, P(plain within 10x of stored) 0.85.
Pass (t5): the control fires, Newton |F| below 1e-26 after the steps, the iterations reach 1e-15 within the 16-step cap.
Beside this run (not mine): four venv-weil jobs (trust.py x3, sieve.py), one core each, see load_at_start.txt.
