# I1201 (sprite t5, 2026-12-11): criteria, written before any fit of today's table

Written 2026-12-11 06:58:34 UTC (file mtime from `stat`; the clock, not a guess), before `part2.py` was run on any table of today
(a timing pilot of window 0.7 on the report's old table, `R1/pilot_real_C_0.7.json`, followed it). What was run before this file:
`build_table.py` (tables only, no fit; `scripts/build_tables.sh`), and `hp/lowD_logslope.py` (difference quotients of the stored
rows, no fit). Worktree `~/w1201b` at main 780432ea; raw output `~/out1201b`.

Task: t5's first step on #1201 (the issue text and its comments are in `TASK.md`). The pipeline is mm5's, `solver/lowd_law/`
(in main), unchanged. Rules come from raw `I1200-sprite/PROTOCOL.md` (Part 2 and Amendments 3 and 4), raw `I1201-mm5/README.md`
and `I1201-mm5/controls2/CRITERIA.md`.

## 1. Unchanged from mm5

| item | rule |
|---|---|
| windows | rows with ε = D − 3 ≤ ε_max, ε_max ∈ {0.05, 0.1, 0.2, 0.4, 0.7} (the scale of the design is ε_max) |
| models | F_K: Σ_{k=0..K} b_k ε^{k/2}, K = 2..8; P_K: ε^p Σ_{k=0..K} a_k ε^k, K = 0..6, p ∈ (0.02, 1.2); Q_K: Δ₀ + ε^q Σ_{k=0..K} a_k ε^k, K = 0..5, q ∈ (0.05, 1.2); L_{K,j}: F_K + c ε^{j/2} ln ε, K = 2..8, j = 1..4. A family needs n − p ≥ 3 |
| score | hat-matrix leave-one-out, mean of ((y_i − ŷ_−i)/σ_i)², theta fixed at the full-data value; exact LOO by row deletion in double-double for the real fits; the nonlinear families' real-data score is the refit LOO (theta re-optimized) |
| finite limit | best of F, Q, L; power law: best of P |
| cell word | finite if LOO(finite) ≤ 0.5 LOO(P); power if LOO(P) ≤ 0.5 LOO(finite); else undecided |
| cells | R, C, S × the 5 windows = 15 |
| error models | R = max(\|M change\|, 1e-10); C = max(R, 0.01 \|Δ − Δ_series\|); S = max(R, \|Δ − Δ_series\|); Δ_series the M 512 series at D₀ 3.0475, k ≤ 8 (`hp/i1153/series_at.py`) |
| weightings | the 3 error models and, on model C, σ ≡ 1e-6, σ ≡ 1e-3, σ ∝ ε, σ ∝ 1/ε (`--mutate noerr`, `sigpow:0:1e-3`, `sigpow:1:1e-6`, `sigpow:-1:1e-6`) |
| verdict word | "finite limit" or "power law" only if ≥ 10 of the 15 cells give the class and the planted identification (model C) of every truth family of that class (F, Q for finite; P for power) is ≥ 90 % in each window in which ≥ 2 of the 3 error models give the class; else "undecided" |
| planted identification | per window, truths F, P, Q = the real-data LOO-best fit of the family in that window (model C), noise N(0, σ_C²) on the real ε grid, 100 draws, whole selection rerun in float64; rate at which the cell word equals the truth's class |
| decisive ε, pairwise | ε* = largest ε below the data's smallest ε with \|F − P\| ≥ 1e-5 (best F and P of the cell); planted check: z ≥ 10 in ≥ 80 % of the plants, else failed |
| decisive ε, with a point | one extra point of error 1e-6 at ε_x (value truth + N(0, 1e-12)), windows 0.05 and 0.1, model C, plants F, P, Q; the next decisive D is 3 + the largest ε_x such that every grid point at or below it identifies F, P and Q at ≥ 90 % (mm5's monotone rule, `summary.py`) |
| tables | `added` (primary): the report's 45 rows plus every tilted D the report did not have; `current` (sensitivity): the current best row at every D. Both from `build_table.py`. D is read as the double that the tilted solve took (the JSON's `D` is a float; ε = float(D) − 3.0 is exact) |
| fits | every quoted real-data fit and every exact LOO through `solver/proof/la.py` (double-double rounded once); the θ scan and the planted bulk in float64 QR, as mm5 |
| seeds | the code's (7000, 9000, 12000, 15000, controls2: 1000·seed + window index, seeds 1 to 3) |

## 2. Where I could not recover mm5's rules exactly

1. PROTOCOL.md writes p ∈ (0.02, 1.5) and q ∈ (0.05, 1.5); `part2.py` and Amendment 4 use 1.2. I use the code's 1.2 (what mm5's numbers were made with).
2. PROTOCOL.md's control (c) says `--mutate noerr` "must become undecided". mm5 showed the verdict is invariant to a uniform σ by construction (RESULTS2.md §1); I register
   the invariance (verdict word unchanged, ratio within 1e-3) as the control, not the old sentence.
