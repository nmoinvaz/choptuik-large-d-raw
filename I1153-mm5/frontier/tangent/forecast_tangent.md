# Forecast, tangent start from nh3109375cf (written 2026-12-13 18:31 UTC, before step 1 runs; two lanes still run)

Basis. The copy's |F| is linear in h: 3.957e-02 at h = +6.25e-5 and 3.919e-02 at h = -6.25e-5 (t5's dry numbers), so |F_copy| = 633 |h| and the copy's Newton step
reaches max|dz| about 9 over h = 6.25e-5 (lane B at 3.010875: 9.10; nh3110f to 3.0109375: 8.9), i.e. |dz/dD| about 1.4e5, in the weak direction (pivot 2e-5). The tangent
removes the part of |F| linear in h. What is left is the second order term. The Newton constants seen here (c = |F1|/|F0|^2 = 11.6 and 47 for these steps)
put the quadratic term of the weak direction at 1/2 F_zz d^2 = c |F0|^2 = 1.8e-2 for d = 9. If the tangent gets 95% of that move right, the weak direction's error is 0.45,
a factor 20 less and the quadratic residual a factor 400 less. The strong directions' second order term in D (F_DD, F_Dz z') is not known; it sets a floor.
The held parabola (`../D3.010875p/`) had |F| 1.3e-3 and still failed with full max|dz| 2.49, so a small |F| alone does not rescue the step: the error in the weak direction
must come down to the linear range, 0.06 to 0.16 in max|dz|.

| quantity (step 1) | forecast | range |
|---|---|---|
| kernel probe | True | (printed already: True at 18:29) |
| state check: \|F\| at D0, tilted steps | 1.3e-28, 2366 | steps 2366 (90%); \|F\| 1e-29 to 1e-27 |
| copy \|F\| at 3.011 and 3.010875 | 3.957e-02, 3.919e-02 | each within 1% of t5's: 85% |
| Newton step at the state: max\|dz\|, smallest pivot | 1e-14, 2.0e-05 | pivot 1.9e-5 to 2.1e-5 (as the other solves 1.97e-5 to 2.0e-5) |
| tangent: max\|dz/dD\|, dDelta/dD | 1.5e5, -15.5 | max\|dz/dD\| 5e4 to 5e5; dDelta/dD -14 to -17 |
| tangent \|F\| at 3.011 | 2.5e-03 | 2e-04 to 1.2e-02; ratio to the copy 0.06 (bar 0.1) |
| tangent \|F\| at 3.010875 | 2.5e-03 | 2e-04 to 1.2e-02; P(ratio <= 0.1) 70% |
| control \|F\| at either D | 7.9e-02 (2 x the copy) | 1.6 to 2.4 x the copy; P(fires at both) 92% |
| step 1 passes at both D (exit 0) | P 0.62 | t5: 0.65 |
| at 3.011, centre f0 error: tangent / copy | 0.08 | P(<= 0.1) 62% (t5: 0.7) |
| at 3.011, k/M > 0.8 error: tangent / copy | 0.15 | P(tangent smaller than copy) 75% |
| at 3.011, Delta error: tangent / copy | 0.05 | the tangent's Delta carries O(h^2) |
| tangent Delta - Delta0 at 3.010875 | 2e-06 | 1e-07 to 2e-05; P(within 1e-6) 35% (Delta0 is itself a parabola with its own error) |
| time of the call at 10 or 8 threads | 30 min | 18 to 50 (one Jacobian and LU as one pilot call; three charts; no line search) |
| peak memory | 2 GB | 1.5 to 4 |

| quantity (step 2, pilot from the tangent start at 3.010875) | forecast | range |
|---|---|---|
| state 0: \|F\| | the same as the tangent's at 3.010875 | |
| call 1: full max\|dz\| | 0.6 | 0.1 to 3; P(<= 0.5) 45% |
| call 1: lam | 1/2 | 1: 30%; 1/2 to 1/4: 35%; 1/8 or less: 35% |
| call 1: cut | 6 | 1.0 to 100; P(cut >= 2) 55% |
| P(run goes past call 1) | 55% | |
| P(converges at it_max 8) | 0.35 | t5: 0.5 |
| if converged: Delta - Delta0 | 2e-6 | within 1e-6: 40% |
| time of a call at 10 or 8 threads, alone | 28 min | 20 to 40 |

Verdict (t5): the tangent is the start that closes the gap if it converges; then the walk goes on by tangent starts. If not, Levenberg-Marquardt (`driver.lm_solve`) is the next
method; t5 is wiring it into the pilot.

## Step 1 scored (19:11:45 UTC, `run1.log` and the two `_tan.json`, read by me; exit 1, FAIL at both D, the control fires at both; 2244 s at 10 threads)

Step 2 (`../D3.010875t/`) was not run: its condition is a pass of step 1.

