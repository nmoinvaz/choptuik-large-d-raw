# Forecast (written 2026-12-23 02:3x UTC, before steps 2 and 3)

Step 2 (my own series in arb at the centre p-hat of A_M.md 6.2, K up to 7, ln n = 15):
- exponents at x = 1 above (n-1)/2: 3.24 +- 11.28i and 3.22 +- 3.89i, to 3 digits (section 16 value). 80%.
- c_5(0)_1 = 7.46e5 to 3 digits. 75% (a convention slip in F's harmonic 3 would break it; then I will say so).
- r4 (sum of |coefficients| of rho_4 at e^5): about 4.7e5. 55% (its definition is the unknown).
- N_L at ln n = 15: 1.5e6 (they quote 1.53e6); eta_L about 6 +- 1. 60%.
- Own closure: I do not expect to rebuild the 40x40 bootstrap in 3 h. I will do a crude closure of the
  c-band only, and a check that the true remainder lies inside the claimed bands. Smallest ln n of a full
  closure of my own: not obtained (forecast: not done).

Step 3 (truth by linearised stiff integration of R = Z - Z^K on [x0, 1-eta], 5x5 gauge solve for d):
- |d| n^5 = c_5 (1 + O(1e-5)) = 7.5e5, ratio to d0 = 2.43e7: 0.031 at ln n = 15 and 20. 80% within 0.02-0.05.
- The leading-term mutation (drop the n^-5 term's leading coefficient c_5(0)) must fail: it should leave
  a ratio of order c_6/(n c_5) ~ 1e-5, so the comparison with c_5 fails by a factor 1e5.
- Run time: series 1 min; integration 5 to 20 min per ln n. Total of both: < 1 h.
