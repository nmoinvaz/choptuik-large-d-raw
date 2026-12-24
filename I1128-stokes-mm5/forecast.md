# 1128d forecast (written 2026-12-23 23:12 UTC, before any stokes_mp run)

## Step 1: digits lost in the slow row at radius xi1

Two factors, from the exponents (w = 2 pi/1.64389375 = 3.822; slow and fastest |Im lambda|
3.888 and 11.279 at M = 3, 3.819 and 18.731 at M = 5):

- y+ - y- is exponentially smaller than y+: log10 e^{1/(2 xi1^2)};
- the Stokes constants of the fastest pair are larger than the slow pair's by about
  e^{pi (Im_fast - Im_slow)/2}: log10 gives 5.0 (M = 3) and 10.2 (M = 5).

| xi1  | background | M = 3 total | M = 5 total |
|------|------------|-------------|-------------|
| 0.20 | 5.4        | 10.4        | 15.6        |
| 0.25 | 3.5        | 8.5         | 13.7        |
| 0.30 | 2.4        | 7.4         | 12.6        |

Double precision holds 16 digits and the finite differences of join2_weak (h = 1e-7, rtol 1e-13)
keep about 6 of them in DJ, so this predicts an error of order 1 at M = 5 and about 1e-3 or worse
at M = 3, xi1 0.2, as observed.

Working precision for 12 good digits: 12 + 16 = 28 digits, so a Taylor tolerance of 1e-30 or less
and arithmetic of 100 bits or more. Plan: 256 bits, tolerance 1e-36.

## Step 1: run time of one evaluation (pilot, load about 28)

certify_M.numerics_point at the stored zero, tolerance 1e-32, order 30, path to xi1 = 0.3:
M = 3 34.5 s (193 steps), M = 5 116 s (307 steps).

Forecast for D_k at one radius, with M(xi1) on the real axis: M = 3 1 to 2 min, M = 5 3 to 6 min.
All radii, a Newton step and the two controls: M = 3 under 15 min, M = 5 under 45 min.

## Step 2 forecast of the result

D_k at xi1 0.2, 0.25 and 0.3 agrees in row direction to better than 1e-15 at both M (limit 1e-10).
The M = 3 slow rows agree with join2_weak at xi1 0.2 within 3e-3. Both controls fail.

## Steps 3 and 4 (written 2026-12-23 23:21 UTC, before the planted and the real comparison)

Points: the theorem set's blocks in out-1128s/s with split (gap) 10 or more: M = 3 D 30 to 500, M = 5 D 50 to 500.

Windows, from the phases alone (pilot/phases.log): for each pair of modes and each upper point, the nearest
lower point where (Im lambda_i - Im lambda_j) ln(n2/n1) stays 0.5 rad or more from 0 mod 2 pi for both of the
pair's modes against every other mode. Every pair has windows up to D 500 at both M, so no D has to be added.

