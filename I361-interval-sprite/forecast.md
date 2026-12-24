# Forecasts (written before the runs; scored below)

## F1: finite-difference point runs (fd-1e-3, fd1e-3, fd3e-4: steps a b c d, n1 = 201), started 20:3x UTC
- Wall time each: 15 to 20 min (a 40 s, b 12 min as the stored run, c to nu = 201 about 3 min, d 1 min).
- Result: x_99 moves as omega^(~5 x 99) (Crude's C2 at nu = 51 moved 1.029 per r = 1e-4: ~5.7 nu); T's level (C) follows x_99; the
  gate G(101) (stored 9.65026, needs 9.65) loses more than its 2.6e-4 of room at r = 1e-3 (drops by more than 0.01).
- direct worst X/T (0.47483 at nu = 137) moves by less than 2% at r = 1e-3 because T is held fixed.

## F1 scored (2026-12-23 20:45 UTC)
- Time: a 35 s (predicted 40 s, ok), b 520 s (predicted 12 min: faster), c to nu = 201 172 s (3 min: ok), d 1 s. Each run 727 s in all.
- x_99 slope: d ln x99/d ln omega = -102.6 (predicted +5 x 99: WRONG in sign and size). Crude's sup: +144.0 at nu = 101, +500.4 at 351 (1.43 nu, not 5.7 nu).
- Gate at the natural template (kappa0 = mu w^2/4, C = x99(w)): 9.60071, 9.66510, 9.69969 at s = -1e-3, +3e-4, +1e-3 (base 9.65026): drops by 0.0495 at -1e-3 (predicted
  "more than 0.01": ok) but rises at +1e-3 (sign not predicted).
- Direct worst X/T: 0.47438, 0.47496, 0.47527 at s = -1e-3, 3e-4, 1e-3 (base 0.47483): slope +0.94, inside "under 2%".

## F2: scouting pieces P1 = [-3e-5, 3e-5] and P2 = [-7.8e-4, 7.8e-4] (steps a b c d e f, n1 = 551, ngrid = 10), start 20:47 UTC, 4 processes busy
- Wall time each: 75 to 100 min (a 1, b 9, c 30, d 1, e 30, f 1), so they end near 22:15 UTC.
- P1 closes every step (one piece is enough at r_1 = 3e-5). Gate >= 9.65 (kappa0 at the upper end makes the gate rise with r).
- P2 (one piece of relative width 1.56e-3): the direct range closes (worst < 0.6), Lemma Z family closes with worst (B0+B1+B2)/D' between 0.6 and 0.95, kernel bound < 0.5.
  If P2 fails, it fails first in step e (B1/D' from the ball-wide kernels).

## F2 correction (21:29 UTC)
P1 and P2 did not start at 20:47 (a zsh word-splitting slip in the launch loop; the output file was named ".out"). They start at 21:29 UTC; F2's times shift
by 42 min (end near 23:00 UTC). The prediction itself is unchanged.

## F2 scored (22:45 UTC)
- P1 and P2 closed every step as single pieces (r_1 = 3e-5, r_2 = 7.8e-4). Time: c 26 min (4 procs, loaded; r0 took 66 min at the start), e 22 min (family), whole piece 49 min.
- Predicted for P2: direct < 0.6 (got 0.47596 ok), family 0.6 to 0.95 (got 0.5878: below my range), kernel < 0.5 (0.2932 ok); "fails first in e" did not happen.
- Not predicted: step a's own criterion was wrong (Crude over x_h K^nu/nu^2 passes 1 for r > 0), the kernel gate's midpoint quotient, the tk_envelope assertion: three ball-specific
  defects found by the first piece runs, none by the point runs.

## F3: Q2a, Q2b (r_2 as two half pieces, abcdefu), P5 (r = 1.5e-3) and P6 (r = 2e-3) (abduf), start 22:45 UTC
- Q2a/Q2b end near 23:35 UTC (about 50 min). Both close, with every worst ratio at or below P2's (smaller balls): direct <= 0.4760, family <= 0.5878, gate >= 9.6537.
- P5, P6 end near 23:05 UTC. The gate falls below 9.65 for one of them (P4 at 3e-3 gave 8.60); P5 (1.5e-3) still closes the gate, P6 (2e-3) does not.

## F3 scored (2026-12-24 00:15 UTC)
- Q2a/Q2b ended 23:40 (predicted 23:35). Direct 0.47522, 0.47557 (<= P2's 0.47596: ok), family 0.5771, 0.5750 (<= 0.5878: ok), kernel 0.2924, 0.2914 (ok).
- Gate: predicted >= 9.6537 for both halves. Q2b 9.6713 ok, Q2a 9.6328 WRONG (fails 9.65): kappa0 at the half's own upper end is lower than the full piece's.
  Q2c (the lower half with the full piece's kappa0, not forecast) 9.7567.
- P5 (1.5e-3): predicted the gate still closes; it does not (9.489). P6 (2e-3): predicted fail, 9.254 fails. P4 (3e-3) 8.599.
- Lesson: the gate depends on the template's kappa0 and on how much a wide ball over-states Crude's level (x1.4 at nu = 101, r_2), not on the true drift alone.
