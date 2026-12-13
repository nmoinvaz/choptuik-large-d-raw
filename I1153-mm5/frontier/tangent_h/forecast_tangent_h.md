# Forecast for tangent_h (written 20:42 UTC 2026-12-13, before the run; t5's own forecast: tangent |F| at |h| 7.8e-6 below 1e-3 P 0.5, an h^2 range P 0.4)

Data I have: at |h| = 6.25e-5 the tangent |F| is 4.44e-2 at +h and 0.942 at -h; the copy 3.9e-2 at both; the control 0.948 at +h and 7.97e-2 at -h.
The copy is the linear term (|F_D| |h|, about 627 |h|), the tangent cancels it, so the tangent |F| is the second and higher orders. F(z + s h t) is 4e-2 to 8e-2 at s = +1 and 0.94 at s = -1 at both D.
Two models fit the two numbers (max norms, so indicative):
 (pole) F = c s^2 / (1 + s/rho), s = h / 6.25e-5, c 0.085, rho 1.1: a singularity at |h| about 7e-5 on the -h side; gives tangent |F| 1.2e-3 (+) and 1.5e-3 (-) at |h| 7.8e-6.
 (poly) F = a s^2 + b s^3, a 0.49, b -0.45 (a and b nearly parallel and cancelling at s = +1): gives 6.8e-3 (+) and 8.5e-3 (-) at 7.8e-6.
 (h^2 from the + side only) 6.9e-4. Weights: pole 0.4, poly 0.3, other 0.3. My ranges are 80% intervals over the three.

| h | tangent \|F\| mine (range) | copy \|F\| | tangent/copy | control \|F\| | tangent \|F\| / h^2 |
|---|---|---|---|---|---|
| +7.8125e-6 (D 3.0109453125) | 1.5e-3 (3e-4 to 8e-3) | 4.9e-3 (4.5e-3 to 5.3e-3) | 0.3 (0.07 to 1.5) | 1e-2 (4e-3 to 3e-2) | 2.5e7 (5e6 to 1.3e8) |
| -7.8125e-6 (D 3.0109296875) | 2.5e-3 (4e-4 to 1.5e-2) | 4.9e-3 | 0.5 (0.1 to 3) | 1e-2 (4e-3 to 3e-2) | 4e7 (7e6 to 2.5e8) |
| +1.5625e-5 (D 3.010953125) | 5e-3 (1e-3 to 3e-2) | 9.8e-3 (9e-3 to 1.06e-2) | 0.5 (0.1 to 3) | 2e-2 (8e-3 to 8e-2) | 2e7 (4e6 to 1.2e8) |
| -1.5625e-5 (D 3.010921875) | 8e-3 (1.5e-3 to 5e-2) | 9.8e-3 | 0.8 (0.15 to 5) | 2e-2 (8e-3 to 8e-2) | 3.3e7 (6e6 to 2e8) |
| +3.125e-5 (D 3.01096875) | 2.2e-2 (5e-3 to 1e-1) | 2.0e-2 (1.8e-2 to 2.1e-2) | 1.1 (0.25 to 5) | 4e-2 (2e-2 to 3e-1) | 2.2e7 (5e6 to 1e8) |
| -3.125e-5 (D 3.01090625) | 6e-2 (2e-2 to 3e-1) | 2.0e-2 | 3 (1 to 15) | 8e-2 (3e-2 to 4e-1) | 6e7 (2e7 to 3e8) |

