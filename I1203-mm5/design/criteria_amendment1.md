# criteria_amendment1.md: #1203 design study, amendment 1 to criteria.md

Written 2026-12-06 01:17 UTC (clock), before the rerun and before any further run of `design_fit.py run`.

## What happened

Run 1 (`run1_*`, `design_fit_run1.py`, sha256 b34fe3a987ce6620b74b9572d181b7fb26658fef9189cfc57dffa80fb41d4694, 00:57 to 01:14 UTC) ended rc 2.
Control 2 of criteria.md section 6 failed as registered: N9 did not repeat step 4's `planted.json` "to the last digit".
The counts agree in all 16 cells (N1 and N2). The median gamma0 ranges differ in the 3rd to 5th digit, for example T0 c = -0.1 at N1: [-0.1801810, -0.0232026] against step 4's [-0.1801811, -0.0232021].
The registered rule is: rc 2, and the study stops until the cause is known. The study stopped there; the cause is now known.

**Cause (mine).** Run 1 drew 9 + 5 = 14 standard normals per draw from one generator; step 4 draws 9 per draw. Only the first draw of each cell has the same stream.
Checked in a three-line script (not kept: its answer is the one shown here): with 14 per draw the nine's values equal step 4's in draw 1 and differ in draws 2 and 3 (truth 0 at sd 1e-7, truth 2 at sd 1e-5); with 9 per draw from the same seed they are equal bit for bit in all three.
So the fit path (counts agree, the same fit code) is not the cause. The false statement is criteria.md section 3, last paragraph: "N9 at N1 and N2 repeats step 4's draws" and "the nine's draws are the same in every set (they come first in the stream ...)": true for draw 1 only. It also made the nine's draws differ between sets with a different number of added points only through the consumption pattern, which was fixed (14 each), so the nine's draws were still common to all sets of run 1.

## The change

In `cell` of `design_fit.py`, two lines:

* the nine: `rng.standard_normal(9)` a draw from `SeedSequence([20261206, truth index, noise index])`, the same seed and consumption as step 4 (`rng.normal(0, sd, 9)` is `sd * standard_normal(9)`, bit for bit, checked above);
* the candidates: `rng_c.standard_normal(5)` a draw from a second generator, `SeedSequence([20261206, truth index, noise index, 1])`. Each candidate keeps its fixed slot, and a set uses the slots of its own added points.

Nothing else changed: not the sets, windows, laws, noise model and levels, tau, truths, pass rule, controls or exit codes.
Both streams are common to every set, so the nine's and each candidate's noise are the same wherever they appear; and N9 now repeats step 4's stream.

| | sha256 |
|---|---|
| `design_fit.py` of criteria.md (run 1), kept as `design_fit_run1.py` | b34fe3a987ce6620b74b9572d181b7fb26658fef9189cfc57dffa80fb41d4694 |
| `design_fit.py` of this amendment (the rerun, run 2) | f0850ce04d193b1f2b983c664c2bb075c3b599f898880796c2ff6543f7e2d392 |

## What was seen before this file

I read run 1's whole output. Its pass and fail pattern (`run1_design.txt`): no set passes P1 and P2 at N1; T0 c = -0.1 is called NEGATIVE in 100 of 100 draws in N9, A1, A2 and OPEN in B1, B2, A3, A4, B3, B4, A5; T0 c = -0.25 is called NEGATIVE (wrong) in 100 of 100 in B3, B4, A5; SEC fails in every set.
Run 2 changes the random draws (the stream, not the truths or the noise sizes), so it can move a count by a few draws. It cannot be a fresh test of those calls, because the calls are driven by the windows' bias and not by the noise (all 100 draws agree). I state the run 1 pattern here so that a reader can see it was known when run 2 was launched.

## Which run is scored

Run 1 failed its own control, so it is not scored. **Run 2 is scored**, under criteria.md unchanged except for the stream. Both runs are reported in the README, side by side, with the same counts, and any set whose call differs between them is named.

## Controls (must fire)

Control 2 (N9 equals step 4, counts and median gamma0 ranges to 1e-12) is rerun with the amended code and must now pass. If it fails again, the study stops again and the cause goes in the README.
The other controls of criteria.md section 6 are unchanged and are run on the rerun's code.

## Clock note

criteria.md's header says "Written 2026-12-06 00:58 UTC"; its push was at 00:57 by the clock, so the stamp is one minute ahead of the push. It stands as written.
