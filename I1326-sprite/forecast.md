# Forecast #1326, written 2026-12-22 20:46 UTC, before any count at the second zero

Counts below are zeros of det S in -0.5 < Re lam < 8 (xi1 0.2) and 11.5 (xi1 0.17), |Im lam| < 1.4-1.9 omega, as for
the known zero. "Growing" = Re lam > 0, not counting the exact rate lam = 1 (gauge) nor lam = 0.

Known zero (control, from the stored table): odd 3 (0, 1, lam* 2.0068 at M = 3), even 0.

Second zero, M = 3, forecast:
- odd class: 4 zeros: 0, 1 and TWO real rates with Re > 0, one near lam 2.5-3.5 and one in (1, 2).
  Reason: a solution one rung up the ladder (Delta 1.509 vs 1.652) is expected to have one more unstable mode; they
  are real because S is a real map of real profiles at real lam and the lowest rungs of such ladders are real.
- even class: 0 zeros (the known solution's class has none at M = 3 and 5; M = 1's decaying pair is truncation).
- So 2 growing modes (confidence ~50%); 1 growing (as a critical solution) ~25%; 3 or complex pair ~25%.
M = 5: the same counts, the rates within ~0.1 of M = 3's (the known zero moved 0.007 from M = 3 to 5).
Rounding floor: the M = 5 jets are noisier at A = 3.66 (weights e^{pi nu w/2} larger); I expect the planted pair and
reflection checks to pass at M = 3 and the M = 5 exact-rate check (|det Sch| at lam = 0) to be NOT passed (> 1e-4).
Time: M = 3 count about 4 min per box per class on 2 procs (known zero: not stored), M = 5 about 3x that.

## Score (2026-12-22, after the M = 3 counts)
- Odd class: forecast 4 zeros (0, 1, two real growing); got 5 (0, 1, one real 1.978, a complex pair 2.438 +- 1.175i).
  Growing modes: forecast 2 (50%); got 3 (one real and a pair; I gave "3 or complex pair" 25%). Miss on the shape.
- Even class: forecast 0, got 0.
- M = 5: forecast checks would fail the exact-rate bar. They did (1.2 and 0.08 of the size between rates, bar 1e-4), and
  also S against sch_lam (2e-2 against 1e-4). Right.
- Time: M = 3 counts took 13-15 min each on 2 procs under load 18 (forecast 4 min); wrong by 3x. M = 5 not run.
- Mistake in the run, not in the forecast: the first count (7 zeros) used a 9-digit x from hier.py's log. The exact rates
  were not zeros there (0.96 and 0.09 of the size between them), which `check` showed; a polish with
  first_order_hier.py --zero-only fixed it (exact rates then 9e-7 and 2e-7).