3. mm5's finer extra-point runs (`withpoint2`, `withpoint3`) were run with command lines that no file records. The grid and the number of draws of today's runs
   are written in §4 below, not copied.
4. mm5's runs were made on a Mac (numpy/multidouble of `venv-md680`); here Linux x86-64, numpy 2.5.4, scipy 1.18.1, python 3.14.4. The float64 θ search can differ in the last
   digits; the tolerances of the reproduction control (§3, R1) are mm5's own (verdict, K and predictions exact to 1e-9; Q's θ to 1e-7; LOO to 1e-3 relative).
5. mm5's `summary.py` hard-codes ε_max = 0.0199 of the data's smallest ε for the rerun; today's smallest ε is 0.01125. I add `solver/lowd_law/summary_today.py`, which calls
   `summary.report` with the new value and changes nothing else.
6. "Each row with its err and err kind" (t5): the tilted table has no err column; the error kinds are mm5's R (resolution change, floor 1e-10), C and S (series difference), as in §1.

## 3. Order of work and the checks (each can fail)

R1. Reproduction on this machine: `build_table.py --mode sprite` must give the report's `delta_table.csv` byte for byte (done: `scripts/build_tables.sh`; its `--mutate series` must exit nonzero); `part2.py real --windows 0.05,0.1 --errmodel C`
    on that table must give the report's `real_C.json` windows 0.05 and 0.1 (verdict, best K of F, P, L, predictions at 3.02, 3.01, 3 to 1e-9 for F, P, L; Q's θ to 1e-7; LOO to 1e-3 relative).
    A miss is reported and the run goes on with the difference named.
