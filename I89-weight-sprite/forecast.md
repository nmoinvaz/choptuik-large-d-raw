# Forecast (written before any measurement run, 2026-12-23)

Reasoning that fixes the window of (s, nu) first.
- The join row evaluates the horizon series at t_l = 0.51. On l1 with w_q = C(s+q-1,q) nu^q this functional is bounded only if
  nu >= t_l (for nu < t_l, (t_l/nu)^q / C(s+q-1,q) grows without bound as q -> infinity). The tail contraction needs
  lambda < 1, which 13.8.3 has up to nu about 0.55. So nu is in [0.51, 0.55] and only s is free.
- The solution's own norm is sum |a_q| w_q = (1 - nu/R)^(-s) for a_q ~ R^-q. R (radius of the horizon series) is about 0.57 to 0.6,
  so (1 - nu/R) is about 0.05 to 0.15: price 1e6 per unit of s^... i.e. (0.1)^(-s): 10^s up to 20^s.
- The y-output block (G e_q in the w-norm) has the weight w_j/w_q >= nu^(j-q) for s >= 1, so it can only get worse than at s = 0
  (3.0e13 at nu = 0.51 in 13.8.4), unless the tangent correction S Y dF G e_q cancels it (not measured before).
- The join block |Y dF G e_q|/w_q is cured: at q = 19, s = 48, w_19 is about 2e11 against 1.07e10 unweighted: 0.05.

| quantity | forecast |
|---|---|
| ||A|| at s = 0, nu = 0.54 | 1.3e15 (known; reproduce within 1%) |
| ||A|| at s = n/2 = 24, best nu | 1e17 to 1e30 (the S block and ||Y|| 1e5 times the price (1-nu/R)^-24) |
| ||A|| at s = n = 48 | 1e40 to 1e60 |
| Z2 at s = 0 | ||A|| times C2, C2 about 1e1 to 1e5 (13.8 mu 2, H2 5e4): 1e16 to 1e20 |
| ||A|| Z2 at any (s, nu) | above 1e20 everywhere, minimum at s about 2 to 8 |
| general convex minimum over log-concave w | no better than 1e10 below the best binomial (the evaluation constraint nu >= t_l and the tail fix the shape) |
| verdict | the idea fails the bar (radius 1e-12 needs ||A|| Z2 <= 1e12): 85% |
| time | extraction of the 3849 columns in float64 under 15 min; the grid seconds |

## Scored so far (00:35 UTC)
The float64 linearization reproduces 13.8.4 (X:0:19: column 2.985e13 at 0.51, 2.117e14 at 0.54, join move 1.297e15; X:0:12 6.2e11; Q:0:123 6.3).
Full-matrix run forecast: 3849 columns in float64 in 5 to 20 minutes, memory under 3 GB.

## Forecast of the curvature scan (written 01:08 UTC, before its results)
| quantity | forecast |
|---|---|
| D2 entries (unit impulses, step map T) | largest 1e3 to 1e6; weight independent when a, b are the output's own orders |
| C2 (curvature norm, ||D2T||) at the best weight | 2e5 to 1e7 (the pair (X0, Q27) already 1.8e5 on 12 b) |
| Z2r = ||A D2T|| (A applied to the output) | 1e-4 to 1e-6 of ||A|| C2 (A is large only on orders 12 to 30) |
| best admissible (s, nu), stored centre K 620 | s about 5, nu 0.52: radius estimate 1e-14 |
| same with the centre at K 1000 | s about 9, nu 0.51: radius estimate 1e-12 to 1e-11 |
| log-concave optimum of Z2r | 3 to 30 times below the best binomial |
| bar (radius >= 1e-12 worth a certificate) | not met with certainty: 55% "borderline, below", 25% "met", 20% "far below" |

## Score (written 01:58 UTC, after the runs)
| quantity | forecast | measured | |
|---|---|---|---|
| ||A|| at s = 1, nu 0.54 | 1.3e15 | 1.297e15 (A1; 3.84e15 at 0.51) | met |
| ||A|| at s = n/2 = 24, best nu | 1e17 to 1e30 | 9.9e20 at 0.51 (A4 = ||S Y||_w binds), 8.4e22 at 0.54 | met |
| ||A|| at s = n = 48 | 1e40 to 1e60 | 9.1e33 at 0.51, 3.3e36 at 0.54 | wrong (too large) |
| price (1-nu/R)^-s of the point's own series | 10^s | ||y||_w 1.1 to 2.3 up to s 9: no price there; the price is in S Y (x10 per unit of s) | wrong place |
| ||A|| Z2 above 1e20 everywhere | 85% | best binomial 1.1e10 x 1.8e5 = 2e15; the idea does not fail on that bar | wrong |
| minimum of ||A|| over s | s about 2 to 8 | s = 9, nu 0.51 (Kc 1000); 6 to 7 at the stored K 620 | met |
| D2 entries | 1e3 to 1e6 | largest 2e5 (c at order 1) | met |
| C2 | 2e5 to 1e7 | 1.77e5 at every weight (a pair's own order) | met |
| Z2r / (||A|| C2) | 1e-4 to 1e-6 | 1.3e-5 at (9, 0.51) | met |
| best admissible binomial, K 620 | s 5, nu 0.52, 1e-14 | s 6, nu 0.51: 1.3e-13 | close |
| same, centre 1000 | s 9, nu 0.51: 1e-12 to 1e-11 | 5.4e-12 (largest pair), 4.3e-13 (classes) | met |
| log-concave optimum of Z2r | 3 to 30 below binomial | 18 below (1.4e9 vs 2.6e10) from the A-only start; 6% from the binomial start | met |
| bar | 55% borderline below, 25% met, 20% far below | met by the searched weight (5e-11, 3e-12), borderline for the binomial | met-ish |
| float64 vs arb | (not forecast) | 1.5e-7 on the corrected output | |
| time of the D2 scan | 25 min | 55 min (BLAS threads oversubscribed once, a reboot once) | late |
