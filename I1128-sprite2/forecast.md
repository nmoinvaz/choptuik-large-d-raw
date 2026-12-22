# Forecast (written 2026-12-22, before slaving_bound.py has run on any state)

Disclosure: before writing this I had printed q's, p's, m's and c's min and max (not norms of L^-1) at every node of
every state, D 250 to 32000, including D 8000 and 32000 (~/out1128/explore.py). So the forecast below for those two D
is not blind in q's size; it is blind in the norms and the bound ratios, which the script has not computed.

Basis: D 250 to 1000 only for the measured ranges, plus mc_states' table (n-1)||L^-1||_2 = 0.9987..1.0000 at D 68..264.

1. (n-1)||L^-1||_2 at D 8000 and 32000, all nodes and the horizon: 1 - O(q_mean/(n-1)). q <= 0.05 at D 250, q falls as
   about 1/n, so q_mean/(n-1) ~ 1e-6 at D 250 and about 1e-9 at D 8000, 1e-10 at D 32000. Forecast: both print
   as 1.000000 (6 digits) with 1 - value <= 1e-7 at D 8000 and <= 1e-8 at D 32000; none above 1 + 1e-12.
2. The L2 bound 1/(n-1+min q) holds at every node: the measured/bound ratio is in [1 - 1e-6, 1], closest to 1 where
   q's min sits at the same grid point as the weakest Fourier mode (k = 0 for the mean-dominated operator).
3. q_min >= -1e-5 at D <= 519 (seen already), and q_min/(n-1) < 1e-8 in size at every node and D.
4. The weighted-l1 (Neumann with the mean shifted out) bound holds at sigma up to the strip where ||q~||_sigma <
   n-1+qbar, which is far wider than the states' analytic strip: sigma up to the harmonics' own decay (e^{-sigma k}
   against q's top coefficients ~1e-18) is limited by the grid, not by the bound.
5. Time: the script solves ~ (5+1) dense 96x96 matrices per D plus SVDs at 9 states: under 30 s total.

# Scoring (2026-12-22 03:15 UTC, from ~/out1128/final_run.log, the run of 03:02 to 03:13)

1. (n-1)||L^-1||_2 at D 8000: smallest measured 0.999999895831, so 1 - value = 1.04e-7, above the forecast 1e-7 by 4%
   (MISSED), at the horizon, whose q_max is 1.66e-3. I had printed that q_max before the forecast and did not use it; the
   forecast took q_mean/(n-1) as 1e-9. At D 32000: 1 - 0.999999993484 = 6.5e-9, within 1e-8 (met). None above 1 + 1e-12
   at either D (largest measured 0.99999998965 and 0.99999999935) (met).
2. measured/bound in [1 - 1e-6, 1] at D 8000 and 32000: 0.99999998965 and 0.99999999935 (met).
3. q_min >= -1e-5 at D <= 519: met (-4.81e-6 at D 250). q_min/(n-1) below 1e-8 in size at every node and D: MISSED at D 250
   (4.81e-6/247 = 1.9e-8; I had printed it); met from D 300 (9.4e-9) to 32000.
4. l1 bound at wide sigma: the bound's hypothesis holds to sigma 0.5 (max ||q - mean||_0.5 = 0.096 at D 250), but the float64
   measurement is noise-limited at sigma 0.5 (noise e^(sigma M) eps); I did not foresee that. Reported at sigma <= 0.25.
5. Run time under 30 s: MISSED. 9 states took under 11 minutes (03:02 to 03:13) because the continuous-operator solves
   (Radau) and the strip solves were added after the forecast.
