# I1189-win2: the second planted test (`hp/review/rv2_planted.py`) at the window to D 67.767: criteria, written before it ran

Committed before any plant of this test ran at the new window (see this file's commit time in the raw repository). Known at this point: the old run's log (`hp/review/rv2_planted.log`: truth = the README's rational formula, limit 1.6438975180; N1 range -1.81e-10 .. +1.58e-08 about the planted limit, centre +7.83e-09, N2 centre +9.5e-10, all inside, the control outside) and part 1's calibration (o = +2.405e-9, B = 3.0e-9, `planted_dinf_w67.py`, raw `I1189-win2/part1`). Nothing of any rv2 plant at the new window.

**What runs.** `rv2_planted.py` with its window moved from D <= 61.03 to D <= 67.767091 and its 48 fits' upper ends moved from (60.1, 61.03) to (65.0, 67.767091), the pair part 1 used (fixed there before its run, not varied here). Everything else as in the old file: the truth R(D) = the README's rational formula P8/Q2 (stored constants, a0 = 1.6438975180 is the planted limit L); N1 = R + the real residual pattern (real minus the degree-18 1/D fit to the cleaned real rows, now of the cleaned rows to D 67.767091); N2 = R + iid noise per band with the old leave-one-out rms (1e-16 for D 10-27, 1.2e-15 for 27-35.25, 1e-15 for 35.25-45, 1e-17 for 45-60.1, 4e-16 for 60.1-62, seed 7) and, new because the old file gave no noise above D 62, 1e-16 for 62 <= D <= 67.767091 (the real residual rms above 61.03 is 3e-17 to 8e-17); N3 = N1 + 3e-15 on every point above D 60.1; N4 = N1 + 3e-14 above 60.1 (informative, not graded); the control C1 = N1 + 1e-4 (10/D)^{5/2}.

**The old pass rules, unchanged.** PASS if the planted limit L lies inside [min, max] of the 48 limits for N1, N2 and N3, and the control C1 falls outside its range. N4 is reported only.

**The new question, graded separately (S).** Does the quoted value 1.6438937454 +- 3.0e-9 survive this test? S holds if, for N1, N2 and N3, |centre of the 48 limits - o - L| <= B with o = +2.405e-9 and B = 3.0e-9 (part 1's, not recalibrated here). N4 reported.

**Verdicts.** SURVIVES: the old rules pass and S holds. NOT SURVIVE: the old rules pass and S fails for a plant (then the bar that would cover N1-N3 is max |centre - o - L|, reported), or the old rules fail (then the bar is not supported by this test and the window's gain is in doubt).

**Controls.** The old one, C1, must fall outside (else void). New, because S must be able to fail: graded S against B/10 must fail for at least one of N1-N3 (else void); and against L + 2B must fail (else void).

**Not changed:** the old window's output of `rv2_planted.py` (the default of the new option is the old window) and `hp/review/rv2_planted.log`.
