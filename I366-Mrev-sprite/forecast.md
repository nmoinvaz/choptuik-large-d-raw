# Forecasts (written before the runs)
- nonlin_test.py theta = 0, final N = 0.3 (chain C, exact rates, ln n = 70, mpmath 40 digits): time 3 to 8 min; the finite-amplitude N_end / 0.3 between 0.8 and 2
  (the linear flow is the leading term; the amplitude is a third of the half ball, so the nonlinear part is a few tens of percent).
- b1_ustar_M_rev.py full run (A, B, C, D, 96 x 4 cells): 30 s; G(C) between 25 and 60 (stiff 20.3 plus the loops); ln n1 below L0 for all.
  (Scored below: G(C) = 27.93, run 23 s.)

# Scores (written after the runs)
- nonlin_test.py theta = 0, final 0.3, chain C: forecast time 3 to 8 min, ratio 0.8 to 2. Result: 182 s, ratio 0.9999999. Time right, ratio far inside my range:
  the nonlinear terms of the exact system are 10^-7 at that size, because only the Phi row is large and it is nearly linear in its own variable.
- b1_ustar_M_rev.py: forecast G(C) 25 to 60. Result 27.93 (within), 24 s (forecast 30 s).
- b1_ustar_M_rev_exact.py, chains A, B, C at theta = 0: forecast 3 to 8 min each; result 98 s, 144 s, 174 s (running three at once on 4 processes).
