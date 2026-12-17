# I1153-mac-mwall criteria: the M wall's forms, fits and scoring, registered before B384's result

Written on the coordinator's Mac (Apple M-series laptop) on 2026-12-17 between 02:51 and 03:00 UTC, before the M 384 solve
at W56 (case B384, raw `I1153-dh610/m384/`, started 01:39 UTC) had finished its first Newton call. Issue
https://github.com/nmoinvaz/choptuik-large-d/issues/1153. The code is `hp/i1153/m_wall.py` on branch `lowd/i1153-m-wall`
(backup `wip/i1153-m-wall`) of the code repository; the forecasts below are its `forecast` output (`forecast.out`,
`forecast.json`).

## The question

The walk solves at M 320 and stores no M error. How does Δ's truncation error in M grow as D falls toward 3, what is
Δ(384) − Δ(320) at W56 (D 3.00915625), and what M does the walk need below D 3.009?

## Data

Every measured change c = Δ(M2) − Δ(M1) in main's tables (main 5320ed8d):

| set | table | D | M1 → M2 | n |
|---|---|---|---|---|
| nine | `delta_tilted_lowD.csv` (half-node 3.0155, 3.017; re-noded 3.022–3.028) and `delta_mchange_floor_lowD.csv` (22-node floor solves 3.0145, 3.01475, 3.015) | 3.0145–3.028 | 320 → 384 | 9 |
| pilot | `delta_tilted_lowD.csv`, pilot chart | 3.0425, 3.043 | 320 → 384 | 2 |
| dd384 | `delta_dd_lowD.csv` (untilted dd solver) | 3.04315–3.15 | 320 → 384 | 21 |
| ddhi | `delta_dd_lowD.csv`, every consecutive pair with M1 ≥ 256 and \|c\| > 1e-14 | 3.04315–3.15 | 256 → 320 … 384 → 512 | 36 |

- **D** is read as the double `float(D)` for all three tables: the tilted rows of the walk and its floor solves were
  solved at the double, and the dd rows at `round(D, 6)` as a double (AGENTS.md, Stored D). The fits here are of ln|c|
  at the 1e-2 level, so the D reading cannot move them; it is stated for the rule.
- **β(D)** is `hp/data/f1_beta_lowD.csv`'s β at that D. At a D the file lacks, β/√(D − 3) is interpolated linearly in D
  between the file's two neighbouring rows and multiplied by √(D − 3). Below the file's lowest D (W56, 3.00915625), β is
  extrapolated two ways: `flat`, β/√(D − 3) held at W56's 0.164124, and `trend`, β/√(D − 3) on the straight line in D
  through the file's lowest eight rows. Both are reported where they matter (step 4).
- The change at D 3.016 (M 320 horizon-node against M 384 half-node) is left out: its two Δ are on different charts.

## The forms

e(M, D) is the truncation error of Δ at M, so c = e(M2) − e(M1) when the higher M is not exact.

- **F1, doubling per a fixed step in D.** |c(320 → 384)| = s0 · 2^((3.0155 − D)/h). It has no M dependence, so it is
  fitted and used only on 320 → 384 changes. Fit: ln|c| linear in D, `la.lstsq`. The scorer of #1206 uses s0 =
  3.447011e-7, h = 0.002 fixed.
- **F2, exponential in β M.** e(M, D) = −A exp(−κ β(D) M), so c = A [exp(−κβM2) − exp(−κβM1)] and
  ln|c| = ln A − κβM1 + ln(1 − exp(−κβ(M2 − M1))). Two parameters (ln A, κ), fitted by Gauss–Newton on ln|c| with
  equal weights, each step's linear solve `la.lstsq`, from κ = 2. It is fitted on any set of changes, of any M pair.
- **F3, a form in M alone at fixed D.** Where a dd ladder has three consecutive M ≥ 256 whose two changes exceed 1e-14,
  Δ(M) = Δ∞ + B exp(−a M) is put exactly through the three (M, Δ), Δ = Delta_hi + Delta_lo (a by bisection on the ratio
  of the two changes, then B and Δ∞). The power law Δ∞ + B M^−p is put through the same three points for comparison.
  The rate gives κ at that D, κ_D = a / β(D), with no use of the D dependence. For a forecast at another D, F3 carries
  the lowest-D measured change (D 3.0145, 22-node, −4.642812e-7) under e ∝ exp(−κ_D β M) with the amplitude the same at
  both D: c(D) = c(3.0145) · [exp(−κβ(D)384) − exp(−κβ(D)320)] / [exp(−κβ(3.0145)384) − exp(−κβ(3.0145)320)].
  Central κ: the median of the triples' κ_D; range: their smallest and largest. F3's κ is independent of the tilted
  changes; its amplitude is not (it is the 3.0145 change), and F2's nine-fit uses that change too.

## Forecast of Δ(384) − Δ(320) at W56 (D 3.00915625, β 0.015705)

| form | central | range | kind of spread | central fit's formal 1σ in ln\|c\| |
|---|---|---|---|---|
| F1 | −3.357e-6 (fit on the nine: s0 3.3243e-7, h 0.0019015) | −1.813e-6 … −3.357e-6 | spread over fit choices: the nine; nine + pilot (h 0.00232); the scorer's fixed s(D) (−3.107e-6) | 0.066 |
| F2 | −7.069e-6 (fit on the nine: A 0.21442, κ 2.0256) | −5.804e-6 … −7.069e-6 | spread over fit choices: the nine; + pilot (κ 1.9326); + dd384 (κ 1.9473); all M ≥ 256 (κ 1.9466) | 0.038 |
| F3 | −7.058e-6 (κ median 2.0883 of 18 triples) | −4.094e-6 … −8.224e-6 | estimator range over the triples' κ, 1.6940 … 2.1996 | none |

