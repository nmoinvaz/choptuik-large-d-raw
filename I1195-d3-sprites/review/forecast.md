# Forecast (written after reading only notes/LOW_D_AT_3.md, 2026-12-25, clock first read at 06:09 UTC after the runs; before any computation)

Weakest link: "regular centre => W = 0 => no root continuing the branch". The W row at eps = 0 is
xi W' = -W - xi W (s3 - s2)/(2 mu): linear homogeneous, so its solutions are W = A/xi * exp(...).
Regularity kills A, but the computed branch has W(1) in 0.17-0.50, not 0, so ITS limit (if any) is NOT a
regular solution. The argument then excludes only regular roots; it does not exclude a singular limit
(W ~ A/xi, with the centre layer of the note's own max|d3| ~ eps^-0.38). "No root" would be correct for
"regular, bounded fields" and not for "the limit of the branch". Second weakest: step 5 scalings (Delta -> inf,
layer at the centre) are not covered by section 1 at all.

Expected: the cone and homogeneity links hold (symbolically); the centre link holds only with hypotheses
(regular = bounded W, mu > 0, s2, s3 integrable); the verdict sentence must be narrowed to regular roots.

What would refute the note: (a) a W row at eps = 0 that is not homogeneous (a term without W) -> then W = 0
is not forced; (b) the cone condition not reading W^2 + c = 0 at eps = 0 (a W-linear term surviving);
(c) a singular centre solution W ~ A/xi that satisfies the other rows (R2..R4) with finite energy; (d) c
trending to 0 along the walk, or the turning-point windows refuted by newer solves (higher eps_s window
refuted if Delta keeps rising smoothly below eps 0.0025, i.e. D-3 < 6.9e-6).

## Added before running the windows test (2026-12-25, before the numbers run)
Hand derivation so far (before the script): the eps = 0 W row integrates to xi W = A(t) H, H = mu + Q xi^2
(s2 - s3 = 2 mu H_x/H from the definitions), so regular centre (H(0) = mu) gives A = 0; a singular W ~ a/xi is the
homogeneous solution, and the leading balance of all rows with W, s_i ~ 1/xi gives a^2 = 8 mu^2, s2 = s3 = -2 mu.
Expect the script to confirm this. Expect: sec. 1 holds for regular roots; fails as a statement about the branch's limit.
Windows test, criteria fixed now: a window (emin, emax of the note's fold fit, resolved rows) is refuted by the new
solves if (i) its best turning point e_s is >= the smallest new solved eps (0.002559), or (ii) its prediction misses
any of the 9 new Delta by more than max(10 x its rms, 1e-5). Forecast: windows giving e_s 0.0027-0.0032 are refuted
by (i); only windows giving e_s <= 0.0025 may survive, and their prediction at the new rows will miss by > 1e-5.
c trend forecast: c_max is not monotone; c_min falls; neither points at 0 in the resolved rows.

## Scored (06:16 UTC)
- Weakest link: right (the step from "regular centre" to "the branch's limit"). Nothing refuted the homogeneity or the cone.
- Hand derivation (xi W = A H, singular balance a^2 = 8 mu^2): confirmed by the script on the first run.
- Windows: windows with e_s 0.0027-0.0032 refuted by criterion (i): right (9 of 12). Windows with e_s <= 0.0025 missed by
  > 1e-5: right (three, by 1e-3 to 1e-2). Not forecast: the window 0.0060-0.0130 (e_s 0.00223) misses by 0.12.
- c: c_max not monotone, c_min falls: right. Not forecast: W/xi at xi = 0.02 is 0.32-0.35 (the regular form), so the outer
  1/xi form is not visible at all.
- Not forecast: the agreement of the 192-point solves with the walk's "unresolved" M = 128 rows to 3e-10.
