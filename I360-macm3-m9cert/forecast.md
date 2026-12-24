# M = 9 certificate pilot (#360): forecasts

## Written 2026-12-23 23:00 UTC, before any run of this task

| quantity | forecast | basis |
|---|---|---|
| M = 7 order pilot 28/16 on this Mac: centre max\|q\|, V0 radius, W radius at step 400 | 4.34e-47, 1.04e-26, 5.09e-12, bit for bit as dh610 | the #1159 arithmetic is bit-reproducible |
| the same: seconds a step | 1.9 (1.5 to 2.5) | 1.36 at 20/12 on this Mac, times 1.4 (dh610's 3.68/2.64) |
| M = 9 seconds a Newton evaluation, rho 0.11 | 1230 (1200 to 1600 with three other runs) | 1225 to 1245 s on 2026-12-23 |
| M = 9 full step at p4 (the next Newton point), outer | 3e-24 (3e-25 to 3e-23) | quadratic, constant 93 from 4.3e-8 -> 1.7e-13 |
| M = 9 full step at p4, inner | 1.5e-22 (1e-23 to 1e-21) | the untuned H step, constant 5300 |
| M = 9 full step at p5 | below 1e-24 | if the integrator's error is that small |
| 320-bit repeat at p5 | agrees: below 1e-24 | the 256/320-bit difference at p3 was below the printed digits |
| nearest singularity of y+ at M = 9 | \|u\| about 70 near arg u = -0.1: arc radius 0.15 not allowed, 0.11 allowed | the 0.12 arc step collapsed at arg u = -0.16 |
| startcheck M = 9 | passes, N about 210, under 15 min | M = 7 passes with N = 171 |
| M = 9 pilot, centre max\|q\| after 400 steps, 20/12, 28/16, 32/18 | 1e-25, 1e-38, 1e-44 | t5: 28/16 is not enough, 32/18 is |
| M = 9 seconds a step on this Mac at 32/18 | 5 (3.5 to 8) | 1.8 times M = 7 (t5), 32/18 about 1.25 times 28/16 |

t5's forecast: order 28/16 is not enough at M = 9 (centre \|q\| above 1e-40), 32/18 is; about 1.8 times M = 7's
seconds a step; about 7 hours a box run on dh610.

## M = 9 pilots, written 2026-12-23 23:28 UTC
- Start data failed at the hard-coded 320 bits at p6 (exit 1); with 384 bits forced by prec384.py it passes (fp_orders.py).
- 400 steps, rho = xi1 = 0.11, h 1e-18, w 1e-40,1e-43,1e-45,1e-46 (widths extrapolated from M = 1..7, no FD).
- Forecast: 32/18: start data 5-10 min, 6 s/step (4-10) with 3 other processes; centre |q| at step 400 about 1e-50 (1e-54..1e-46).
  28/16 about 1e-42, 20/12 about 1e-28.

## Scores, written 2026-12-24 00:09 UTC (first runs)
- M = 7 28/16 pilot: every non-time field equals raw I360-dh610/order_pilot/ord28.json (hit). 3.21 s/step with four
  processes against 1.9 (1.5-2.5) forecast (miss).
- M = 9 evaluation: 606 s at 256 bits, 853 s at 320 bits, against 1230 s (1200-1600) (miss, faster).
- Full step at p4: outer 2.71e-24 (hit), inner 6.57e-26 against 1.5e-22 (miss).
- Full step at p5: 1.87e-32 < 1e-24 (hit). At p6 with 320 bits: 1.16e-57 (hit).
- Tolerance 1e-36 gave the same bits as 1e-32: h is set by NUM_RATE/A0, so tol does not bind and this run tests nothing.
- Start check: fails at 256 bits (series rounding), passes at 384; N = 211 (hit on N, miss on 256 bits).
- At 23:55 UTC another project's pausejobs stopped the flip control and the 32/18 pilot; wall times that span it are
  not run times.

## Runs started 00:15 UTC
- terms36 (one evaluation at p6, 36 Taylor terms, 320 bits): forecast 950 s; g differs from the 30-term g = 1.4e-57
  by 1e-55 to 1e-45.
- M = 9 pilot 28/16: forecast as above (centre |q| about 1e-42), about 5 s/step with four processes.
- 00:16 UTC: flip at rho 0.11 stopped by me (kill): arc step 3.03e-5 at step 800, 2.04e-5 at step 1050 and
  falling. flip10 (same flip, rho 0.10, p6, 256 bits): forecast 650 s, full step about 1.4 (> 1e-3).
- 00:29 UTC score flip10: full step outer 1.44, inner 1.76, |g| 1.485e-2, 739 s (forecast 1.4, 650 s). The
  control passes (bar: > 1e-3).
- M = 9 pilot 20/12 started: forecast centre |q| about 1e-28 at 400 steps, about 4 s/step with four processes.
- 00:33 UTC score terms36: 1051 s (forecast 950). g differs from the 30-term g by at most 1.3e-67 (forecast
  1e-55 to 1e-45: wrong, the truncation error is far smaller). The full step at p6 is 4.0e-55 against 1.2e-57.
## 00:34 UTC: one evaluation at p6 on radius 0.15 (the zero is radius-independent if y+ is analytic there)
- Forecast: 50% it integrates and |g| <= 1e-50 (about 600 s); 50% the arc step collapses as at 0.12 before.
## 00:50 UTC
- score m9 32/18 pilot: centre |q| 2.4e-56 at step 400 (forecast 1e-50, range 1e-54..1e-46: smaller than the range),
  V0 1.47e-31, W 5.8e-16, about 7 s/step outside the other project's pause (forecast 6).
- score rho15: integrates; |g| 4.3e-47, full step 6.2e-54, arc h 6e-3 (forecast 50/50). The 0.12 collapse was the
  untuned start.
- growth run (not a pilot): 32/18, rho = xi1 = 0.15, chart9, h 1e-18, widths as the pilots, checkpoint every 600 s,
  to run until about 05:30 UTC (chart9_r15: built from the rho 0.15 record; the box refuses a chart of another path). Forecast: start data 15 min, then 6.5 s/step, about 2400 steps (ray t about 0.45);
  centre |q| grows to about 1e-52..1e-46 there, V0 to 1e-28..1e-22.
## 01:14 UTC
- score m9 28/16 pilot: centre |q| 2.35e-49 at step 400 (forecast 1e-42: wrong, 7 orders smaller), V0 5.48e-28,
  6.6 s/step without start data (forecast 5).
- score m9 20/12 pilot: centre |q| 2.0e-34 (forecast 1e-28: wrong, 6 orders smaller), V0 4.55e-21, 4.2 s/step
  without start data (forecast 4).
- growth28 (as growth32 at 28/16, to 05:30): forecast centre |q| about 1e7 times growth32's at the same t, V0 about
  4e3 times, W and state the same, about 6.6 s/step.
- one finite-difference point (k = 0, s = +1, delta 1e-12, centre9_r15): forecast it runs, 300 to 900 s.
- kit centre check (m7_zero_mp.py check --M=9 --mixed, rho = xi1 = 0.15), 01:15 UTC: forecast CHECK PASS, 900 to 1800 s.
## 01:31 UTC
- score fd9_k0_s1: ran, 533 steps, 998 s (forecast 300 to 900: just above).
- score kit centre check: CHECK PASS, full step 6.2e-54, 953 s (forecast pass, 900 to 1800).
- M = 7 main box with growth.py (28/16, rho 0.15, stored chart, h 1e-14), for M = 7's centre |q|(t): forecast it
  reproduces the stored V0 and W at the same t within 1%, takes about 12,000 s, ends with centre |q| 1e-35 to 1e-33.
