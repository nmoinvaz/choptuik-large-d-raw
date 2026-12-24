# Forecast (written 2026-12-24 ~19:50 UTC, before any run)

Part 1 reruns (M = 1,3,5,7,9,11,13, J 60, Jc 130, M2 = M):
- each closes, Z within 0.002 of the table (0.390 0.547 0.616 0.685 0.724 0.746 0.759), Delta equal to 1e-15 of the table
  (the table's digits past 1e-16 are float64 noise, so only the Delta ranges are comparable), 1-3 min each, < 1 GB.
- controls: --mutate=beyond at M=11 -> DOES NOT CLOSE (exit 1), Z ~ 2.08 or more; shift at 7 exit 1; inverse at 7 exit 1.
- Part 1 review: expect the subspace argument to be right; the uniqueness is only in the subspace (the whole-ball statement
  needs one more line: F_M maps the whole space into the subspace, so a zero Y = A Phi_M(Y) lies in it; the contraction
  of G_M on the whole ball is not tested by columns above M). Expect "badly explained" for the commands (M <= 7) and for
  the "same zero" in the Theorem A comparison (unit of 1.64389375 is 8 digits: the stated enclosures of omega/omega_inf
  are only meaningful to ~3e-9 relative).
Part 2: expect identical numbers in (a), (b), (c) except the hash line and times; maybe differences in 'errors' printed.
Part 3: the fault copies pass today because the printed numbers change but no test sees them; the actual columns of
  1 - X'F' will lie below the bound with a ratio of 0.01-0.5; W/G/Norms checks by direct sums catch the 4 of 7
  (State W, G, Norms propagator, G-bound); 'high' and 'wide' with slack >= 10x will not be caught unless M2 is chosen
  so that wide is computed (M2 = M+2 style) - some may be uncatchable (E not projected only grows the remainder).
Total time: 5-6 h of the 7 h cap.

# Scored (2026-12-24 21:35 UTC)
- Reruns M = 1..13: right. All close; Z equal to the 4 printed digits; Δ equal to 20 digits (forecast 1e-15); 15 s to 150 s each. Memory not measured (the runs had ulimit -v 3 GB, none failed).
- Controls: right for `beyond` (Z 2.0801 at j 15, mu 13 with M2 = 25), `shift` (exit 1), `inverse` (exit 1). Not forecast: `beyond` with M2 = M crashes (empty min).
- Part 1: the uniqueness gap I expected is closed by "every zero lies in the subspace": right in substance (one sentence missing). Wrong: I expected the unit of Theorem A to be badly explained; it is right (the solvers' constant), what is thin is the M = 3 box and "same zero" by omega alone; all 20 coordinates agree.
- Part 2: wrong: I forecast identical numbers; they differ (Newton's last digits, `wide` by `land`, `high` by 1e-5, finite-D errors), each explained.
- Part 3: partly right. Forecast: W/G/Norms caught (4 of 7), high and wide with slack >= 10 not caught. Actual: all seven caught (Norms by the formula, not by a value: the propagator is not needed below x = 90), `wide` slack 2.6e6, `high` 1.7.
- Time: forecast 5 to 6 h; used about 2 h of the 7 h cap.