- F1 fitted with the dd384 rows (32 changes, h 0.0041, rms 1.75 in ln|c|) is not a fit of the data and is not a
  forecast. It is listed in `forecast.json` only to show that F1 does not hold across D 3.0145–3.15.
- For reference: the M 384 kit's own forecast (raw `I1153-dh610/m384/README.md`) is −1.9e-6 to −2.3e-6, F1 anchored on
  3.022 and 3.028 with h 0.002.
- All forms forecast a negative change. B384's own error is set by its B1 bar (last |dΔ| ≤ 1e-9), under 0.05% of any
  forecast, so it is ignored in the scoring.

## Scoring of B384

c_obs = Δ(B384, M 384) − Δ(W56, M 320 kept-chart row, 2.050960742034706 − 2.2159439409909123e-16), from B384's record
as m384_summary.py reports it. B384 must have passed the kit's bars B0–B3; otherwise nothing is scored.

1. **Each form's verdict.** r = c_obs / central.
   - **inside**: c_obs within the form's range widened by a factor 1.25 on each side (|c| from lo/1.25 to hi·1.25);
   - **near**: 1/2 ≤ r ≤ 2, and not inside;
   - **miss**: otherwise, including any c_obs ≥ 0.
2. **F1 against F2.** With the central values |c1| = 3.357e-6 and |c2| = 7.069e-6, their geometric midpoint is 4.871e-6
   and the quarter points (in ln) are 4.044e-6 and 5.867e-6:
   - |c_obs| ≤ 4.044e-6: F1, clearly; 4.044e-6 < |c_obs| ≤ 4.871e-6: F1, weakly;
   - 4.871e-6 < |c_obs| < 5.867e-6: F2, weakly; |c_obs| ≥ 5.867e-6: F2, clearly.
   - If both forms miss, neither is preferred and the M wall's step 4 numbers are withdrawn until the cause is known.
3. **F3** is scored by rule 1 only. It shares F2's exponential law, so it is not a third alternative to F1.

## Preference on the existing data (step 3), the rule

- **Same-set rms.** F1 and F2 both have two parameters. On the nine, the form with the smaller rms of ln|c| residuals is
  preferred on that set; the ratio of the two rms is the strength.
- **Out-of-range test.** Each form fitted on the nine predicts the pilot and dd384 changes (D 3.0425–3.15), which none of
  the nine reach. A form passes when every predicted |c| is within a factor 2 of the measured one. A form that fails
  this is not used for step 4.
- **Leave-low-out test**, the analogue of the W56 extrapolation: each form fitted on the nine's six rows at D ≥ 3.0155
  predicts the three 22-node rows at D 3.0145–3.015 (Δβ like W56's from them, a third of it). Reported as the ratio
  predicted / measured per row; passes within a factor 1.25.
- **F3's κ.** F2's κ from the nine and F3's κ range over the triples: F2's κ inside F3's range supports the one law
  across D and across M. Reported, no verdict.
- The data prefer a form **strongly** when it passes the out-of-range test and the other fails it, and its same-set rms
  is at most half the other's; **weakly** when only one of these holds.

## Planted truth (step 2), written before the planted runs

Through the same functions (`f1_fit`, `f2_fit`, `f3_exp3`, `f2_at`, the same β lookup), at the real (D, M1, M2) of the
sets:

- **P1, F1 planted** (s0 3.3e-7, h 0.0019) on the nine's D: `f1_fit` returns s0 and h within 1e-9 relative, noise free.
- **P2, F2 planted** (A 0.2, κ 2.0) on all M ≥ 256 changes (47): `f2_fit` returns A and κ within 1e-9 relative, noise
  free; and with Gaussian noise of 0.05 in ln|c| (the nine's scatter about F1, 0.076, and F2, 0.037, bracket it), over 200
  seeds, κ within 3 formal σ in at least 95% of seeds.
- **P3, F3 planted** (Δ∞ 2.0, B 0.2, κ 2.0 at each ladder D's β) at the ladders' M: `f3_exp3` returns a = κβ within 1e-8
  relative and κ_D within 1e-8 of 2.0 at every triple.
- **P4, the preference.** Each of F1 (as P1) and F2 (as P2) planted, noise free, at the D of the nine, pilot and dd384
  changes: the out-of-range test (fit on the nine) must pass the planted form and fail the other. With noise 0.05 in
  ln|c| over 200 seeds, the pass fractions are reported as information (the extrapolation to D 3.15 magnifies the noise).
- **Controls, each must make the check exit 1:** `--mutate=drop` (F2's fit model loses its 1 − exp(−κβΔM) factor),
  `--mutate=beta` (the fit reads β of the next row up in D), `--mutate=kappa` (the planted κ is reported back scaled by
  1.01 before the comparison).

## Step 4, the method

From the preferred form, |e(M, D)| = A exp(−κβ(D)M) ≤ tol gives M(tol, D) = ln(A / tol) / (κβ(D)), for tol 1e-9 and
5e-11 at D 3.008, 3.005, 3.003 and 3.001, with β from both extrapolations and the F2 fit choices as the spread. The cost
of a Newton call scales the measured M 320 call time (`hp/data/walk_cost.csv`) by (M/320)^q, with q from rows at two M
if any exist in main or raw (named), else stated as an assumption. Hours per walk point: calls per point (walk_cost's
median) × call time; per 0.001 in D: 32 points at the walk's step of 3.125e-5.