| | D 3.011 (h +6.25e-5, planted) | D 3.010875 (h -6.25e-5, real) |
|---|---|---|
| tangent max \|F\| | 4.439e-02 | 9.421e-01 |
| copy max \|F\| | 3.957e-02 | 3.919e-02 |
| control z - h t max \|F\| | 9.483e-01 | 7.970e-02 |
| tangent / copy (bar 0.1) | 1.122 | 24.04 |
| control / copy | 23.96 | 2.034 |
| tangent Delta | 2.0802879772823921 | 2.0783800627270534 |
| tangent Delta - Delta0 | | +1.434e-05 |

At D 3.011 against the truth (dh610's nh3110f, converged there):

| start | centre f0 | k/M <= 0.8 | k/M > 0.8 | Delta |
|---|---|---|---|---|
| tangent | 4.53 | 2.12e-01 | 3.03e-01 | -1.26e-05 |
| copy | 8.60 | 3.56e-01 | 3.15e-02 | -9.67e-04 |
| control | 17.2 | 7.10e-01 | 3.35e-01 | -1.92e-03 |
| tangent / copy | 0.53 | 0.60 | 9.6 | 0.013 |

State, tool and kernel: state |F| 1.272e-28, 2366 steps, copies 3.957e-02 and 3.919e-02: the same as t5's dry numbers. Newton step at the state: max|dz| 1.432e-25, pivots 1.982e-05 to 27.7 (1683 s);
tangent: max|dz/dD| 1.377e+05, dDelta/dD +15.263 (427 s); the three charts and starts about 2 min each.

Readings (mine, from these numbers):
1. The tangent halves the copy's centre error at 3.011 (4.53 against 8.60), not a tenth. The displacement the copy misses is z(3.011) - z(3.0109375), about 8.6 in the centre, so the tangent leaves 53% of it.
2. The two sides differ. The control at 3.011 and the tangent at 3.010875 are the same point z - 6.25e-5 dz/dD, at two D 1.25e-4 apart, and read 0.948 and 0.942: |F| does not depend on D at that
   point, it depends on the displacement along dz/dD. Along +dz/dD by h the residual is 4.4e-2, along -dz/dD it is 0.94.
3. Delta: the tangent's Delta is 77 times closer to the truth than the copy's at 3.011 (-1.26e-5 against -9.67e-4). At 3.010875 it sits 1.43e-5 above Delta0 (the parabola's own error is not known), opposite in sign
   to the 3.011 error: an error odd in h, which a cubic term gives and a quadratic does not.
4. The Taylor step z + h dz/dD is not in its small-h regime at h = 6.25e-5 (about 1e-4 is the scale of the curve's change). Nothing here says what h it is in. A call with smaller |h| from the same state would (not run).

| quantity | forecast | actual | score |
|---|---|---|---|
| kernel probe | True | True | hit |
| state check: \|F\| at D0, steps | 1.3e-28, 2366 | 1.272e-28, 2366 | hit |
| copy \|F\| at 3.011 and 3.010875 | 3.957e-02, 3.919e-02 | the same | hit |
| Newton step at the state: max\|dz\| | 1e-14 | 1.43e-25 | miss (11 orders; the state's residual is 1e-28) |
| smallest pivot | 2.0e-05 (1.9e-5 to 2.1e-5) | 1.982e-05 | hit |
| tangent: max\|dz/dD\| | 1.5e5 (5e4 to 5e5) | 1.377e5 | hit |
| dDelta/dD | -15.5 (-14 to -17) | +15.26 | magnitude hit, sign wrong in my forecast (Delta rises with D) |
| tangent \|F\| at 3.011 | 2.5e-03 (2e-4 to 1.2e-2) | 4.44e-02 | miss |
| tangent \|F\| at 3.010875 | 2.5e-03 (2e-4 to 1.2e-2) | 9.42e-01 | miss |
| control \|F\| | 2 x the copy at either D (1.6 to 2.4) | 2.03 at 3.010875, 24.0 at 3.011 | one hit, one miss |
| control fires at both | 92% | fires at both | hit |
| step 1 passes at both D | P 0.62 | failed at both | miss |
| at 3.011, centre f0: tangent / copy | 0.08, P(<= 0.1) 62% | 0.53 | miss |
| at 3.011, k/M > 0.8: tangent / copy | 0.15 | 9.6 | miss |
| at 3.011, Delta: tangent / copy | 0.05 | 0.013 | hit (better) |
| tangent Delta - Delta0 at 3.010875 | 2e-06 (1e-7 to 2e-5) | +1.43e-05 | in range, point off by 7; P(within 1e-6) 35%: not within |
| call time | 30 min (18 to 50) | 37 min (2244 s) | in range |
| peak memory | 2 GB (1.5 to 4) | 2.12 GB RSS (footprint 1.62 GB) | hit |
| step 2 | | not run | |