Two estimators of a row from S:
- per window, the left eigenvectors of Y(n1)^-1 Y(n2) (section 17's). Their error is of order 1/n, so they cannot
  reach 1e-3 at these D, on planted or real data;
- from all points at once, without D_k: the p for which n^lambda p Y(n) is closest to a + c/n + d/n^2; the row is a.
  Main choice D >= 80; the spread over D >= 50, 80, 120 and 2, 3, 4 terms is a range over fit choices.

"Come back within 1e-3" is read on the second estimator. A pair passes if its fitted row is within 3e-3 (sine) of
D_k's row, and its window sines x n over the last four windows stay within a factor 2 with the last sine under 0.05.

Forecast, planted: with (1 + R/n) the fit is exact by construction (sine under 1e-20), so a second planted case with
terms in 1/n^2 and 1/n^3 is the real test: fitted slow row under 1e-3. Window sines x n about 3.

Forecast, real: the slow pair passes at M = 3 (sine x n about 8). The second pair at M = 3 fails, as in section 17.
At M = 5 the slow pair passes with a larger sine x n, and the two faster pairs fail.

## Step 2 miss and pilot p6 (written 2026-12-24 00:14 UTC)

Score of step 2's forecast: miss at M = 5. The slow rows differ by 1.3e-9 (xi1 0.25) and 2.5e-7 (0.3) from
xi1 0.2, against the forecast of under 1e-15. M = 3 passed (largest 6.6e-15).

Hypothesis: M(xi1)'s background is integrated forward from the series of y* at xi0 = 0.063 with 60 terms, and the
truncation error grows there like the fast solutions, about e^120. It predicts: with 90 terms, or from xi0 = 0.08,
the sines between radii fall by many orders, and with 60 terms at 0.063 they come back as 1.3e-9 and 2.5e-7.
Forecast: 90 terms or xi0 0.08 give under 1e-12. Time: 30 min loaded, not counting the guard's pauses (state T).

## Step 4, first real M = 3 run and the change of estimator (written 2026-12-24 00:45 UTC)

Score: the all-point fit with a constant p misses on real data (slow row sine 1.6e-1 at D >= 80, relative residual
1.1e-1; planted 1e-4, residual 2e-5). The forecast said the slow pair passes at M = 3: miss. The window sines
reproduce section 17 (0.0184 at D 400 -> 500, sine x n 7.0 to 9.4 outside the aliased window D 120 -> 300).

Reading: a residual of 0.1 means the fit's model is wrong. It has no correction of the outer factor on the left,
W (1 + L/n), which makes oscillating terms n^(lambda_i - lambda_j) / n. The planted forms had none.
New estimator: every mode at once, Y(n) = sum_j n^-lambda_j (F_j0 + F_j1 / n + ...), general matrices F; the row
of mode j is F_j0's, which must have rank one. It uses no D_k.

Forecast, before running it: on a planted S with a left correction, the constant-p fit misses (over 3e-3) and the
new fit gets the slow row within 3e-3 with two terms per mode. On the real M = 3 blocks the new fit's slow row is
within 1e-2 of D_k's row; no forecast for the second pair.

## Step 4, the faster rows modulo the slower ones (written 2026-12-24 00:50 UTC, after seeing the real M = 3 and 5 data)

Seen: the three pairs' parts of Y have sizes (its singular values) about 1, 1e-4, 1e-8, the slow one largest.  A 1/n
correction of the outer factor in the field basis then puts the slow row into a faster one with weight 1e4 (1e8) c / n,
and a faster row into a slow one with a small weight.  So a faster transfer row is only good modulo the slower rows.
Measure: the sine between the parts of the two rows orthogonal to D_k's slower pairs.  A pilot (pilot/p12.py) already
gave 2.4e-3 for the second pair at D 400 -> 500, M = 3, and 3.1e-2 at M = 5; this measure is post hoc.

Forecast of the planted run with that hierarchy (--h=1e-4 --left=1 --second=1), run now: at both M the slow row's
windows pass as before; the faster pairs' own rows stay at sine over 0.5 at every D; modulo the slower ones they fall
like 1/n (sine x n of the last 4 windows within a factor 2) to under 1e-2.  Control: with D_k at the second zero the
modulo sines of the planted and real runs stay over 0.1.

Score (00:50 UTC, planted_m3_h.log, planted_m5_h.log): miss.  With left = 1 the correction is not small
(M = 5 exponents of -49 at low D): the slow windows do not fall like 1/n (sine x n 12 to 95 at M = 3), the second pair's
modulo sine is 0.17 at M = 3 (forecast under 1e-2) and 0.029 at M = 5 (1/n, as forecast), the third's stays 0.71.
Second planted run, left = 0.1 (a tenth of the correction).  Forecast: slow windows like 1/n at M = 3 and 5; second
modulo like 1/n under 1e-2 at both; third pair at M = 5 still not.

## Radius pilot p6, M = 5 (scored 01:00 UTC, p6_m5.stdout)

Largest sine against xi1 0.2 (slow pair, at 0.3) and the series' residual: xi0 0.063 with 90 terms 3.4e-7, 1.7e-41;
xi0 0.08 with 90 terms 2.1e-25, 1.1e-23; with 60 terms 3.4e-18, 6.8e-23.  So the start xi0 sets the miss (the forward
background's error), not the term count.  At 0.08 the residual is over its 1e-25 limit.  Choice: xi0 = 0.075, 90 terms,
both limits unchanged.  Forecast: sines under 1e-15 and residual under 1e-25 at M = 3 and 5 and at both second zeros;
rows 3 5 takes about 65 min at the present load (near 60).

## The two hung runs and their reruns (06:01 UTC)

rows 5 --at=second and rows 3 5 --mutate=coupling ran from 01:00 to 05:59 UTC without ending; my wait was blocked on
them and I did not read their logs.  numerics_run steps with no step limit, so a path that blows up never returns.
Coupling: at xi1 0.2 max |J| was 36, not a zero, and the run went on to 0.25.  Second zero at M = 5: the stored 9
digits (inference: large Stokes constants make J large at xi1 0.2; no log of the steps).  Now: every run under gtimeout,
a max |J| < 1e-20 check, and the second zero's Newton starts at xi1 0.12.
Forecasts.  rows 3 --mutate=coupling: exit 1 at the first DJ, under 10 min (cap 30).  rows 3 --mutate=second: exit 1,
under 5 min (cap 30).  rows 3 5 --at=second: exit 0 in about 20 min (cap 45).

## Rerun of section 18's commands from commit 56134e84 (06:28 UTC)

Forecast: stokes_mp.csv comes out byte for byte as committed; planted runs exit 0, the planted controls and every
compare on the join's S exit 1, double 0 and its control 1, rows 0 at both zeros, both rows controls 1.  About 50 min.

Scores (06:53 UTC).
Hierarchy, left = 0.1 (hier_m{3,5}_left01_h.stdout): miss.  The slow windows are not like 1/n (sine x n 3 to 69 at M = 3,
125 to 236 at M = 5); the second modulo is 1.7e-2 and 2.7e-2, not under 1e-2; the third is not like 1/n, as forecast.
Its control (second zero under the hierarchy) was not run.
Reruns of 06:01: coupling exit 1 at the first DJ, 10.5 min (10 forecast); second exit 1, 3 min; rows at the second zero
exit 0, 26 min (20 forecast).
Rerun of section 18's commands: 24 min (50 forecast).  stokes_mp.csv byte for byte, all 20 JSON files byte for byte
equal to the first runs'; exit codes as forecast.  The --left=1 runs exit 1, as before; the forecast did not name them.
rows 3 --mutate=series (added 06:29): exit 1, residual 1.7e-8 against 1e-25.  The radii still agree to 1.4e-31: the
radius check does not test the fast solutions' start values.