R2. Planted first: `part2.py planted` for the 5 windows (model C, 100 draws), `plantedP` at p = 0.1 and 0.15 (windows 0.05, 0.1, 0.2), the verdict-flip controls of controls2/CRITERIA.md B1–B3 (truths P and finite, seeds 1–3, noise σ_C) on today's table,
    and `part2.py selftest`. The real-data cell words are not read until these are done. (`planted` fits the real rows inside to make its truths; its output has the truths' fits and the confusion table, not the verdict of the real cell.)
    - identification bar: ≥ 90 % per truth family and window (PROTOCOL);
    - flip-control bar (controls2 B1): truth P reads "power" and truth finite reads "finite", on each of 3 seeds. mm5's result: P 1 of 3, finite 3 of 3. I report mine beside it and do not reinterpret the bar.
R3. Blind: `blind_check.py` with the stored fits of (a) mm5's rerun, raw `I1201-mm5/results/added/real_{R,C,S}.json` (2026-12-09, rows to D 3.020: the primary), and (b) the report, raw `I1200-sprite/results/p2` (2026-12-05), at every D < 3.020 of today's table (14 rows, 3.01125 to 3.019).
    Primary quantity: F, window 0.05, model C. Differences in units of the stored spread (F's prediction range over R, C, S × windows 0.05, 0.1) and of σ_R, σ_C, σ_S of the row.
    - bar A1 (can fail): \|F − measured\| ≤ the stored spread at all 14 D; bar A2: the sign of F − measured is the sign of the planted selection bias (negative; mm5 and the report) at ≥ 12 of 14 D;
    - control: `--mutate shift` (+1e-4 on every measured value) must raise the largest \|diff/σ_C\|.
    - the data's age: the raw commit time of each new row's solve file, from `git log` of the raw repository; a row pushed before the stored fit's commit is marked not blind.
R4. Real data, today's table `added` (primary) and `current` (sensitivity): `part2.py real` for R, C, S (all five windows), the 4 extra weightings, `planted` per window, `extra`, `withpoint`, `plantedP`, `pprofile`.
    - `--mutate swap` on model C, windows 0.05 and 0.1: the finite LOO and the power LOO must each rise by a factor ≥ 10;
    - `--mutate noerr`: the verdict word must not change (invariance), and the ratio moves by < 1e-3;
    - all other controls of mm5's `run_all.sh` as they are.
R5. Output: the verdict word per cell and per weighting; Δ(3) by F, Q, L (primary cell C 0.05, and the spread over R, C, S × windows 0.05, 0.1); the planted selection bias and estimator sd at D 3.02, 3.01, 3;
    the next decisive D with its spread over windows (0.05, 0.1) and the pairwise ε* over R, C, S × (0.05, 0.1). A premise that the data contradict (for example "the local exponent falls to 0.083") is stated, not smoothed.

## 4. Today's grid for the decisive-D run (written before it is run)

`part2.py withpoint --window W --errmodel C --nreal 300 --eps_x 0.01,0.009,0.008,0.0075,0.007,0.006,0.005,0.004,0.003,0.002` for W = 0.05, 0.1. Pilot first (the hardest case: window 0.05, `--nreal 3`, one ε_x) for timing.
The data's smallest ε is 0.01125 (D 3.01125), so every ε_x of the grid is below the data.

## 5. What each ± will be

- σ_R: a resolution change (M 320 vs M 384, or the floor 1e-10 where only one M is stored). Not a bound.
- σ_C, σ_S: 1 % and 100 % of the difference from the M 512 series, which is the series' truncation, not the solver's error (calibration of 1 % at D 3.031 to 3.038 only; the new rows are outside it, and I list the series' own tail estimate beside the difference).
- "spread" over fit choices: min to max over R, C, S × windows 0.05, 0.1, not a bound. "estimator sd": the standard deviation of the refit over 100 plants of one truth. "planted bias": the mean refit minus the plant. Rigorous enclosures: none in this task.

## Addendum A (written 2026-12-11 07:56 UTC by the clock (`date -u`), after R1, R2, R3 and the real and decisive-D runs of the primary table `added`; before the runs below)

Reason. mm5's decisive-D rule (one extra point of error 1e-6 at eps_x) is saturated by today's rows: the planted identification at window 0.05 is
already 100 % (F, P, Q) with the rows to D 3.01125, so the grid's first point (0.01) passes and the rule's "next D" is only the grid's edge. The issue's
question (the largest eps that is still decisive) is answered more directly by cutting today's actual rows. This is not mm5's rule; it is a supplement.
- T1. For D_cut in {3.0125, 3.014, 3.016, 3.018, 3.020, 3.022, 3.024, 3.026, 3.028, 3.030, 3.032}: the table `added` with the rows D < D_cut removed (all rows above kept, sigma columns as they are).
  On each: `part2.py planted` for windows 0.05 and 0.1 (model C, 100 draws, the rule's plants), and `part2.py real --errmodel C --windows 0.05,0.1` (the cell words).
- T2. Bar: the decisive D_cut is the largest D_cut (the first reached by the march) with identification >= 90 % for F, P and Q in window 0.05, with every smaller D_cut also passing. The window-0.1 value is the
  spread over fit windows. The bar can fail: the report's rows (to D 3.031) gave 65 / 24 / 79 %.
- T3 (controls). (a) `part2.py planted --window 0.05` on the report's table (`delta_table_sprite.csv`) must reproduce the report's stored `planted_0.05_C.json` (F 0.65, P 0.24, Q 0.79) to within 0.05 per
  family (the draws are seeded; a platform difference in the float64 theta search can move a rate by a few draws). (b) the D_cut = 3.032 table, which is the report's rows plus one, must give rates
  within 0.2 of those. A miss is reported as a failure of the truncation to reproduce the report.
Other supplements (not mm5's rule, labelled as such in the report): `scripts/kscan.py` (F and L with K up to 12, the family range extended), `scripts/delta3_point.py` (an extra point's effect on the
estimate of Delta(3), F and L plants), `scripts/indep_check.py` (mpmath recomputation of the primary cell's fits; its registered tolerance was LOO 1e-6 relative and predictions 1e-8; it failed at cond 1e10 to 1e11
for F and L, and a floor from one rounding of the design was added after seeing the miss), `scripts/blind_planted_bias.py` (the stored F's miss against the planted bias).

## Addendum B (written 2026-12-11 08:13 UTC by the clock, after the truncation table was read)

The P rate of the truncation is erratic (0.93 at D_cut 3.020, 0.35 at 3.016, 0.98 at 3.014). To see whether that is binomial noise of 100 draws or the plant: `part2.py planted --window 0.05 --nreal 300`
at D_cut 3.024, 3.022, 3.020, 3.018, 3.016, 3.014 (`scripts/run_trunc_rob.sh`, `R7/rob/`). No bar: reported next to the 100-draw rates. A cut counts as passing for the T2 reading only on the 100-draw rates as registered;
if the 300-draw rates disagree with the 100-draw ones by more than 0.1 at a cut, the report says so.
