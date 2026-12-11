# I1201 (sprite, t5's first step, 2026-12-11): Δ's law as D → 3 on today's rows (to D 3.01125)

Run on the sprite from 2026-12-11 06:51 UTC (the clock). Worktree `~/w1201b` at main 780432ea; raw output `~/out1201b`. Nothing committed, pushed or posted.
Criteria were written to `CRITERIA.md` (06:58:34 UTC, before any fit of today's table; Addendum A 07:56 UTC, before the runs it names).
mm5's pipeline (`solver/lowd_law/`), its families, windows, weightings and rule are used unchanged. Every number below is numerical evidence.

## 0. Answers

1. **Verdict by mm5's rule, today's table: "finite limit".** 15 of 15 cells (R, C, S × windows 0.05 to 0.7) read finite; planted identification is 100 % for F, P and Q in all five
   windows (mm5's rows to 3.020: 100 / 93 / 100 % in window 0.05; the report's rows to 3.031: 65 / 24 / 79 %). The `current` table gives the same.
2. **The word is not validated as a discriminating verdict.** The verdict-flip control for the power law fails again: truth P reads "undecided" on 3 of 3 seeds (mm5: power on 1 of 3), because
   P's planted identification in window 0.2 is 0.31 (bar 0.9). Truth finite reads "finite" on 3 of 3. No power-law control reads "finite" (0 of 3 words, 2 of 15 cells at most). Post hoc: in window 0.05 (model C) P's LOO/n on the real
   rows is 1331, against 0.04, 0.72, 0.64 on the three P-truth controls; the finite class's is 0.33 on the real rows against 0.025 to 0.057 on the finite-truth controls (§5).
3. **The power law Δ → 0 is excluded as a fit.** P sits on its lower bound p = 0.02 (cells C 0.05, R 0.05, R 0.1; 0.034 in C 0.1), where its χ² (C 0.05) is 2.0×10⁴ on 39 rows (model C; mm5: 373 on 25 rows) against 9.4 for F; Ecker et al.'s 3.878 ε^0.15 lies
   0.106 below the measurement at D 3.01125 and 0.020 below at D 3.031. Under model S (σ = the whole series difference) p = 0.02 still fits (χ² 3.3), so "p ≤ 0.02" is not excluded; in practice that is a finite limit.
4. **Δ(3) is not measured.** The finite families give **1.82 to 2.13** (spread over fit choices, R/C/S × windows 0.05/0.1 × F/Q/L): F 1.862 to 1.956, Q 1.816 to 1.867, L 2.012 to 2.132; primary cell (C, 0.05): F 1.927, L 2.069, Q 1.851.
   The LOO-best finite family there is L (K 6, j 1: LOO 12.7), F (K 8) is 15.1. mm5's value for F was 1.887 and the report's 1.848: the estimate has risen at each step, as the planted bias (F refits sit low by 0.03 to 0.07 at D 3) says it would. The issue's "Δ(3) ≈ 1.7" is below every fit here.
5. **Blind check of mm5's stored F (window 0.05, model C) at the 14 new D (3.01125 to 3.019): bar A1 passes, bar A2 passes.** The prediction sits below the measurement at all 14 D, by 5.1×10⁻⁵ at 3.01125 falling to 4.7×10⁻⁷ at 3.019: 0.21 to 0.03 of the stored spread, 8.9 to 0.8 σ_C, 0.09 to 0.008 σ_S. The measurement lies above the whole range of stored fits at 13 of 14 D.
   The report's (12-05) F fails A1 at all 14 (1.0 to 2.2 spreads).
6. **The next decisive D.** By mm5's rule the question is moot: one extra point of error 1e-6 identifies F, P and Q at 100 % at every ε_x from 0.01 down to 0.002 (300 draws), and the rows already do (100 %) with no extra point. The rule's output "D 3.010" is only the first point of my grid.
   Cutting today's rows (Addendum A): window-0.05 identification first meets 90 % for F, P and Q with the rows down to **D 3.020** (P 0.93), fails at 3.016 (P 0.35) and passes at every cut from **D 3.014** down; so **ε = 0.014 is the stable decisive ε** (D 3.014; first pass at ε 0.020), and window 0.1 passes at every cut to 3.032 (its fits are misfits, see §4).
   The march to D 3.01125 was more than the rule needed. What a lower D would buy is Δ(3), not the verdict, and the planted test says one more point does not buy much there (§7).

## 1. What was run (order), files

| step | what | where |
|---|---|---|
| tables | `build_table.py` modes sprite (control), added (primary), current (sensitivity); `--mutate series` | `scripts/build_tables.sh`, `tables/` |
| R1 | reproduction on this machine of the report's `real_C.json` (windows 0.05, 0.1) and `planted_0.05_C.json` | `R1/`, `R7/t3a/` |
| R2 | planted first: `part2.py planted` ×5 windows, `plantedP` p = 0.1, 0.15 ×3 windows, `selftest` | `scripts/run_planted.sh`, `R2/added/` |
| R3 | blind check of the stored fits; start fields and push times of the new rows | `R3/` |
| R4 | real data (R, C, S), `extra`, `withpoint` (300 draws, grid 0.01 to 0.002), `pprofile`, mutations, weighting scan | `scripts/run_real.sh`, `R4/added/`, `R5/A/` |
| R5 | verdict-flip controls (truth P and finite × seeds 1 to 3) | `scripts/run_controls.sh`, `R5/` |
| sensitivity | the `current` table: planted, real R/C/S, extra | `R2/current`, `R4/current` |
| Addendum A | truncation of today's rows at D_cut | `scripts/run_trunc.sh`, `R7/` |
| supplements | K scan, Δ(3) with an extra point, mpmath recomputation, planted bias of the stored F, the truncation's 300-draw robustness (Addendum B) | `R6/`, `R4/indep_check_C_0.05.txt`, `R3/blind_planted_bias_mm5.txt`, `R7/rob/` |

Order kept: planted (R2) before the real cell words were read. One exception to say: `part2.py planted` fits the real rows inside to make its plants, and its json carries `real_best`, so the window-0.05 LOO scores
of the real rows were visible when I read the planted rates (the rates were computed first; the cell words of `real_*.json` came after). The verdict-flip controls need `real_C.json` for their truths, so they ran after it.

Deviations from `CRITERIA.md`, all of them said here: (1) the flip controls ran after `real_C.json` (their truths need it), not in R2; (2) the `current` table got planted ×5, `plantedP` ×6, real R/C/S, `extra` ×5, `swap` and `noerr`; I stopped its three weighting-scan jobs and its `pprofile` and `withpoint` runs (not run) to free the cores, so for `current` only the same-verdict check exists (`R4/summary_current.md`: 15 of 15 finite, identification 100 %, Δ(3) F 1.8612 to 1.9560, Q 1.8158 to 1.8667, against 1.8619 to 1.9560 and 1.8156 to 1.8667 on `added`);
(3) the weighting scan's `noerr` run was repeated for all five windows (`R5/A/`), the copy in `R4/added/` has windows 0.05 and 0.1 only; (4) `indep_check.py` got its rounding floor after the registered tolerance failed (§8); (5) Addendum A (07:56 UTC) and Addendum B (08:13 UTC) and the supplements were added after the primary results were read, and are labelled as not mm5's rule.

Files changed in the worktree (`git status --short`): one new untracked file, `solver/lowd_law/summary_today.py` (mm5's `summary.report` with the data's smallest ε as an argument; summary.py hard-codes 0.0199). Nothing tracked was edited; README.md and the papers untouched. `__pycache__` directories (ignored) were created under `hp/`, `solver/` and `solver/lowd_law/`.
Scripts written for this task are in `~/out1201b/scripts/` (not in the worktree): `build_tables.sh run_planted.sh run_real.sh run_controls.sh run_trunc.sh compare_real.py blind_bars.py blind_planted_bias.py flip_check.py controls_check.py indep_check.py kscan.py delta3_point.py trunc_table.py make_report_tables.py merge_withpoint.py push_times.py start_fields.py final_checks.sh`.

## 2. The rows (step 1)

`hp/data/delta_tilted_lowD.csv` has 38 rows at 31 D values, D 3.01125 to 3.043, as t5 said. **It has no `err` or `err kind` column** (columns: D, M, chart, Delta_hi, Delta_lo, F, newton_shift, change_from_lower_M, best, resolved, status, spread, source, wall_s). The errors are mm5's three kinds, made by `build_table.py`:
R = max(|Δ(M 384) − Δ(M 320)|, 1e-10) (a resolution change, floor 1e-10 where one M is stored), C = max(R, 1 % of |Δ − Δ_series|), S = max(R, |Δ − Δ_series|); Δ_series is the M 512 series at D₀ 3.0475, k ≤ 8 (a truncation of the series, not a solver error).
`added` = the report's 45 rows + 21 new D (66 rows: 31 below D 3.0431, 35 above); `current` = the same D with the current best row at each.
D is read as the double the solve took: the tilted rows' JSON stores `D` as a number (e.g. 3.01125) and every D string has ≤ 6 decimals (the dd rows were solved at `round(D, 6)` as a double), so ε = float(D) − 3.0 is exact and differs from the decimal's ε by ≤ 2.2e-16 (Δ moves by ≤ 4e-15, against σ ≥ 1e-10).

The 14 new rows (D < 3.020) with their errors; the series tail estimate (`series_at.py`) is 1.01 to 1.09 of |Δ − series| there, so the difference is the series' truncation (the 1 % calibration of σ_C was made at D 3.031 to 3.038, ratio 0.99; the new rows are outside it); the last column says what each solve started from (none from a fit of mm5's):

