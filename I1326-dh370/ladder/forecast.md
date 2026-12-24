# Forecast, written 2026-12-23 15:27 UTC before any run (script: forecast_calc.py)

## t5's guess
Fifth zero near A = 5.44, w = 1.345 (A^2 grows by 6.06, 5.55, 5.35; w by 0.098, 0.088, 0.081).

## Mine, from the M = 5 and M = 7 rows of the known, second, third (Z1) and fourth (Z2) zeros
Method: extrapolate A^2 and w with four rules (constant last difference, geometric differences, linear differences, a
difference ratio that keeps rising), and a second route: the M = 5 forecast plus the extrapolated shift M 5 to 7.
The range is the spread over those rules, not a bound.

| | A | A^2 | w/w_inf |
|---|---|---|---|
| M = 5 | 5.449 to 5.466 (centre 5.455) | 29.69 to 29.88 | 1.360 to 1.367 |
| M = 7, direct | 5.433 to 5.451 | 29.52 to 29.71 | 1.342 to 1.348 |
| M = 7, M 5 forecast + shift | 5.442 | 29.62 | 1.344 |
| M = 7, my call | 5.44 +- 0.02 | 29.6 +- 0.2 | 1.344 +- 0.006 |

Delta* = 2 pi/(omega) with 1.6438937454/w: 1.2234 +- 0.0025 at M = 7 (the w range 1.338 to 1.350).
Also: M 3 -> 5 -> 7 moves of the fifth should be larger than the fourth's (0.136, 0.017), the rule's ratios |F7/F5| near
0.11 to 0.12 (0.096, 0.106 for Z1, Z2), so the rule is expected to hold but with less margin.

## Search box (step 3)
A 5.10 to 5.80 (0.7 wide) and w 1.22 to 1.48 (0.26 wide) at M = 5, centred on the M = 5 forecast, wider than the bar
(0.6 and 0.25).

## The ladder fits (written 2026-12-23 before any fit, with the first four zeros known and the fifth not)

Quantities: x_k = A_k², w_k and Delta_k = 1.6438937454 / w_k, all at M = 7, k = 0 (known) to the last zero.
Models (fixed now, none added after the data): P2 and P3 (polynomial of degree 2 and 3 in k), LN
(a + b k + c ln(k + 1)). Each is fitted by la.polyfit or la.lstsq to the other zeros.
Scores: the leave-one-out error of every zero and the forecast of the last zero from the others, each in units of the
mean spacing of that quantity. A model counts as a law of the ladder when its largest score is at most 1e-2 spacings
at n >= 5 and its forecast of the last zero is inside the zero's own range (M 5 to M 7 shift, 1e-2). The ± quoted
is that spread over models, not a bound.
Power control: `--mutate=point` moves one zero by 1e-3 in x and w. The left-out score must pass at the real data and fail
at the mutated data, else the test is too blunt for 1e-3 and the report says so.
grid1 started 17:15:30: 48 points A 5.10-5.80/0.1, w 1.22-1.47/0.05, 4 procs, 160-bit M5; expected 25 min per point -> ~5 h

Score (2026-12-23 18:35 UTC): grid1 at 160 bit took 38-70 min per point under load 10-14 (5 evaluations of ~300 s, 9 for points
0.15 from the seed), so 48 points would have needed ~10 h. Test at the path point (5.046924, 1.297563): 128 bit, order 18, tol
1e-24 gave r1 equal to the 160-bit run's at every evaluation to the 7 digits printed (cheap/c1.log vs path/pts/p5.046924*)
and 142 s per evaluation against 295 s. grid2 uses the cheap numerics; the ~2x gain gives ~5 h for the 45 points.

Known-answer test (step 2), scored 2026-12-23 20:59 UTC: locate from (4.994904781, 1.301204291), the stored fourth zero displaced by
(0.05, 0.02), M = 5, 160 bit: 8 tunes in 7 iterations (4 h 59 min wall on a machine at load 8-14; a tune is 5 evaluations of
~300 s); LOCATED A 4.944904790, w 1.281204278 against the stored 4.944904781, 1.281204291: differences 9e-9 and 1.3e-8
(bar 1e-6). Control: the same with --J= and --iters=1 must exit 1 (running).

Fifth zero at M = 5, written 2026-12-23 21:55 UTC before the locate and the refinement (grid2 first pass: 52 points, 51 valued,
1 ZERO cell A 5.40-5.50, w 1.32-1.37, winding +1; 13 REFINE, 2 INCOMPLETE, 19 CLEAR). Bilinear estimate of the zero in that cell:
A 5.4656, w 1.3424. Scored against my forecast above: A inside the M = 5 range (5.449-5.466, at its top edge), w 1.342 is 0.018
below the M = 5 range (1.360-1.367), so the M = 5 w rule was wrong by that much (the M = 7 w range 1.342-1.348 is hit).
Forecast of the locate (160 bit, J from the bilinear fit, 1 tune per iteration, ~30-40 min per tune under load): LOCATED in 5-7
iterations, about 3-4 h, near A 5.466 +- 0.01, w 1.342 +- 0.01. Forecast of the 52 refinement points (5 procs, 15-20 min each):
about 3 h for the first level; the result is more cells CLEAR and still exactly one ZERO cell (a second zero in the box: I put
it below 10%).

