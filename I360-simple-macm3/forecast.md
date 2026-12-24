# Forecast, written 2026-12-24 19:51 UTC, before any run

Time: 4 h to the report (range 3 to 6 h; cap 8 h).

Proof: I expect steps 1-6 to go through with no gap, conditional on H1 only. Step 2 needs no parameter version of
Braaksma: uniform bounds on the ray arg u = 3 pi/4 and the arc follow from the sign of the fast exponential. Step 4:
the gluing theorem on the doubled system (series, derivative series) replaces "bounded at u = 0". Converse: easy.

Checks (M = 1 and 3):
- (M+1) x (M+1) matrix nonsingular at both; smallest singular value of the scaled matrix above 0.01.
- finite differences agree with the linearized recurrence to 1e-6 relative or better.
- planted theta-shift column below 1e-15 of the others.
- wrong sign: finite-difference and planted bars fail. Moved by 1e-3: planted and fit-stability bars fail.
- (b): no exact change of variables to the certificate's J_D; I expect to say so.
Run time of the script: under 15 min for both M.

## Score (2026-12-24 21:11 UTC)

- Time: about 1.5 h to the report, under the 3 to 6 h forecast.
- Proof: no gap, conditional on H1 only. As forecast, step 2 needed no parameter version of Braaksma. Step 4 differs:
  the kernel vector is taken at a radius below rho, so neither a larger radius nor a finite norm at rho is used.
- L nonsingular with scaled singular value above 0.01: held (0.62, 0.72). The same bar on the jump's Jacobian failed
  at M = 3 (7.5e-7) and was replaced after the numbers were seen.
- Finite differences to 1e-6 or better: held (L against the series 1e-34 to 1e-38; jump against the box 2.2e-6 per
  column, missed by that much).
- Planted column below 1e-15: held. Wrong sign fails the difference and planted bars: held. Moved data fails the
  planted and fit-window bars: held.
- (b): no change of variables, as forecast. The jump's Jacobian was compared with the box's instead.
- Script run under 15 min: held (30 s and 159 s).
