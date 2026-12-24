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