| D | M | Δ (stored) | σ_R | σ_C | σ_S | series tail est. ÷ \|Δ − series\| | start − final (solve) |
|---|---|---|---|---|---|---|---|
| 3.01125 | 320 | 2.084149673 | 1e-10 | 5.72e-06 | 5.72e-04 | 1.088 | -1.7e-25 |
| 3.0115 | 320 | 2.087969865 | 1e-10 | 5.36e-06 | 5.36e-04 | 1.083 | +3.5e-31 |
| 3.012 | 320 | 2.095524073 | 1e-10 | 4.69e-06 | 4.69e-04 | 1.074 | -1.7e-28 |
| 3.0125 | 320 | 2.102966436 | 1e-10 | 4.10e-06 | 4.10e-04 | 1.065 | -5.0e-30 |
| 3.013 | 320 | 2.110300488 | 1e-10 | 3.58e-06 | 3.58e-04 | 1.057 | -3.2e-06 |
| 3.0135 | 320 | 2.117529655 | 1e-10 | 3.11e-06 | 3.11e-04 | 1.052 | +1.1e-30 |
| 3.014 | 320 | 2.124657250 | 1e-10 | 2.70e-06 | 2.70e-04 | 1.046 | -2.9e-06 |
| 3.0145 | 320 | 2.131686464 | 1e-10 | 2.33e-06 | 2.33e-04 | 1.041 | -8.6e-31 |
| 3.015 | 320 | 2.138620358 | 1e-10 | 2.01e-06 | 2.01e-04 | 1.038 | +3.4e-28 |
| 3.0155 | 320 | 2.145461869 | 1e-10 | 1.73e-06 | 1.73e-04 | 1.032 | -3.7e-10 |
| 3.016 | 320 | 2.152213812 | 1e-10 | 1.49e-06 | 1.49e-04 | 1.027 | -2.7e-10 |
| 3.017 | 320 | 2.165459641 | 1e-10 | 1.09e-06 | 1.09e-04 | 1.026 | -1.6e-13 |
| 3.018 | 320 | 2.178378006 | 1e-10 | 7.92e-07 | 7.92e-05 | 1.017 | -4.2e-15 |
| 3.019 | 320 | 2.190987346 | 1e-10 | 5.68e-07 | 5.68e-05 | 1.012 | -5.7e-05 |

Caveat on R: the 14 rows are M 320 only, so σ_R is the floor, not a measured change. The measured M 384 − M 320 changes grow toward lower D by a factor 1.8 to 2.0 per 0.002 (2.7e-8 at 3.022, 1.4e-8 at 3.024, 7.3e-9 at 3.026, 4.0e-9 at 3.028); if the trend held to 3.01125 the change there would be about 1e-6 (an extrapolation, not a measurement), 10⁴ times σ_R and a fifth of σ_C.
The local exponent L = (D − 3)Δ′/Δ (t5's premise) checks: `hp/lowD_logslope.py --Dmax=3.06` prints 0.08332 at D 3.011375 (formula 0.08817), rising monotonically to 0.1519 at D 3.0531 (`R4/logslope_Dmax3.06.txt`). A power law would have a constant L; it is still falling at the lowest row.

## 3. Reproduction control and planted truths (steps 2 and 3)

**R1.** On the report's table, `part2.py real --windows 0.05,0.1 --errmodel C` gives the report's `real_C.json` with every difference 0.00e+00 (46 checks, 0 FAIL: verdict, K of F, P, L, LOO, θ, predictions at 3.02, 3.01, 3 for each family); `part2.py planted --window 0.05` on it reproduces the report's 0.65 / 0.24 / 0.79 exactly. (mm5's Mac run differed from the report's by 1.7e-6 in LOO; this sprite reproduces the report's run exactly.) The comparison against the report's `swap` mutant fails with 44 FAIL, exit 1, so the check can fail.

