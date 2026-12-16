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

## Scored (2026-12-16 17:26 UTC, numbers from the files of this folder and of `../d3107500_m320_h22` (W5))

Forecast ranges are my own judged ranges from W5, W2 and t5's numbers, not statistics. Of the 24 rows: 16 inside or as forecast, 1 partly (the check seconds, the control 1 s under), 6 outside, 1 unscored (the exit code).

| quantity | forecast | actual | score |
|---|---|---|---|
| `plain` check max abs F | 5e-25 (1e-25 to 2e-24) | 4.711e-26 | BELOW |
| `stored` check max abs F | 5e-25 (1e-25 to 2e-24) | 6.636e-26 | BELOW |
| `control` max abs F | 2.2e-4 (1e-6 to 1e-3) | 3.377e-04 | inside |
| check seconds plain, stored, control | 32, 23, 23 (20 to 120 each) | 38, 20, 19 | inside, inside, BELOW by 1 s |
| stop rule | go, P 0.95 | go | as forecast |
| Newton seconds per step | 4,300 (3,700 to 5,600) | 6008, 6085 | ABOVE, ABOVE (1.44x and 1.39x of W5) |
| Newton max abs F after step 1 | 2.4e-27 (3e-28 to 3e-26) | 1.876e-28 | BELOW (the cut was 354x, W5 209x) |
| Newton max abs F after step 2 | 5e-28 (5e-29 to 1e-26) | 8.226e-28 | inside (a rise of 4.4x) |
| gate stops the run | P 0.2 | no | as forecast (the gate was changed to the last step, t5 m392) |
| Newton dDelta step 1, step 2 | 3e-30 (1e-31 to 3e-29), 3e-31 (1e-32 to 3e-30) | +1.954e-29, -6.318e-31 | inside, inside |
| factor seconds | 41,000 (34,000 to 52,000) | 41810.9 | inside |
| factor against W5 (40,878.4 s) | 1.0 (0.83 to 1.27) | 1.0228 | inside |
| smallest pivot of M(sigma) | 2.9e-5 (1e-5 to 1e-4) | 2.447e-05 | inside |
| largest pivot of M(sigma) | 1.4e3 (1.1e3 to 2.0e3) | 4.403e+03 | ABOVE (W5 1.374e+03) |
| lam | 8.9750 (8.9744 to 8.9760) | 8.9750751327625606206 | inside (sigma + 1.513e-05) |
| gamma = 1/lam | 0.111421 (0.111408 to 0.111428) | 0.1114196800815188696 | inside |
| iterations to tol 1e-15 | 4 (3 to 6) | 3 | inside |
| seconds per iteration | 250 (190 to 330) | 296.4, 244.5, 195.9 | inside |
| max abs M(lam)x / max abs x | 1e-23 (1e-25 to 1e-19) | 2.667e-24 | inside |
| lam(after) - lam(before Newton) | 1e-20 magnitude (1e-23 to 1e-17), sign open | +9.567e-21 | inside |
| residual check, compare step seconds | 51 (40 to 120), 210 (150 to 330) | 49, 198 | inside, inside |
| max resident set | 3.0 GB (2.7 to 3.6) | 3.866 GB (peak footprint 3.017 GB) | ABOVE (W5 3.006 GB, footprint 3.377 GB) |
| main-run wall | 51,000 s (44,000 to 62,000) | 54906 s | inside |
| exit code | 0, P 0.9 | not logged by chain.sh | unscored: the result and compare rows were written and `time -l` printed, rc was not captured |

The exit code was not logged: `chain.sh main` does not record it. The result and compare rows were written and `time -l` printed, which a killed run does not do.

### The misses

- plain 4.711e-26 and stored 6.636e-26, below the range, and not equal to each other. mm5's `planchk` (raw 92e2a51cad, `I1153-mm5/frontier/h22/planchk`) read the same state: `W40_stored.log` (valley match, stored plan) 6.636e-26,
  my stored check to four digits; `W40_out_stored.log` (the walk's outward match, stored plan) 8.859e-28, the walk record; `W40_out_own.log` (outward match, own plan) 3.629e-26.
  The stored check is 75 times the walk's own |F| because rii.py evaluates the inward layout from the valley node and the walk solved the outward one (t5's m403),
  and a fresh plan under the outward match is 41 times the stored plan's. The stored check should have been forecast from these numbers, not from the plain checks of other states.
- Newton step 1 ends at 1.876e-28, below the range (the good side): it cut |F| 354 times against W5's 209. Step 2 raised it 4.4 times, to 8.226e-28. Both steps' dDelta are inside the forecast. The gate (step 2 only, after t5's m392) passed.
- Newton step seconds, 6008 and 6085, are 1.44 and 1.39 times W5's (4184, 4386) and above the range. Cause not found. The factor is 1.023 times W5's, so the kernel alone does not give 1.4 times.
  Whole-run counters from `time -l`, which cannot be split by stage: user 321573 s against 297417 s (1.081x), wall 54906 against 50729 s (1.082x),
  cycles 6.319e+14 against 6.202e+14 (1.019x), instructions retired 1.762e+15 against 2.048e+15 (0.860x),
  so the instructions per cycle are 2.79 against 3.30. Both runs used 5.86 and 5.86 cores of user time per second of wall. The sampler covers the factor onward (71 entries); the Newton steps have two samples.
- Largest pivot of M(sigma) 4.403e+03 against W5's 1.374e+03 (3.2 times) and above the range; the smallest 2.447e-05 against 2.845e-05. Not explained.
- Max resident set 3.866 GB against W5's 3.006 GB, above the range; the peak footprint is 3.017 GB against W5's 3.377 GB. Not explained.

### The factor against W5

41810.9 s against 40878.4 s: 1.023 times. W40 ran on venv-1294 (multishoot 10.1.1, multisolver 0.9.1, multidouble 10.3.0) and W5 on venv-1274 (multishoot 7.2.0, multisolver 0.6.0, multidouble 7.3.0),
on the same 2431-step plan, 6 threads and machine. W5's factor shared the cores with the #1294 build for 25 of its 681 minutes (CPU 522% against 587%), worth about 0.4% of it.
mm5 measured venv-1274 4.8% faster at 6 threads on W37's tilted state. Here it is one run of each on a fanless machine: the 2.3% is a difference of two single timings, not an interval.