Readings, with my probabilities:
| quantity | mine |
|---|---|
| tangent \|F\| at +7.8125e-6 below 1e-3 | 0.35 |
| tangent \|F\| at -7.8125e-6 below 1e-3 | 0.25 |
| both below 1e-3 (t5's 0.5) | 0.2 |
| tangent \|F\| at +3.125e-5 below 1e-3 (the walk gate) | 0.03 |
| tangent \|F\| at -3.125e-5 (D 3.01090625) below the cg start's 3.5e-2 | 0.4 |
| an h^2 range (F/h^2 at the two smallest \|h\| agrees within 30%, on both signs) (t5's 0.4) | 0.5 |
| F/h^2 at the smallest \|h\| of the two signs agree within a factor 2 | 0.6 |
| tangent/copy below the bar 0.1 at any of the six | 0.12 |
| every control above 0.1 x copy (fires) | 0.97 |
| odd/even of the tangent \|F\| ((F- minus F+)/(F- plus F+)) grows linearly in \|h\|: about 0.1, 0.2, 0.45 at 7.8e-6, 1.56e-5, 3.1e-5 (each within a factor 2) | 0.55 |
| \|F-\| above \|F+\| at every \|h\| | 0.9 |
| the scale length r (the \|h\| where F/h^2 of the two signs split by 2x) | 2.5e-5 (1e-5 to 7e-5) |

Run quantities (same state and LU as tangent_fd):
| quantity | mine |
|---|---|
| state | \|F\| 1.272e-28, 2366 steps (P 0.97) |
| Newton step | max\|dz\| 1.43e-25, pivots 1.982e-05 to 2.771e+01 (P 0.9 to 4 digits), 1900 s (1800 to 2700; cg shares the cores) |
| tangent | max\|dz/dD\| 1.377e+05, dDelta/dD 15.26331644 (P 0.9), 400 s (380 to 560) |
| the six starts | 56 s each, 340 s (320 to 450) |
| total | 2700 s (2400 to 3700), ends about 21:35 (21:25 to 21:55) |
| exit code | 1 (P 0.88) |
| peak memory | 2.3 GB RSS (2.0 to 3.0) |

## Scored (ended 21:25:41 UTC, exit 1, 2594 s, 10 threads; `run.log` and the six `tanh_*_tan.json` read by me at 21:26; scored 21:27 UTC)

State at D 3.0109375: |F| 1.272e-28, 2366 steps. Newton step: max|dz| 1.432e-25, pivots 1.982e-05 to 2.771e+01 (1793 s). Tangent: max|dz/dD| 1.377e+05, dDelta/dD 15.2633164427 (443 s). The six starts: 56 s each.
The rows at |h| 6.25e-5 are from `../tangent_fd/` (same state, jet tangent). Max norms throughout.

| h | D | tangent \|F\| | copy \|F\| | tangent/copy | control \|F\| | tangent \|F\| / h^2 |
|---|---|---|---|---|---|---|
| -6.25e-5 | 3.010875 | 9.421e-01 | 3.919e-02 | 24.04 | 7.970e-02 | 2.41e8 |
| -3.125e-5 | 3.01090625 | 1.520e-02 | 1.992e-02 | 0.763 | 3.980e-02 | 1.56e7 |
| -1.5625e-5 | 3.010921875 | 2.532e-02 | 9.948e-03 | 2.546 | 2.349e-02 | 1.04e8 |
| -7.8125e-6 | 3.0109296875 | 7.013e-03 | 4.971e-03 | 1.411 | 9.940e-03 | 1.15e8 |
| +7.8125e-6 | 3.0109453125 | 6.433e-03 | 4.966e-03 | 1.295 | 9.934e-03 | 1.05e8 |
| +1.5625e-5 | 3.010953125 | 2.354e-02 | 9.926e-03 | 2.371 | 2.531e-02 | 9.64e7 |
| +3.125e-5 | 3.01096875 | 3.441e-02 | 1.983e-02 | 1.735 | 3.970e-02 | 3.52e7 |
| +6.25e-5 | 3.011 | 4.439e-02 | 3.957e-02 | 1.122 | 9.483e-01 | 1.14e7 |

Even and odd parts of the tangent |F| (even = (F+ + F-)/2, odd = (F- - F+)/2; max norms, so indicative):

| \|h\| | F+ | F- | even | odd | odd/even | even / h^2 |
|---|---|---|---|---|---|---|
| 7.8125e-6 | 6.433e-03 | 7.013e-03 | 6.723e-03 | +2.90e-04 | +0.043 | 1.10e8 |
| 1.5625e-5 | 2.354e-02 | 2.532e-02 | 2.443e-02 | +8.93e-04 | +0.037 | 1.00e8 |
| 3.125e-5 | 3.441e-02 | 1.520e-02 | 2.480e-02 | -9.60e-03 | -0.387 | 2.54e7 |
| 6.25e-5 | 4.439e-02 | 9.421e-01 | 4.933e-01 | +4.49e-01 | +0.910 | 1.26e8 |

Reading: below |h| about 2e-5 the tangent |F| is a clean h^2 law, F = 1.1e8 h^2 (both signs within 10% at 7.8e-6 and 1.56e-5; local exponent 1.87 and 1.85 from 7.8e-6 to 1.56e-5; odd part 4% of even).
Above it the tangent |F| saturates at 2e-2 to 3.4e-2 (exponent 0.55 and 0.37 on the + side) and at -3.125e-5 is lower than at -1.56e-5; the -6.25e-5 value (0.94) is another regime. The break (r) is between 1.56e-5 and 3.1e-5.
The copy is linear (|F_D| = 636 per unit D, 1% between the signs), so the tangent beats the copy only below |h| = 5.8e-6 (ratio 1) and by 10x only below 5.8e-7. With the h^2 law, tangent |F| 1e-3 needs |h| 3.0e-6.
At no h of the six does the tangent come within the 0.1 bar. The control fires everywhere (control/copy 2.0 to 2.55 for the six; 24 and 2.03 at 6.25e-5).
The best start of the six at the cg's D 3.01090625 (h -3.125e-5) is 1.52e-2, 2.3x under the 3.5e-2 the cg started from.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| tangent \|F\| +7.8125e-6 | 1.5e-3 (3e-4 to 8e-3) | 6.43e-3 | in range, upper end |
| tangent \|F\| -7.8125e-6 | 2.5e-3 (4e-4 to 1.5e-2) | 7.01e-3 | in range |
| tangent \|F\| +1.5625e-5 | 5e-3 (1e-3 to 3e-2) | 2.35e-2 | in range, upper end |
| tangent \|F\| -1.5625e-5 | 8e-3 (1.5e-3 to 5e-2) | 2.53e-2 | in range |
| tangent \|F\| +3.125e-5 | 2.2e-2 (5e-3 to 1e-1) | 3.44e-2 | in range |
| tangent \|F\| -3.125e-5 | 6e-2 (2e-2 to 3e-1) | 1.52e-2 | miss, below |
| copy \|F\| at the three \|h\| | 4.9e-3, 9.8e-3, 2.0e-2 (within 8% to 10%) | 4.97e-3, 9.94e-3, 1.99e-2 | hit (six of six) |
| tangent/copy, six | 0.3, 0.5, 0.5, 0.8, 1.1, 3 | 1.30, 1.41, 2.37, 2.55, 1.73, 0.763 | five in range, -3.125e-5 below |
| control \|F\|, six | 1e-2, 1e-2, 2e-2, 2e-2, 4e-2, 8e-2 | 9.93e-3, 9.94e-3, 2.53e-2, 2.35e-2, 3.97e-2, 3.98e-2 | six in range |
| tangent \|F\| / h^2, six | 2.5e7, 4e7, 2e7, 3.3e7, 2.2e7, 6e7 | 1.05e8, 1.15e8, 9.6e7, 1.04e8, 3.5e7, 1.6e7 | five in range, -3.125e-5 below (my central values were 2 to 5x low at the four small \|h\|) |
| below 1e-3 at +7.8125e-6 (P 0.35) | | no | |
| below 1e-3 at -7.8125e-6 (P 0.25) | | no | |
| both below 1e-3 (mine 0.2, t5 0.5) | | no | |
| below 1e-3 at +3.125e-5 (P 0.03) | | no | |
| -3.125e-5 below cg's start 3.5e-2 (P 0.4) | | yes, 1.52e-2 | hit |
| an h^2 range (mine 0.5, t5 0.4) | | yes: 7.8e-6 to 1.56e-5, both signs within 10% | hit |
| F/h^2 of the two signs within 2x at the smallest \|h\| (P 0.6) | | 1.05e8 and 1.15e8 | hit |
| tangent/copy below 0.1 at any of six (P 0.12) | | no | hit |
| every control fires (P 0.97) | | yes | hit |
| odd/even grows linearly in \|h\|: 0.1, 0.2, 0.45 (P 0.55) | | 0.043, 0.037, -0.39 | miss |
| \|F-\| above \|F+\| at every \|h\| (P 0.9) | | no: at 3.125e-5 F+ 3.44e-2 above F- 1.52e-2 | miss |
| r, where F/h^2 of the two signs split by 2x: 2.5e-5 (1e-5 to 7e-5) | | between 1.56e-5 and 3.1e-5 (the split at 3.1e-5 is 2.3x) | hit |
| state check | 1.272e-28, 2366 | same | hit |
| Newton step | pivots the same to 4 digits (P 0.9), 1900 s (1800 to 2700) | pivots the same, 1793 s | time just below the range |
| tangent | max\|dz/dD\| 1.377e+05, dDelta/dD 15.26331644, 400 s (380 to 560) | 1.377e+05, 15.2633164427, 443 s | hit |
| the six starts | 340 s (320 to 450) | 6 x 56 s | hit |
| total, end | 2700 s (2400 to 3700), about 21:35 (21:25 to 21:55) | 2594 s, 21:25:41 | hit, at the bottom |
| exit code | 1 (P 0.88) | 1 | hit |
| peak memory | 2.3 GB RSS (2.0 to 3.0) | 2.13 GB RSS (footprint 1.61 GB) | hit |

Both models I fitted to the two points at 6.25e-5 were wrong: the pole model gave 1.2e-3 and the polynomial 7e-3 at 7.8e-6; the h^2 law from the + side only (6.9e-4) was too low because the + side at 6.25e-5 is already in the saturated regime.
