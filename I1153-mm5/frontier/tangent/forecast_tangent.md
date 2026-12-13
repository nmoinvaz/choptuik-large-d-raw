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
