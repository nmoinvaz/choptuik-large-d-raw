# Forecast: gamma on W40, D 3.00965625, M 320, 22 nodes, 2431 steps (written 2026-12-16 02:04 UTC, before any check line)

References.
- mine, `../d3107500_m320_h22/` (W5, D 3.01075; same stored plan, same machine, 6 threads, venv-1274): checks 32.3, 22.8, 23.2 s; plain = stored = 3.333e-26, control 2.240e-04; Newton 4184 and 4386 s, 3.333e-26 -> 1.594e-28 -> 4.610e-29;
  factor 40,878 s, iterations 314.4, 261.5, 209.9, 213.8 s, residual check 50.7 s, compare step 210.0 s, wall 50,729 s, rss 3.006 GB, max abs M(lam)x / max abs x 1.982e-25.
- mine, `../d31084375_m320_h22/` (W2): factor 43,597 s, Newton 5392 and 5501 s.
- t5's forecast for this state: plain |F| about 5e-25 (1e-25 to 2e-24), Newton step 1 to about 2e-27. t5's lam fits: sigma 8.97506 (8.9747 to 8.9760).
- dh610's lam at D 3.00975: 8.95926; my W5 lam 8.7984900354566537690 at D 3.01075.
- The build differs from the W5 run's: venv-1294 (multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1) against venv-1274. No 6-thread timing exists for it. The FFT test ran 4 threads on the dense form: not comparable.
- The machine: unidentified `ab_swar` ran at about 100% CPU for 3 to 4 minutes three times during the FFT test; it can slow a 6-thread job.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 5e-25 | 1e-25 to 2e-24 (t5's) | t5's 1.6e-25 at 3.0108125 and 3.0e-25 on W32; my W5 3.333e-26 does not follow the trend, so the range is wide |
| `stored` check, max abs F | 5e-25 | 1e-25 to 2e-24; P(at most 1e-14) 0.97 | equal to plain in every run so far |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.2e-4 | 1e-6 to 1e-3 | 2.240e-04, 2.325e-04 |
| check seconds (plain, stored, control) | 32, 23, 23 | 20 to 120 each | W5 |
| stop rule (stored at most 1e-14, control above 1e-10) | go, P 0.95 | | risk: rii.py refuses the state |
| Newton seconds per step | 4,300 | 3,700 to 5,600 | W5's 4184 and 4386 s; build differs |
| Newton max abs F after step 1 | 2.4e-27 | 3e-28 to 3e-26; P(at most 1e-26) 0.8 | W5's step cut |F| by 209 times; 5e-25 / 209 = 2.4e-27 (t5: about 2e-27) |
| Newton max abs F after step 2 | 5e-28 | 5e-29 to 1e-26; P(at most 1e-26) 0.85 | W5: step 2 cut 3.5 times, W2: raised it 5.4 times |
| P(the gate stops the run, either step above 1e-26) | 0.2 | | the two rows above |
| Newton dDelta per step | magnitude 3e-30 for step 1, 3e-31 for step 2, sign open | 1e-31 to 3e-29; 1e-32 to 3e-30 | W5 +2.2e-30, +2.4e-31; the plain |F| is 15 times larger here |
| factor seconds | 41,000 | 34,000 to 52,000 | W5's 40,878 s, same plan, threads and machine; build differs |
| factor against my D 3.01075 factor (40,878 s) | 1.0 | 0.83 to 1.27 | |
| smallest / largest pivot of M(sigma) | 2.9e-5 / 1.4e3 | 1e-5 to 1e-4 / 1.1e3 to 2.0e3 | 2.845e-05 / 1.374e+03 (W5), 2.876e-05 / 1.291e+03 (W2) |
| lam | 8.9750 | 8.9744 to 8.9760 | t5's sigma 8.97506; my rise-per-step extrapolation from dh610's 8.95926 gives 8.9749; my past lam - sigma: 3e-4 (W2), 9e-5 (W5) |
| gamma = 1/lam | 0.111421 | 0.111408 to 0.111428 | the same lam (1/8.9750, 1/8.9760 to 1/8.9744) |
| iterations to tol 1e-15 | 4 | 3 to 6 | the sigma to lam gap about 1e-4 to 3e-4, 4 iterations at 9e-5 and 3e-4 |
| seconds per iteration | 250 | 190 to 330 | 204 to 314 s |
| max abs M(lam)x / max abs x | 1e-23 | 1e-25 to 1e-19 | 1.98e-25 (W5), 6.79e-23 (W2), 2.4e-21 (21 nodes) |
| lam(after) - lam(before Newton) | magnitude 1e-20, sign open | 1e-23 to 1e-17 | -6.3e-22 (W5), -2.1e-19 (W2); the Newton steps move the state more here |
| residual check, compare step seconds | 51, 210 | 40 to 120, 150 to 330 | W5 |
| max resident set | 3.0 GB | 2.7 to 3.6 | 3.006 GB (peak footprint 3.377 GB) |
| main-run wall | 51,000 s | 44,000 to 62,000 | 120 + 2 x 4,300 + 41,000 + 4 x 250 + 51 + 210 (the 30 h timeout is 108,000 s: P(timeout) 0.02) |
| exit code | 0 | P 0.9 | |

Pass (t5): the control fires, the stored check is at most 1e-14, the gate passes (or the restart rule applies), and the iterations reach 1e-15 within the 16-step cap; the run ends inside the 30 h timeout.
Open before the main run: how the gate and the restart rule fit together (see the question to t5; nothing is decided here).
