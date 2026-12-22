# forecast (written before any run of route3_abs.py), 2026-12-22

1. r_max (item 2): reading (★) as S_nu <= Lambda e^{0.736 nu} |f_nu|, with the whole Darboux sum bounded per unit input by the one-step
   certified constants (growth 0 in nu), r_max = 0.0925 e^{0.736} = 0.193 per unit nu. A polynomial factor in m does not move it for r < r_max.
2. Lossy recursion, nu = 15 .. 99 from the tables at m <= 13: per-unit rate of the bound on |f_nu|: 0.20 to 0.35 (above r_max), because
   sum |E_{nu-m}| X_m with the peaks X_m, whose measured rate is 0.23 per unit and falling. The peak X (t-unit) recursion fails first,
   not the f recursion. The bound is >= the tables at nu = 9..17 (no violation), ratio bound/truth 10 to 10^6, growing.
3. Side question (item 6): ratios f_nu/f_{nu-2} fit a simple pole plus a convergent correction; a branch point of exponent 1/2 or -1/2 is
   rejected on planted series of the same length (K = 17), a pole read back with error below 1e-6.
4. Run time: the recursion to nu = 99 in float64, under 2 minutes.

# scored at the end (2026-12-22)

1. r_max: hit. 0.19317 per unit (forecast 0.193).
2. Lossy rate: MISS. Forecast 0.20 to 0.35 per unit for f; it is superexponential (per-unit rate 2.4 at nu = 19, 5.0 at nu = 99). The peak recursion failed
   first (X_15 = 338 against 1.9e-8), as forecast; the f recursion failed one step later (phi_17 = 11). Bound >= tables everywhere: hit. Ratio bound/table: forecast
   10 to 1e6, measured 1e3 (nu = 7) to 6.5e10 (nu = 17): miss in size. Not forecast at all: B8s's gain 0.25 per step, the loop gain (nu - 3)/8, the M2 loop with the tables' own envelopes.
3. Pole: partial hit. Read as a pole (fitted exponent 0.0009, planted +-0.05 read as branches). Missed: the successive ratios of the differences rise (0.19 to 0.42), so one extra geometric correction does not fit.
4. Run time: hit. 4 s per forecast (forecast under 2 minutes).
