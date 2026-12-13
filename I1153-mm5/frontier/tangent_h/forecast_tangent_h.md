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
