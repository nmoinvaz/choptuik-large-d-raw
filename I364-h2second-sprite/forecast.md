# Forecast, written before the first run of j1_h2_second.py (2026-12-23 16:55 UTC)

Targets 0.0045, 0.006, 0.0072, 0.0081, 0.00855. My path starts on the ray at |z| = r_n (H8(ii) data), not at B5(1)'s
super-solution at z0, and its gains are path-local (not sector sups). The forcing R_Phi is a bound from the exact
epsilon-derivative, so it is above the sampled one.

E_vol (ln of the homogeneous growth, start x = 1 at z0): 12.5, 14.5, 17.0, 19.0, 19.2 (each +-1.5 around the
sampled 12.58, 14.37, 16.88, 18.67, 18.85 of J1_M3; path-local gains lower it, a steeper c raises it).
Sum of x_Phi at the target, per unit eps: 1e7, 6e7, 8e8, 5e9, 6e9, each within a factor 10 either way
(sampled 1.7e7, 1.0e8, 1.3e9, 7.7e9, 9.2e9; a start of H8(ii) data marched from r_n is lower than B5's 5.2e4 at z0).
H2 closes at ln n = 82 with 3 to 5 targets at pad 1e-12 (J1_M3 says 4); pass bar is at most 6.
Time: gains on cells 15 to 40 min per target on one core.
