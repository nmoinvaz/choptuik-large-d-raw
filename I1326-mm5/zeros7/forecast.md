# Forecasts (written before each run; all times UTC, from date -u)

Start of session 2026-12-23 00:11; cap 08:11.

## F1 step 1a, one known M = 3 point (00:16)
Time 1 min. r1 at (3.770, 1.130) agrees with the sprite's to better than 1e-7 relative.

## F2 step 1b, M = 5 locate for the known second zero from its M = 3 zero (00:16)
Time 20-60 min (cold M = 5 tune, then 5-10 Newton/Broyden points). Ends at (3.661910241, 1.102974183) within 1e-6: PASS.

## F3 step 3, M = 5 locate for Z2 (00:16)
Time 20-60 min. A zero near (5.0036, 1.4037) shifted by about 0.1; |F5/F3| about 0.1 (guess, no data).

## F4 step 4, the M = 3 count (00:16)
223 midpoints and the INCOMPLETE corners first, then deeper levels: 2-3.5 h at 4-6 processes. Result: the two known
ZERO cells and no third; CLEAR above 80% of the area; some cells left INCOMPLETE at w/w_inf 0.95.

## F4b step 4 rescored early (00:18)
A point takes about 24 s here (sprite 60 s), about 10 points a minute on 4 processes: the 223 midpoints in under 30 min.

## F5 step 2, Z1 at M = 7 (00:18)
Forecast place: M 5 minus 0.06 of the M 3 -> 5 shift, the known zero's pattern: (A, w/w_inf) = (4.3595, 1.191).
|F7/F5| about 0.09. M 5 -> 7 shift about 0.005 (bar: below the M 3 -> 5 shift 0.079). Time: tune 20 min, each run
(rho 0.12, 0.10) 30-60 min, side by side.

## F5b Z1 M = 7 tune (00:31)
The cold tune at rho 0.12 ran toward a singularity on the arc (z1/t7_r012_cold.log; stopped). Now rho 0.10 first, where
the raw jumps are about 1e7 times smaller, then 0.12 from it. 10-15 min per evaluation at first; tune done in 60 min.

## Scores (00:39)
F1 right: relative difference 0, under 1 min. F2 right: (3.661910241, 1.102974183), 6e-11 from the stored zero; 23 min.

## F3b Z2 at M = 5, restarted (00:41)
With M = 3's Jacobian |r1| stuck at 2e-22 (from 4.7e-22) over 6 points. A fresh M = 5 difference Jacobian at
(4.944, 1.357) instead, cap 0.05: a zero within |dA| 0.2 in 25 min, or none there (even odds).

## Score F5 (tune part, 00:54)
Wrong on time: about 4.5 min per evaluation at rho 0.10 and more than 5 evaluations (nested H5/H steps).

## Scores (01:55)
F3b wrong: no zero found by locate; |r1| fell only 5x while (A, w) ran to (5.24, 1.08).
F4 count: finished 01:35, every point valued, two ZERO cells, none new.
F5 tune: converged 01:44 after 17 evaluations (4411 s), r1 1.4e-30.

## F6 M = 7 Newton and the Z2 M = 5 grid (01:55, after it 0 of both Newton runs)
Newton at rho 0.10 and 0.12: zero near (4.3595, 1.191) + 0.005, the radii within 1e-6, done in 30-45 min.
M 5 -> 7 shift about 0.01, so CONFIRMED. Z2 grid (48 points, M = 5): 25 min; I expect no zero in the box (60%).

## F7 Newton with --modes=nest from the full step of rho 0.10's it 3 (02:08)
auto at 0.12 from the tuned point went nonlinear (|g| 9.9 at it 1; killed), and at 0.10 an H step at it 3 (1.03e-9, over
auto_h by 3%) spoiled the weak harmonic-3 direction. nest takes the H5 step first. Full step <= 1e-8 within 3
iterations at both radii (15 min), radii within 1e-6 (70%).

## Scores and F8 (02:25)
F6, F7 wrong: the full Newton step of m7_zero_mp on untuned inner harmonics is falsely small (Schur complement
contaminated); at radius 0.10 the outer Schur complement is near 2e-28, not 1e-16.
F8 locate at M = 7, radius 0.12, from (4.358877, 1.185838): zero within 3e-4 of there, |F7/F5| 0.09, M 5 -> 7 shift
0.010; 1.5 h. Radius 0.10 after it: within 1e-6 (60%), done by 06:00.

## F9 Z2 at M = 5, third try (02:38, scored as it runs)
The winding grid has one ZERO cell (A 4.9-5.0, w 1.25-1.30); locate from its bilinear root: zero near (4.945, 1.281),
|F5/F3| about 0.1, done in 15 min.

## F10 Z1 radius 0.10 Jacobian and Z2 at M = 7 (03:03)
Scores: F9 right (4.944905, 1.281204, |F5/F3| 0.102, 20 min). F8 so far: the FD tunes took 25 min each, not 5.
Z1 0.10: FD tunes 20 min; locate with that Jacobian done by 05:00, within 1e-6 of 0.12 (60%).
Z2 M = 7 tune at radius 0.10, cold at the M 5 zero: converges in 60-90 min; zero near (4.951, 1.293),
|F7/F5| about 0.1, confirmed (55%); done by 07:00 if the tune converges.

## F11 Z2 at M = 7 (04:03)
F10: Z1 0.10 located, 1.4e-10 from 0.12 (right); Z2 M = 7 tune at 0.10 took 13 evaluations, 58 min (right).
Z2 M = 7: tune at 0.12 30 min, locate with M = 5's Jacobian zero by 05:45; |F7/F5| about 0.1, shift from M 5 about
0.02, confirmed (60%). 0.10 zero within 1e-6 by 07:00.

## F12 (05:37)
F11: wrong on time and place so far. The 0.12 locate's second tune stalled (step 1e-6 on the arc) and was stopped at
05:40. From the 0.10 finite differences the zero is near (4.931, 1.268), shift from M 5 about 0.019. Forecast: 0.10
zero by 07:00 within 0.003 of that; |F7/F5| about 0.1; the rule passes at one radius (70%).

## Scores (08:54)
F12: 0.10 zero at (4.935217, 1.266926), 0.0043 from the forecast place (wrong, bar 0.003), at 08:35 (wrong on time).
|F7/F5| 0.106 right. The rule passes, at both radii.
No forecast was written before the 07:49 restart (run/z2m7.sh, done 08:50).
