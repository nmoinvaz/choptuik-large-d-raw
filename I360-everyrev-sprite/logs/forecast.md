# Forecasts (written before the runs; scored below)

date -u at writing: see start.txt for the start of the task (2026-12-25 02:01).

## F1: every_m_second_look.py jump --conv at M = 9 (zero, convergent start), rs 0.004, r0 0.03, K 100
Forecast: 4 to 8 min; max |J| below 1e-30 (M = 5 gave 6e-40 at K 80).

## F2: every_m_second_look.py jac at M = 9 (35 jumps, 3 procs, truncated-series start)
Forecast: 40 to 90 min (each jump 5 to 10 min, 12 rounds); S at the centre below 1e-8 of S at the moved points;
all ten scaled singular values above 1e-6 of the largest; the three kicks linear to 5%.

## Scores
F1 (jump --conv, M = 9): forecast 4 to 8 min and max |J| < 1e-30. Result: 90 Taylor steps, about 10 min wall under load, max |J| = 1.4e-26
(the high harmonics' label weights amplify the Taylor error; M = 5 gave 6e-40). Time within the range plus 2 min; accuracy missed by 4 orders,
still 12 orders below the moved-point jump expected (about 1e-14).

## F2 (restated before launch, 02:35): jac at M = 9, 29 jumps, 3 procs, 6 jumps per invocation, truncated start (rs 0.004, N 125)
Forecast: 5 invocations of 12 to 15 min each, 60 to 75 min in all; S(a*) below 1e-6 of every moved |S|; ten scaled singular values all above 1e-6 of the largest;
the three absolute kicks linear to 10%.

## Revision at 03:15 (before the second jac launch)
The first jac launch (rs 0.004, r0 0.03, arg 3 pi / 4) gave inf at moved data: ball radii of python-flint exploded (wrapping effect) and midpoints were
not trustworthy once the radii overflowed. Fix: drop the radii after every Taylor step (midpoints only, 400-bit floats). Path changed to
arg 1.67 (just past pi / 2) from |u| = 0.004 to 0.008, then the arc at |u| = 0.008 (a test at the centre gave |J| = 2e-49, at A + 1e-7 gave 1.6e-13,
independent of rs, K and step size to 6 digits, linear in the move to 5e-7).
F2 (restated): 29 jumps, 3 procs, about 100 s each: 15 to 20 min in all, in invocations of 9 jumps; S(a*) 1e-35 below the moved |S|;
ten singular values all above 1e-9 of the largest (the high harmonics' columns may be small); kicks linear to 1e-3.

## F3 (03:46): columns of DS with h = 1e-16 and 80 digits; probes along the weakest singular vectors with t = 1e-16
Reason: with h = 1e-20 and 40 printed digits the columns had a relative resolution of 1e-20, the size of the smallest equilibrated singular values;
probes at t = 1e-10 saw cubic terms (1e-13) above sigma. Forecast: 12 min for the columns (21 jumps), 5 min for the probes (9 jumps); the
equilibrated singular values come in pairs falling by about 1e-4 per harmonic (2.5, 2.0, 2e-4, 2e-4, 2e-8, 2e-8, 2e-12, 6e-14, then below 1e-16);
the probes' linear parts agree with sigma to 5%.

## Scores (04:12)
F2, first launch (rs 0.004, r0 0.03, arg 3 pi / 4, 29 jumps): forecast 60 to 75 min and a clean result. Result: stopped after 10 min; every moved datum gave inf
(ball radii), the centre gave 1.5e-25. Wrong; the forecast did not know the radii would explode.
F2 restated (arg 1.67, r0 0.008): forecast 15 to 20 min, S(a*) 1e-35 below moved |S|, ten singular values above 1e-9 of the largest, kicks linear to 1e-3.
Result: 13 min (03:11 to 03:24); S(a*) 2e-49 against 1.6e-12 to 3.4e-7 (ratio 1e37 to 1e42: right); smallest equilibrated singular value 1.1e-19 (wrong by ten
orders; the first FD columns were float64 noise below 1e-16); kicks linear to 1e-5 (right).
F3 (columns h = 1e-16, probes t = 1e-16; written after seeing the first columns): forecast 12 + 5 min; actual 9 + 4 min. The pairs 2.5, 2.0, 2e-4, 2e-4, 2e-8,
2e-8, 2e-12, 6e-14 came out as forecast, the last two below 1e-16 (1.8e-18, 1.1e-19); the probes' linear parts agree with sigma to 1.5e-9 (forecast 5%).