**R2, planted identification on today's table `added`** (model C, 100 draws per truth; the truth is the real best fit of the family in the window; the three numbers are finite / power / undecided counts):

| window | n | F | P | Q | real best (C) |
|---|---|---|---|---|---|
| 0.05 | 39 | 100 % (100/0/0) | 100 % (0/100/0) | 100 % (100/0/0) | F8 / P6 p=0.020 / Q5 q=0.838 / L6 j=1 |
| 0.1 | 46 | 100 % | 100 % | 100 % | F8 / P6 p=0.034 / Q5 q=0.716 / L8 j=1 |
| 0.2 | 52 | 100 % | 100 % | 100 % | F8 / P5 p=0.061 / Q4 q=0.630 / L8 j=1 |
| 0.4 | 56 | 100 % | 100 % | 100 % | F8 / P6 p=0.069 / Q5 q=0.613 / L8 j=1 |
| 0.7 | 66 | 100 % | 100 % | 100 % | F8 / P6 p=0.090 / Q5 q=0.578 / L8 j=1 |

Fixed-p power-law plants (the proposed law; P at p fixed, 100 draws): window 0.05 and 0.1, p = 0.1 and 0.15: called "power" 100 of 100. Window 0.2: p = 0.1 gives 13 power / 1 finite / 86 undecided; p = 0.15 gives 100 undecided (the plant at window 0.2 has K 3 and K 1: its χ² on the real rows is 1.4e14 and 1.3e16, so it is not a curve the rows resemble).
`part2.py selftest`: truth 1.7 + 1.45√ε + …: verdict finite, Δ₀ recovered 1.7000002.
What the rate is: the fraction of 100 noisy copies of a *smooth best fit* whose cell word equals the plant's class. P's plant is at p = 0.02 (its bound) in windows ≤ 0.1, a curve that is a finite limit in practice (mm5's Amendment 4 point).
Today the planted identification is not what limits the word. Truncation shows it is erratic for P (§7).

## 4. Real data (step 4)

**Cell words, all 15 (model, window): finite.** Ratio = LOO(best finite) / LOO(P); the verdict needs ≤ 0.5. LOO/n ≤ 2 means a fit at the noise level; windows above it compare two misfits.

| error model | window | n | word | LOO finite (family) | LOO power | ratio | finite LOO / n |
|---|---|---|---|---|---|---|---|
| R | 0.05 | 39 | finite | 983.9 (L) | 7.949e+09 | 1.24e-07 | 25.2 |
| R | 0.1 | 46 | finite | 8.831e+06 (L) | 1.233e+12 | 7.16e-06 | 1.92e+05 |
| R | 0.2 | 52 | finite | 1.419e+09 (L) | 2.179e+14 | 6.51e-06 | 2.73e+07 |
| R | 0.4 | 56 | finite | 2.776e+10 (L) | 3.026e+15 | 9.17e-06 | 4.96e+08 |
| R | 0.7 | 66 | finite | 1.138e+09 (L) | 1.352e+14 | 8.41e-06 | 1.72e+07 |
| C | 0.05 | 39 | finite | 12.69 (L) | 5.193e+04 | 2.44e-04 | **0.325** |
| C | 0.1 | 46 | finite | 1915 (L) | 8.242e+08 | 2.32e-06 | 41.6 |
| C | 0.2 | 52 | finite | 3.898e+06 (L) | 1.53e+12 | 2.55e-06 | 7.5e+04 |
| C | 0.4 | 56 | finite | 1.097e+08 (L) | 7.058e+13 | 1.55e-06 | 1.96e+06 |
| C | 0.7 | 66 | finite | 2.987e+06 (L) | 3.441e+12 | 8.68e-07 | 4.53e+04 |
| S | 0.05 | 39 | finite | 2.272 (F) | 4173 | 5.44e-04 | **0.058** |
| S | 0.1 | 46 | finite | 8.351 (L) | 9.779e+07 | 8.54e-08 | **0.182** |
| S | 0.2 | 52 | finite | 4.214e+05 (L) | 7.059e+11 | 5.97e-07 | 8.1e+03 |
| S | 0.4 | 56 | finite | 5.425e+07 (L) | 4.208e+13 | 1.29e-06 | 9.69e+05 |
| S | 0.7 | 66 | finite | 1.823e+06 (L) | 1.595e+12 | 1.14e-06 | 2.76e+04 |

Three cells fit at the noise level (C 0.05, S 0.05, S 0.1; mm5: window 0.05 only). R never does: its floor σ = 1e-10 is far below the series truncation, so R's cells are misfit comparisons. Windows ≥ 0.2 are misfit in every error model.

**Weightings (model C rows; the weight scale cancels in the ratio, so σ ≡ 1e-6 and σ ≡ 1e-3 must agree, and do: 3e-7 relative at worst, mm5's bar 1e-6 now met; the mutant σ ∝ ε moves the ratio by 0.11 to 2.4 so the check can fail):**

| weighting | 0.05 | 0.1 | 0.2 | 0.4 | 0.7 |
|---|---|---|---|---|---|
| R | finite, 1.2e-07 | finite, 7.2e-06 | finite, 6.5e-06 | finite, 9.2e-06 | finite, 8.4e-06 |
| C | finite, 2.4e-04 | finite, 2.3e-06 | finite, 2.5e-06 | finite, 1.6e-06 | finite, 8.7e-07 |
| S | finite, 5.4e-04 | finite, 8.5e-08 | finite, 6.0e-07 | finite, 1.3e-06 | finite, 1.1e-06 |
| σ ≡ 1e-6 | finite, 1.8e-07 | finite, 5.4e-06 | finite, 1.0e-05 | finite, 1.1e-05 | finite, 8.3e-06 |
| σ ≡ 1e-3 | finite, 1.8e-07 | finite, 5.4e-06 | finite, 1.0e-05 | finite, 1.1e-05 | finite, 8.3e-06 |
| σ ∝ ε | finite, 3.5e-07 | finite, 1.8e-05 | finite, 6.6e-06 | finite, 8.8e-06 | finite, 7.4e-06 |
| σ ∝ 1/ε | finite, 4.4e-07 | finite, 4.0e-05 | finite, 1.3e-05 | finite, 2.0e-05 | finite, 7.3e-06 |

(cell: word, ratio.) 35 of 35 cells finite. The word's weighting independence says only that the ratio is far below 0.5 everywhere; the ratio is ≤ 5.4e-4 in every cell, 1e3 to 1e7 below the bar.

**Each family's best fit: LOO and predictions** (windows 0.05, 0.1; Δ(3) for P is 0 for any p > 0). The measured Δ(3.02) = 2.2033045 (row 3.02, M 320); no row at 3.01.

| error model | window | family | K (j) | θ | LOO | Δ(3.02) | Δ(3.01) | Δ(3) |
|---|---|---|---|---|---|---|---|---|
| R | 0.05 | F | 8 | | 8.833e+04 | 2.203305 | 2.06460 | 1.9560 |
| R | 0.05 | L | 8 (3) | | 983.9 | 2.203305 | 2.06460 | 2.0272 |
| R | 0.05 | Q | 5 | 0.9436 | 1.558e+08 | 2.203305 | 2.06459 | 1.8667 |
| R | 0.05 | P | 6 | 0.0200 | 7.949e+09 | 2.203310 | 2.06453 | 0 |
| R | 0.1 | F | 8 | | 1.325e+09 | 2.203305 | 2.06460 | 1.9222 |
| R | 0.1 | L | 8 (1) | | 8.831e+06 | 2.203305 | 2.06460 | 2.1323 |
| R | 0.1 | Q | 4 | 0.7816 | 5.083e+11 | 2.203284 | 2.06450 | 1.8427 |
| R | 0.1 | P | 6 | 0.0200 | 1.233e+12 | 2.203267 | 2.06440 | 0 |
| C | 0.05 | F | 8 | | 15.07 | 2.203304 | 2.06459 | 1.9270 |
| C | 0.05 | L | 6 (1) | | 12.69 | 2.203305 | 2.06459 | 2.0692 |
| C | 0.05 | Q | 5 | 0.8375 | 8102 | 2.203307 | 2.06448 | 1.8514 |
| C | 0.05 | P | 6 | 0.0200 | 5.193e+04 | 2.203311 | 2.06402 | 0 |
| C | 0.1 | F | 8 | | 1.035e+06 | 2.203304 | 2.06443 | 1.8794 |
| C | 0.1 | L | 8 (1) | | 1915 | 2.203305 | 2.06459 | 2.0790 |
| C | 0.1 | Q | 5 | 0.7164 | 6.406e+07 | 2.203261 | 2.06351 | 1.8218 |
| C | 0.1 | P | 6 | 0.0341 | 8.242e+08 | 2.203174 | 2.06168 | 0 |
| S | 0.05 | F | 7 | | 2.272 | 2.203306 | 2.06454 | 1.8877 |
| S | 0.05 | L | 5 (1) | | 3.002 | 2.203305 | 2.06455 | 2.0119 |
| S | 0.05 | Q | 4 | 0.7500 | 636.5 | 2.203299 | 2.06402 | 1.8325 |
| S | 0.05 | P | 5 | 0.0269 | 4173 | 2.203287 | 2.06322 | 0 |
| S | 0.1 | F | 8 | | 2.015e+04 | 2.203293 | 2.06421 | 1.8619 |
| S | 0.1 | L | 8 (1) | | 8.351 | 2.203304 | 2.06454 | 2.0459 |
| S | 0.1 | Q | 5 | 0.6989 | 5.812e+06 | 2.203219 | 2.06314 | 1.8156 |
| S | 0.1 | P | 6 | 0.0383 | 9.779e+07 | 2.203031 | 2.06045 | 0 |

The LOO of P and Q here is the refit LOO (θ re-optimized on each deletion); F and L are linear, so their hat LOO is exact. The predictions at 3.01 agree to 1e-5 among F, L and Q's best (2.06459 to 2.06460 in C 0.05), so D 3.01 is interpolated, not extrapolated. Δ(3) is the extrapolation:

| family | min | max (spread over R, C, S × windows 0.05, 0.1; fit choices, not a bound) | primary cell (C, 0.05) |
|---|---|---|---|
| F | 1.8619 | 1.9560 | 1.9270 |
| Q | 1.8156 | 1.8667 | 1.8514 |
| L | 2.0119 | 2.1323 | 2.0692 |

Planted refit of F (window 0.05, model C, 100 draws; plant = best F, K 8), "bias" = mean refit − plant, "sd" = standard deviation of the refit over the 100 draws (excludes the choice of K and of family):

| D | plant | planted bias | estimator sd |
|---|---|---|---|
| 3.02 | 2.203304 | +3.0e-06 | 8.9e-08 |
| 3.01 | 2.064592 | −1.27e-04 | 2.3e-06 |
| 3 | 1.926963 | −6.14e-02 | 1.7e-04 |

(mm5, rows to 3.020: −1.8e-5, −6.8e-4, −0.066; the report: −1.9e-5, −4.7e-4, −0.029.)
Model choice is the larger uncertainty at D = 3. In window 0.05 (C) the F and L fits within 3× the best LOO span Δ(3) = 1.927 to 2.093 (7 models: F K 8; L j 1 K 6, 7; j 2 K 6, 7; j 3 K 7; j 4 K 7). The same count in S 0.05 includes an L fit (j 1, K 11) at Δ(3) = 30.03: LOO does not rule out absurd extrapolations. Extending K beyond mm5's 2 to 8 (supplement, window 0.05 C, double-double): F's LOO is minimal at K 8 (15.07; K 9: 318.8), so the cap is not binding there, but Δ(3) is still drifting up in K (K 6: 1.866, K 7: 1.899, K 8: 1.927, K 9: 1.931) and is unstable beyond (K 10: 2.167, K 11: 1.260, K 12: 2.547).

**Truncation of the rows shows the same drift in the data** (F and L, C 0.05, rows below D_cut removed; the word is finite at every cut): F's Δ(3) = 1.806 (3.032), 1.849, 2.194 (3.028, an outlier), 1.852, 1.853, 1.885 (3.022), 1.887 (3.020), 1.890, 1.892, 1.923 (3.014), 1.925 (3.0125); (`R7/trunc_table.md`).

**The power law, χ² at fixed p** (window 0.05; ε^p(a₀ + … + a_K ε^K), best K by LOO; `p2_pprofile.py`; a pure A ε^p, p free, fits p = 0.144 (C) with χ² 2.7e14):

| error model | p = 0.02 | p = 0.05 | p = 0.1 | p = 0.15 | 3.878 ε^0.15: χ², residual at D 3.031 / at D 3.01125 (data − curve) |
|---|---|---|---|---|---|
| R | 4.4e10 (K 6) | 4.1e11 (K 6) | 2.2e12 (K 6) | 6.6e12 (K 6) | 9.8e18, +0.0201 / +0.1059 |
| C | 2.0e4 (K 6) | 2.6e7 (K 3) | 5.1e6 (K 6) | 1.6e7 (K 6) | 1.9e17, +0.0201 / +0.1059 |
| S | 3.30 (K 6) | 292.5 (K 6) | 2194 (K 6) | 6682 (K 6) | 1.4e17, +0.0201 / +0.1059 |

(the K is the best by LOO, which is why p = 0.05 in C is above p = 0.1 there.) F's χ² in the same cell (C, 0.05, K 8) is 9.4 on 39 − 9 = 30 degrees of freedom.

## 5. Verdict-flip controls (mm5's controls2/CRITERIA.md B1 to B3, on today's table)

Command: `scripts/run_controls.sh` (6 runs, each exit 0), read by `scripts/flip_check.py` (exit 1). Truth = the pipeline's best fit of each window (model C): P, or the best of F, Q, L; noise σ_C·N(0,1), seeds 1 to 3; the same `part2.py real` and `planted` and the same rule.

| control | seed | word | cells finite / power / undecided | planted identification below 0.9 in the windows that give the class | bar |
|---|---|---|---|---|---|
| truth P | 1, 2, 3 | undecided, undecided, undecided | 2 / 11 / 2 each | window 0.2: P 0.31 (each seed) | FAIL (0 of 3 read power) |
| truth finite | 1, 2, 3 | finite ×3 | 15 / 0 / 0 each | none | PASS (3 of 3) |
| real rows | | finite | 15 / 0 / 0 | none | |

- mm5's controls2 result was: P 1 of 3 power, 2 undecided; finite 3 of 3. Same failure, same cause (window 0.2, where Q ties with P at small θ), now 0 of 3. The bar is not moved. B3 as registered: "finite" is not validated as a verdict by a control of the path that must flip it.
- What the controls do show (post hoc, not registered): no power-law control reads finite (0 of 3 words; 2 of 15 cells), and the real rows are unlike the P controls where the fits reach the noise. Window 0.05, model C, best LOO/n:
  real rows: finite 0.325 (L), P 1331. P-truth controls (seeds 1, 2, 3): P 0.040, 0.72, 0.64; the finite class 0.75, 0.91, 0.25. Finite-truth controls: finite 0.026, 0.057, 0.025; P 1.4e3 each.
  The real rows' P is 3 orders of magnitude worse than any P-truth control; their finite fit is 6 to 13 times worse than the finite controls' (the controls' plants are smooth best fits, so they are fit better than data are).
- mm5's follow-up said `--mutate noerr` cannot flip the verdict (a uniform σ cancels in the ratio). The check here: σ ≡ 1e-6 vs σ ≡ 1e-3, ratio agreement 4e-8 (window 0.05) to 2.9e-7 (0.2); the mutant σ ∝ ε changes the ratio by 0.11 to 2.4.

## 6. Blind check of the stored predictions (step 3)

The stored F fits: (a) mm5's rerun, raw `I1201-mm5/results/added/real_{R,C,S}.json` (2026-12-09 01:46 UTC; rows to D 3.020; the primary), (b) the report's, `I1200-sprite/results/p2` (2026-12-05 16:50 UTC). Neither was refit: `blind_check.py` evaluates the stored coefficients at the new D.
Dating: the 14 solve files were first pushed to the raw repository between 2026-12-09 16:40 UTC (3.019) and 2026-12-11 05:25 UTC (3.01125) (`R3/push_times.csv`), after both predictions; push time bounds a solve's end, not its start. The solves' own starting points (`R3/start_fields.csv`) are earlier iterates, the series continuation (3.019: start − final = −5.68e-5, the series difference) or a neighbour (3.013: −3.2e-6; 3.014: −2.9e-6), none equal to the stored F's miss at that D, and no predictor field (`Delta0`, `prev`, `quad`) is set in any of the 14 files.
"Spread" is max − min of F's prediction over R, C, S × windows 0.05, 0.1 of the same stored fits (a spread over fit choices, not a bound); ÷ σ_R, σ_C, σ_S are the row's error of each kind.

| D | M | measured Δ | F − meas | ÷ spread | ÷ σ_R | ÷ σ_C | ÷ σ_S | measured inside the stored fits' range | report's F ÷ its spread |
|---|---|---|---|---|---|---|---|---|---|
| 3.01125 | 320 | 2.08414967 | -5.08e-05 | -0.21 | -5.1e+05 | -8.88 | -0.089 | no | -2.18 |
| 3.0115 | 320 | 2.08796986 | -4.46e-05 | -0.20 | -4.5e+05 | -8.32 | -0.083 | no | -2.16 |
| 3.012 | 320 | 2.09552407 | -3.43e-05 | -0.19 | -3.4e+05 | -7.31 | -0.073 | no | -2.13 |
| 3.0125 | 320 | 2.10296644 | -2.63e-05 | -0.17 | -2.6e+05 | -6.42 | -0.064 | no | -2.06 |
| 3.013 | 320 | 2.11030049 | -2.01e-05 | -0.15 | -2.0e+05 | -5.63 | -0.056 | no | -1.96 |
| 3.0135 | 320 | 2.11752966 | -1.54e-05 | -0.14 | -1.5e+05 | -4.94 | -0.049 | no | -1.86 |
| 3.014 | 320 | 2.12465725 | -1.17e-05 | -0.12 | -1.2e+05 | -4.32 | -0.043 | no | -1.77 |
| 3.0145 | 320 | 2.13168646 | -8.81e-06 | -0.11 | -8.8e+04 | -3.77 | -0.038 | no | -1.68 |
| 3.015 | 320 | 2.13862036 | -6.62e-06 | -0.10 | -6.6e+04 | -3.28 | -0.033 | no | -1.59 |
| 3.0155 | 320 | 2.14546187 | -4.94e-06 | -0.09 | -4.9e+04 | -2.85 | -0.028 | no | -1.51 |
| 3.016 | 320 | 2.15221381 | -3.66e-06 | -0.08 | -3.7e+04 | -2.46 | -0.025 | no | -1.43 |
| 3.017 | 320 | 2.16545964 | -1.96e-06 | -0.06 | -2.0e+04 | -1.79 | -0.018 | no | -1.28 |
| 3.018 | 320 | 2.17837801 | -9.97e-07 | -0.04 | -1.0e+04 | -1.26 | -0.013 | no | -1.14 |
| 3.019 | 320 | 2.19098735 | -4.75e-07 | -0.03 | -4.7e+03 | -0.84 | -0.008 | yes | -1.00 |

- A1 (|F − measured| ≤ the stored spread at all 14 D): mm5's fits PASS (largest 0.21); the report's FAIL at all 14 (1.0 to 2.2).
- A2 (F − measured negative at ≥ 12 of 14): PASS for both (14 of 14).
- Shift control (+1e-4 on every measured value): the largest |diff ÷ σ_C| over families rises 75.0 → 194.1 (mm5's fits); fires.
- In σ_C units the stored F is wrong by 8.9 at 3.01125, in σ_S units by 0.09: whether the stored fit "agrees" depends on which error is believed. The F family's own prediction for Δ was too low at every D, never too high.
- The stored P, Q, L at the new D (not bars): P −4.3e-4 to −1.0e-5 (÷ spread −0.16 to −0.03), Q −1.6e-4 to −2.3e-6, L −4.7e-5 to −9.8e-7 (mm5's rerun); the report's L is off by +2.6e-2 at 3.01125 (÷ spread +1.00).
- Stated values (D 3.01): the report said 2.06419, mm5's rerun 2.06450; today's fits give 2.06459 (F, L), 2.06448 (Q): the stated values were 4.0e-4 and 9e-5 below today's fits.
- Supplement: the planted bias at each new D (F plant = mm5's best F on mm5's 52-row table, 100 draws, sd 1e-6 to 1e-7) is −4.5e-4 (3.01125) to −2.7e-5 (3.019); the actual miss is 0.113 to 0.017 of it (`R3/blind_planted_bias_mm5.txt`). The planted bias overstates the real miss by a factor 9 to 60 there; it is not a bound and not a correction.

## 7. The decisive D (steps 3 and 4)

**(a) mm5's rule, today's rows.**
- Pairwise ε* (F vs P best fits differ by ≥ 1e-5): at the data's edge (ε 0.01125) in 5 of 6 cells (R 0.05: 0.01112). The planted check at ε* now passes (z ≥ 10 in F plants 1.00, P plants 1.00; mm5: 0.00 and 1.00, a failure).
- One extra point of error 1e-6 (300 draws per truth), windows 0.05 and 0.1: F / P / Q identification is 1.00 / 1.00 / 1.00 at every ε_x of 0.01, 0.009, 0.008, 0.0075, 0.007, 0.006, 0.005, 0.004, 0.003, 0.002. The monotone rule returns the grid's first point, 0.01 (D 3.010), which is the edge of the grid I registered, not a threshold. With no extra point the identification is already 100 %.

**(b) Cutting today's rows (Addendum A; planted identification, model C, 100 draws, `R7/trunc_table.md`).** D_cut = the lowest D kept.

| D_cut | rows | n (0.05) | window 0.05 F / P / Q | window 0.1 F / P / Q | cell C 0.05 | F Δ(3) / L Δ(3), C 0.05 | all ≥ 90 % at 0.05 |
|---|---|---|---|---|---|---|---|
| 3.032 | 45 | 18 | 0.62 / 0.06 / 0.72 | 1.00 / 1.00 / 1.00 | finite | 1.806 / 1.777 | no |
| 3.030 | 47 | 20 | 0.65 / 0.37 / 0.67 | 1.00 / 1.00 / 1.00 | finite | 1.849 / 1.863 | no |
| 3.028 | 48 | 21 | 0.79 / 0.49 / 0.61 | 1.00 / 1.00 / 1.00 | finite | 2.194 / 1.909 | no |
| 3.026 | 49 | 22 | 0.77 / 0.35 / 0.70 | 1.00 / 1.00 / 1.00 | finite | 1.852 / 1.999 | no |
| 3.024 | 50 | 23 | 0.76 / 0.57 / 0.99 | 1.00 / 1.00 / 1.00 | finite | 1.853 / 2.001 | no |
| 3.022 | 51 | 24 | 1.00 / 0.81 / 1.00 | 1.00 / 1.00 / 1.00 | finite | 1.885 / 0.494 | no |
| 3.020 | 52 | 25 | 1.00 / 0.93 / 1.00 | 1.00 / 1.00 / 1.00 | finite | 1.887 / 2.006 | **yes** |
| 3.018 | 54 | 27 | 1.00 / 0.92 / 1.00 | 1.00 / 1.00 / 1.00 | finite | 1.890 / 2.064 | **yes** |
| 3.016 | 56 | 29 | 1.00 / 0.35 / 1.00 | 1.00 / 1.00 / 1.00 | finite | 1.892 / 2.065 | no |
| 3.014 | 60 | 33 | 1.00 / 0.98 / 1.00 | 1.00 / 1.00 / 1.00 | finite | 1.923 / 2.066 | **yes** |
| 3.0125 | 63 | 36 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | finite | 1.925 / 2.067 | **yes** |

- T2 (registered): the largest D_cut such that it and every smaller cut pass is **3.014** (ε 0.014); the first single pass is 3.020 (P 0.93, mm5's table), with 3.018 passing and 3.016 failing (P 0.35: the P plant there, K 6 at p = 0.020, is read power in 35 of 100 draws, undecided in 48). P's identification is erratic between 0.35 and 1.00 for D_cut from 3.016 to 3.024. Window 0.1 passes at every cut, but its cells are misfit (C 0.1 LOO/n 41.6), so it compares two misfits and does not identify.
  The spread over fit windows of the decisive D is therefore "D 3.014 (window 0.05, stable) to at least D 3.032 (window 0.1, not a noise-level fit)".
- Robustness (Addendum B, written after the table was read; `R7/rob/`): the same cuts with 300 draws give P = 0.63 (3.024), 0.82 (3.022), 0.92 (3.020), 0.91 (3.018), **0.36 (3.016)**, 1.00 (3.014); F and Q agree to 0.07 or better. The 100-draw rates differ from them by at most 0.06, so the dip at 3.016 is the plant, not sampling noise
  (P plant K 6, p = 0.020 at its bound, LOO 9782: 107 power, 56 finite, 137 undecided of 300). The registered reading (100 draws) is unchanged: stable from D 3.014, first single pass 3.020.
- T3 controls: (a) `planted --window 0.05` on the report's table gives 0.65 / 0.24 / 0.79, the report's exactly (exit 0; differences 0.0). (b) the D_cut 3.032 table gives 0.62 / 0.06 / 0.72, within 0.03 / 0.18 / 0.07 of it (bar 0.2): passes, P near the bar.
- Retrospectively: the report's rows (to 3.031) could not identify; mm5's rows to 3.020 just did (P 0.93, a 100-draw rate, binomial sd 0.03); today's rows do with margin from 3.014.

**(c) What a lower D would do for Δ(3) (supplement, not mm5's rule; `scripts/delta3_point.py`).** Plants = the best F (K 8, Δ(3) 1.927) and the best L (K 6, j 1, Δ(3) 2.069) of window 0.05, model C; noise σ_C; one extra point of error 1e-6 at ε_x; the F and L families (K by LOO, j by LOO) refit on 100 draws.

| truth (plant's Δ(3)) | extra point | best-LOO finite family is the truth's | best-LOO fit: Δ(3) bias / sd | F-refit: bias / sd | L-refit: bias / sd |
|---|---|---|---|---|---|
| F (1.9270) | none (rows as they are) | 97 % | -0.0584 / 0.0173 | -0.0614 / 0.0002 | +0.0398 / 0.0001 |
| F (1.9270) | ε_x 0.01 (D 3.0100) | 0 % | +0.0985 / 0.0004 | -0.0538 / 0.0001 | +0.0985 / 0.0004 |
| F (1.9270) | ε_x 0.0075 | 0 % | +0.1018 / 0.0002 | -0.0471 / 0.0000 | +0.1018 / 0.0002 |
| F (1.9270) | ε_x 0.005 | 0 % | +0.1018 / 0.0002 | -0.0393 / 0.0000 | +0.1018 / 0.0002 |
| F (1.9270) | ε_x 0.0025 (D 3.0025) | 0 % | +0.0943 / 0.0001 | -0.0288 / 0.0000 | +0.0943 / 0.0001 |
| L (2.0692) | none (rows as they are) | 7 % | -0.1966 / 0.0258 | -0.2037 / 0.0002 | -0.1025 / 0.0002 |
| L (2.0692) | ε_x 0.01 | 100 % | -0.0432 / 0.0004 | -0.1959 / 0.0001 | -0.0432 / 0.0004 |
| L (2.0692) | ε_x 0.0075 | 100 % | -0.0371 / 0.0003 | -0.1885 / 0.0000 | -0.0371 / 0.0003 |
| L (2.0692) | ε_x 0.005 | 100 % | -0.0307 / 0.0002 | -0.1786 / 0.0000 | -0.0307 / 0.0002 |
| L (2.0692) | ε_x 0.0025 | 100 % | -0.0229 / 0.0001 | -0.1618 / 0.0000 | -0.0229 / 0.0001 |

Reading (a plant-dependent simulation, not a bound): F and L are told apart only by the rows themselves when the truth is F (97 %) but not when it is L (7 %); one point of error 1e-6 makes the LOO pick L whatever the truth is (an extrapolation test of a single row), and a wrong-family refit is off by about 0.1 in Δ(3). The sd is small and the bias large: the uncertainty in Δ(3) is the model, not the noise.
Even at D 3.0025 the right family's refit is low by 0.023 to 0.029. So a closer D narrows the verdict's margin little (already 100 %) and the Δ(3) estimate slowly; it would not by itself fix Δ(3) to better than a few hundredths, and not at all to 0.1 without fixing the form of the correction (t5's comment: the solvability condition at D = 3).

## 8. Checks, controls and exit codes (each can fail)

Full output of the quick ones is in `CHECKS.txt` (`scripts/final_checks.sh`); the heavy runs' exit codes are in `R2/added/exit_codes.txt` (12 jobs), `R4/added/exit_codes.txt`, `R5/exit_codes.txt`, `R7/exit_codes.txt` (33 jobs): all 0.

| check | command (in `scripts/`) | exit | deciding lines |
|---|---|---|---|
| R1 sprite-mode table = the report's, byte for byte | `cmp tables/delta_table_sprite.csv .../I1200-sprite/results/delta_table.csv` | 0 | no output; `build_table.py --mode sprite` exit 0 |
| R1 series mutant must fail | `build_table.py --mode added --mutate series` | 1 (must be nonzero) | `series_at FAILED (D0 3.0475, M 512, kmax 8, mutate True)` |
| R1 `part2 real` reproduces the report | `compare_real.py R1/real_C_sprite.json .../p2/real_C.json` | 0 | `TOTAL failures: 0` (46 ok) |
| R1 control: the same against the report's swap mutant | `compare_real.py ... real_C_mut_swap.json` | 1 (must be 1) | `TOTAL failures: 44` |
| R1 planted reproduction | `part2.py planted --window 0.05` on the report's table | 0 | F 0.65 P 0.24 Q 0.79 = the report's, difference 0.0 |
| R2 identification ≥ 90 % per truth and window | `run_planted.sh` | 0 (12 jobs) | all 15 rates 1.00 (§3) |
| R3 blind A1, A2 (mm5's fits) | `blind_bars.py R3/blind_mm5.json R3/blind_mm5_shift.json` | 0 | `A1 ... rows over the spread = 0 -> PASS`; `A2 ... negative at 14 -> PASS` |
| R3 shift control | same | 0 | `shift control: max \|diff/sigma_C\| 74.98 -> 194.1 -> PASS (raised)` |
| R3 blind A1 (the report's fits) | `blind_bars.py R3/blind_report.json ...` | 1 | `rows over the spread = 14 -> FAIL` |
| R4 swap raises both LOO ≥ 10× | `controls_check.py R4/added` | 0 | window 0.05: finite ×2.64e+14, power ×6.16e+10; window 0.1: ×1.8e+13, ×3.91e+07: PASS |
| R4 noerr: same word; ratio agrees with σ ≡ 1e-3 to 1e-3 | same | 0 | `verdict finite (real finite); ratio(1e-6)/ratio(1e-3) - 1 = 3.99e-08` and `5.04e-08`: PASS |
| R4 control of that check (swap file = unmutated real_C) | `controls_check.py pilot/ctrlmut` | 1 (must be 1) | `failures: 2` |
| R5 flip controls B1 | `flip_check.py R5 R4/added` | 1 | truth P: `0 of 3 seeds read 'power'  bar 3 of 3: FAIL`; truth finite: `3 of 3 ... PASS` |
| T2/T3 | `trunc_table.py R7` | 0 | `T2: ... 3.014`; D_cut 3.032 row 0.62/0.06/0.72 |
| independent recomputation, registered tolerances (LOO 1e-6 relative, predictions 1e-8) | `indep_check.py tables/delta_table_added.csv R4/added/real_C.json 0.05` | **1** | F: LOO 15.067917 vs 15.068177 (1.7e-5), prediction difference 9.3e-09: FAIL; L: 1.1e-5, 1.6e-08: FAIL; P and Q PASS |
| the same, floor of one design rounding (post hoc) | same | | rounding the exact design by 2⁻⁵³ moves F's LOO by 2.4e-05 and predictions by 2.3e-08; L's by 6.7e-06 and 1.6e-08: both within 3× of that; Δ(3) from mpmath F 1.926963, L 2.069231 |

The independent recomputation (mpmath, 60 digits, no `fitlib`, `la` or numpy in the fits) shares the table, σ_C, the model definitions and the stored θ of P and Q. The registered tolerances were too tight for conditions of 1e10 to 1e11 (the float64 design matrix is rounded before the double-double solve); I added the floor after seeing the miss and say so here. The quoted LOO and Δ(3) are good to about 2e-5 relative and 2e-8 absolute.

## 9. What each quoted number is

- ratios and LOO: leave-one-out scores in units of the row's σ² (model named); σ_R a resolution change (floor 1e-10 where one M is stored: not measured below D 3.022); σ_C 1 % of the series difference (an inference calibrated at D 3.031 to 3.038); σ_S the whole series difference (a truncation, not a solver error).
- "spread": min to max over fit choices (R, C, S × windows 0.05, 0.1 [× F, Q, L]); not a bound and not a standard error.
- "planted bias", "estimator sd": mean and standard deviation of a refit over 100 noise draws around one plant (the real best fit); simulations of selection, not bounds, and they depend on the plant.
- identification rates: counts out of 100 (300 for the extra-point grid); binomial sd about 0.03 near 0.9.
- "stated" and "stored" predictions: the coefficients in `real_*.json` of the report and mm5, evaluated, never refit.
- No rigorous enclosure appears in this task.

## 10. Where the task's premise or mm5's description disagreed with the files

1. The tilted table has no err or err-kind column (§2); the three kinds are mm5's, built from the M change and the series.
2. mm5's rule gives no usable "next D" any more: the rows already identify (100 %), the extra-point rule returns the edge of its grid, and the pairwise ε* is at the data's edge (§7a). The decisive D is therefore given from the truncation of the rows (D 3.014 stable, D 3.020 first pass).
3. `PROTOCOL.md` writes p, q < 1.5; `part2.py` and Amendment 4 use 1.2. I used the code's.
4. The issue text's "Δ(3) ≈ 1.7" and mm5's 1.887 (F) are below today's 1.927 (F), 2.069 (L): every update has moved Δ(3) up (1.848, 1.887, 1.927).
5. mm5's `summary.py` hard-codes the data's smallest ε; `summary_today.py` takes it as an argument.
6. mm5's control A1 missed its 1e-6 bar at 2.7e-5 (windows 0.05, 0.1); here it passes at 2.9e-7 worst (the float64 θ search differs between platforms).
7. In the verdict-flip controls window 0.2 sets the failure for P (0.31 for every seed); the real rows' own P plant at window 0.2 is identified at 100 %, but that plant is a different curve (K 5, p 0.061).
8. The P family sits at its lower bound p = 0.02 in R 0.05 and C 0.05 (and R 0.1): the "power law" compared is a nearly flat curve. Where a pure ε^p is fit (p free, no corrections) it takes p = 0.144 (C) and fits with χ² 2.7e14.
9. 12 of the 15 cells' finite fits are misfits (LOO/n ≥ 25): the cell words there compare two misfits (mm5's A3 finding stands). Only 3 cells are at the noise level.
10. LOO does not guard extrapolation to D = 3: F and L models with LOO within 3× of the best differ at Δ(3) by 0.17 (C 0.05) and by up to 28 (S 0.05, L j 1 K 11).

## 11. Proposed text for the README (not edited; for t5's review)

> Below D 3.043 the tilted-chart rows (D 3.01125 to 3.043, M 320 and 384) are fit by four families of Δ(ε), ε = D − 3: Σ b_k ε^{k/2}, ε^p(a₀ + …), Δ₀ + ε^q(…) and the first with one ε^{j/2} ln ε term. The finite-limit families fit the rows at the noise level where a power law ε^p with p ≥ 0.02 does not
> (χ² 2×10⁴ against 9 on 39 rows, model C), and Ecker et al.'s 3.878 ε^0.15 lies 0.106 below the measurement at D 3.01125; the local exponent (D − 3)Δ′/Δ falls to 0.083 at D 3.011375 and does not level off. The verdict word "finite" does not survive its own power-law control (the rule's P plant is not identified at window 0.2), so it is numerical evidence for a finite limit, not a proof. Δ(3) is not measured: the families give 1.82 to 2.13, and their planted refits are biased low by 0.03 to 0.2. [^n]
>
> [^n]: `I1201-<folder>/REPORT.md`; method: raw `I1200-sprite/PROTOCOL.md` Part 2 and `I1201-mm5/`.

## 12. Open

- Δ(3): to pin it below 0.1 the form of the correction is needed (t5's Δ₃ + b√ε + cε with its solvability condition), not a lower D.
- The verdict-flip control for "power" fails on rule design (P/Q at window 0.2). A fix is a change to the rule's windows or families, which is mm5's to decide; I changed nothing.
- R's resolution floor below D 3.022 is unmeasured; an M 384 row at D 3.012 or 3.016 would measure it (the extrapolated change, 1e-6, is the size of σ_C there).
