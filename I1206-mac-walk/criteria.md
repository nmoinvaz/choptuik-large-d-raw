# I1206-mac-walk: the scoring rule for form P at the rows it never saw

Written 2026-12-17 01:35 UTC, before P was evaluated at any row newer than its fit. Code: branch
`formula/i1206-walk-score` of the code repository, from main 6e079bc2. Tables: main 6e079bc2.

## The formula

P is `hp/data/formula_cut_refit_ns-18.2_K56_allrows.json`, the README's formula of record (57 coefficients), evaluated
at 256 bits with the file's `n_s_exact`. The 49-term fit beside it (`_K48_`) is evaluated too and reported, with no
verdict. The spread K56 − K48 is a spread over fit choices, not a bound.

## Premise (checked before this file, from the stored data only)

- P's 1411 rows are `formula_cut_refit.load_rows` at data commit ba27c49e1 with the tilted set
  `I1206-dh610/step1/tilted_points_a7.csv` (11 rows, D 3.031 to 3.043), every row fitted (`final_a7.py`): dd 1236,
  direct 164, tilted 11. Its lowest fitted D is 3.031 and its highest 50000.
- The same reader at main 6e079bc2 gives 31 more direct rows (D 166 to 215.13125, replacing chain_fit rows) and 54 dd
  rows whose value or sigma changed (D 3.04315 to 8.2, re-solved at higher M; each moved by at most 0.016 of P's sigma
  there). Nothing was removed.
- `hp/data/delta_tilted_lowD.csv` (made 2026-12-08, after the fit's tilted set) holds 93 best rows, one per D. The 82 below D 3.031
  are all below P's fitted range. At two fitted D (3.031, 3.04) its best row is another solve than P's input.

## Step 0: reproduction (before any new row is evaluated)

For both files, from the stored coefficients:

- R1: Σ (−1)^k c_k, printed to 25 digits, equals the file's `Delta_inf`.
- R2: Σ c_k, printed to 15 digits, equals `Delta_3`.
- R3: over P's 1411 rows (P's own reader, D at the decimal as it read them), max |r|/σ and χ²/dof equal the stored
  `max_abs_residual_over_sigma` and `chi2_per_dof` as doubles, or within 2 units in the last place (summation order).
- R4: at the six D of the file's `lowD` (3.020 to 3.030), the fit minus A10's solve values (`a10_real.py` LOW), with D
  read at the decimal as A10 read it, equals the stored `miss` within 2 units in the last place.
- R5 (context, no stop): the formal sd sqrt(tᵀN⁻¹t) at the six D within 1e-6 relative of the stored `sd_fit`.

If R1–R4 fail, nothing is scored and the script exits 1. Control C0: `--mutate=coef` moves c₀ by 1e-30; R1 must fail
(exit 1).

## The rows scored

From main's tables at the commit the script runs on:

| class | rows | D read as | Δ read as |
|---|---|---|---|
| X, extrapolation | best rows of `delta_tilted_lowD.csv` with D < 3.031 | the double float(D) | Delta_hi + Delta_lo, as doubles |
| R, re-solve in range | best tilted rows at D ≥ 3.031 whose solve (source) is not P's input at that D | float(D) | as X |
| I, interpolation | kind direct rows of `delta_all.csv` whose D is not among P's 164 | the exact decimal of the D string | the Delta string, as P's reader |
| H, higher-M re-solve | dd rows of P's reader whose value or σ differs from P's input at that D | float(D) | Delta_hi + Delta_lo, as P's reader |

A row of X whose solve is the one A10 scored (`a10_real.py` LOW, same source) is flagged `a10`: its value was known
before P was adopted.

## Score 1: the residual in units of the row's err

z_err = (P − Δ) / err.

- Tilted row with `change_from_lower_M`: err = |change|. Kind dM: the difference of two resolutions (M 320 → 384 on one
  chart), a cross-check. It equals the error left past M only if the M series converges fast.
- Tilted row without it (one M): err = the larger of |`newton_shift`| and `spread`, of those present. Kind convergence:
  `newton_shift` is `delta_csv.err_of`, the first-order shift of Δ one more Newton call would make (an estimator);
  `spread` is how far the other accepted solves at the same (D, chart, M) lie (a cross-check of runs). Neither holds any
  M error.
- dd and direct rows: `delta_all.csv`'s err and err_kind at that (kind, D).

## Score 2 (tilted rows): against a scale for the M error

z_M = (P − Δ) / s.

- s = |`change_from_lower_M`| where the row has one.
- Otherwise s(D) = 3.447011e-7 × 2^((3.0155 − D)/0.002): the M 320 → 384 change at D 3.0155, doubling per 0.002 in D
  (F610's rate). It is 3.11e-6 at D 3.00915625, 1.64e-6 at 3.011, 4.10e-7 at 3.015 and 7.25e-8 at 3.020.
- Why this scale: it gives each of the nine measured M 320 → 384 changes on D 3.0145 to 3.028 (half-node, re-noded and
  the 22-node floor solves of `delta_mchange_floor_lowD.csv`) within 0.96 to 1.33 times the measured value. Below D
  3.0145 nothing is measured, so it is an extrapolation. It is on the generous side there: the M 384 check's kit (raw
  `I1153-dh610/m384`) forecasts −1.9e-6 to −2.3e-6 at D 3.00915625, against s 3.11e-6. On an M 384 row it is the size
  of the M 320 → 384 change, larger than that row's own M error. It understates the pilot chart's change at D 3.0425
  and 3.043 by four times, so above D 3.028 (only D 3.030 among the scored rows) it is unchecked.
- Sensitivity, no verdict: z_M0 = (P − Δ) / 3.447011e-7 on the one-M rows, the change at D 3.0155 with no growth.

## Verdicts

For each score: **inside** |z| ≤ 1, **near miss** 1 < |z| ≤ 3, **miss** |z| > 3. A row with no err has no score-1
verdict. The headline verdict of a tilted row is score 2, since a one-M row's err holds no M error. That of a dd or
direct row is score 1.

Context columns, with no verdict: the K48 value, the spread K56 − K48, and on X rows P's formal sd sqrt(tᵀN⁻¹t) from
the K56 fit's normal matrix (a formal 1σ under the fitted rows' σ).

## Control C1

`--mutate=shift20[:D]` moves the Δ of one new tilted row (default: the X row with the smallest |z_M|) by 20 s, away from
P, and scores it again. It must score a miss. The script then exits 1. If it does not, it prints CONTROL DID NOT FIRE
and exits 0.

`--verify` rebuilds the table and compares it with the committed CSV cell by cell (exit 1 on a difference).

## Expectations, written now

- P misses the walk's rows (D 3.00915625 to 3.0115) on score 2, by a factor that grows toward D 3.
- On X rows from D 3.020 up, P is inside or a near miss on score 2 (A10's misses there were 1e-9 to 1.1e-7).
- Every one-M tilted row misses on score 1 (err 1e-31 to 1e-15 against misses far larger).
- I rows: inside on score 1 (A10's leave-one-out misses were at most 1.5e-23, the rows' err 2e-23 to 7e-20).
- H rows: most miss on score 1. P was fitted with a 1e-15 floor on dd σ, and these rows' err goes down to 1e-26.