M = 7 pilot at the fifth zero, written 2026-12-24 00:20 UTC before the run: a tune at (5.453643, 1.361885) (the M = 5 locate's first
iterate, B7 and C7 guessed as B5^2/B3 and C5^2/C3), radius 0.12, 256 bits, order 30. Forecast: converges in 8-12 evaluations (Z2's
took 7-8), 40-80 min under load 16; |r1| about 1e-21 to 1e-18 there; B3, C3 move by about 0.01 and 0.01 from the M = 5 values
(Z2's moved 0.0056 and 0.0071). Note: the locate's first iterate (A 5.4536, w 1.3619, |r1| 3.2e-26, down from 1.9e-24 at the
bilinear estimate 5.4656, 1.3424) moved w by +0.0195, so the M = 5 zero is at w near 1.36, as in my M = 5 forecast (1.360-1.367)
and not at the grid's bilinear w.

Model forecasts of the fifth zero from the first four (zero_ladder.py's models fitted to k = 0..3), computed 2026-12-24 01:30 UTC,
AFTER the M = 5 locate had printed its iterates (5.4536, 1.3619) and (5.4549, 1.3630), so the M = 5 rows are not blind:
  M = 5:  P2 A 5.434 w 1.357;  P3 A 5.469 w 1.364;  LN A 5.459 w 1.365.
  M = 7:  P2 A 5.411 w 1.339;  P3 A 5.464 w 1.345;  LN A 5.439 w 1.347   (blind: no M = 7 value of this zero exists yet).
Forecast for the M = 7 fifth zero from these: A 5.41-5.46, w 1.339-1.347; centre A 5.44, w 1.344 (as written first).

2026-12-24 01:30 UTC: the first M = 7 pilot (harmonics 3 and 5 of the M = 5 zero, B7 = B5^2/B3 etc.) was killed after 4959 s inside
its first evaluation (ray steps 1350, t 0.964, h 3e-5): the start was too far from the tuned M = 7 harmonics (C3 moves by
about +0.007 at Z2). Score: forecast "8-12 evaluations, 40-80 min" was wrong by at least 5x. Restarted with the M = 5 values plus
Z2's M 5 -> 7 changes (log m7/t0.log). Forecast: first evaluation under 40 min, converges in 7-10 evaluations, 4-6 h under load.

2026-12-24 01:52 UTC: second M = 7 tune in parallel at 128 bits, order 18, local tolerance 1e-24 (m7/c0.*), same start, to
compare with the 256-bit one (m7/t0.*). Forecast: 3x faster per evaluation, r1 equal to the 256-bit value in 6 digits at every
evaluation; the grid refinement is cut to 3 processes to pay for it.

## Grid2 third pass (written 2026-12-24 03:10 UTC, before it finishes)
Run: 70 midpoints of the 17 REFINE + 2 INCOMPLETE leaf cells, 4 processes, 128-bit numerics, ordered by distance from the zero.
Forecast: about 12 min per point under load 11, so 70 points take ~3.5 h (finish ~06:45 UTC, close to the 07:26 cap). Result: the
one ZERO cell stays the only one (the located zero 5.455003, 1.362651 lies in it); the REFINE cells far from it become CLEAR.
Located M = 5 fifth zero: A 5.455002685, w 1.362650708 (inside the forecast box A 5.449-5.466, w 1.360-1.367: scored hit;
the bilinear grid estimate 5.4656, 1.3424 was off by 0.02 in w).

## M = 7 restart (2026-12-24 03:13 UTC)
Both pilots (starts from the M = 5 harmonics with Z2's M5->M7 shifts) were killed: 128-bit run at 4900 s still in its first
evaluation (arc t 0.0236 at h 3.7e-6, would need ~3e5 steps); 256-bit run at ray t 0.977. Forecast I made (first evaluation
within ~1 h) was wrong. New starts: x0 = harmonics extrapolated linearly in A from the tuned M = 7 Z1 and Z2 vectors to
A = 5.455 (128-bit); s1 = same extrapolation to A 5.20, w 1.308 (a continuation stop). Forecast: each evaluation 10-20 min under
load if the ray steps are ~300; if the first one has more than 1500 steps it is the same failure and I stop M = 7 and report it.
03:33 UTC: x0 first evaluation at 1083 s still in the arc at t 0.13 (h 1.2e-4); s1 (A 5.2) at arc t 0.76 after 1072 s. Score: forecast of
10-20 min per evaluation was wrong. A tune of ~13 evaluations would take over 4 h each, so a tuned M = 7 point cannot come before the
07:26 cap. Killed s1; kept x0 for its first evaluation (harmonic step, r1) only; grid2 gets 5 processes.
04:12 UTC: x0 (extrapolated M = 7 harmonics at the M = 5 zero, 128 bit) after 3543 s: arc t 0.697, h 1.6e-5 and falling (h was 3e-4 at t 0.36),
so the ray runs into a singularity before t = 1 and the evaluation does not finish. Killed. An M = 7 tune at A 5.455 from a start
extrapolated from Z1 and Z2 (harmonics off by a few 1e-4 to 1e-3) is not feasible; no M = 7 value of the fifth zero was obtained.
Grid2 gets 6 processes.
