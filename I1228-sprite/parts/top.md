# #1228: which direct solves in D 67.8–216 cut the formula's gap error (desk task)

Written by the sprite agent (Sonnet 5.5) for t5, 2026-12-05 20:44 to about 22:20 UTC. Desk work only: no solve, no hp build; nothing committed, pushed or posted; `~/w1228` is unchanged (`git status` clean).

Environment: `~/venv/bin/python` 3.14.4, python-flint 0.9.0, numpy 2.5.4. Code: main 583f1b1b (`hp/formula_cut_fit.py`, `hp/formula_cut_refit.py`, `hp/data/ladder_fit_real22.json`, `hp/data/delta_all.csv`,
`delta_dd*.csv` are byte-equal to the A7 data commit b540c8c9e: `git diff --stat b540c8c9e HEAD -- <those>` is empty). Raw data: `~/raw1228` (blobless sparse clone of choptuik-large-d-raw at 5d059897: I1206-mac, I1177-win2, T138-win2, I1220-win2; T81 read by `git ls-tree` only).
My scripts and outputs: `~/out1228` (`scripts/`, `step1/`, `step2/`, `step4/`). Appendix C maps every number to its file and command.

## What each error bar and spread is

| quantity | what it is |
|---|---|
| `err_sum` (sigma of a direct row) | a first-order bound (`err_resid`) plus estimators (`err_tail`), the disagreement of independent computations (`err_xcheck_M`, empirical) and measured discretization changes; `err_xcheck_horizon` and `err_xcheck_machine` are missing for the four new rows. Not a confidence interval |
| K 56 − K 48 (and K 64 − K 56) | a spread over fit choices: the difference of two fits to the same rows. Not a bound, and blind to a bias the two share |
| miss, LOO miss (step 3) | formula minus a direct solve, with the solve's `err_sum` as its own error; an out-of-sample difference of two numbers |
| z (step 3) | miss divided by the formal predictive sigma sqrt(sigma² (1 + v)) under the rows' sigmas |
| formal sigma (step 4) | sqrt(T^T N^-1 T) under the rows' sigmas: the fit's own statistical error if the rows' sigmas were right and the model were exact. Knows nothing about truncation |
| J (step 4) | max over the fine grid D = 67.8, 70, 72.5, ..., 215, 216 of the spread of two fits after adding synthetic rows. A design estimate, not a measurement |
| 256 against 1024 bits (E0) | a resolution change of the arithmetic, not of the physics |

## Verdicts

1. **Step 1: PASS, bit for bit.** `final_a7.py` on the sprite gives Delta_inf 1.643893745125357513722869, max |r|/sigma 0.8314446672585682, chi2/dof 0.022537138388627347, 1285 rows and all 49 coefficients equal to `I1206-mac/final`. Both controls fire (float D reader: max |r|/sigma 10784; the K 56 file).
2. **Step 2: the four rows fit.** With the four rows Delta_inf moves by +4.06e-25 at K 48 (0.43 E from the ladder value, inside E = 7.8e-25) and by −1.85e-26 at K 56. No row passes 3.5 sigma. K 56 takes the rows for free (chi2 +0.04); K 48 pays +15.2 and pushes old high-D rows by up to 1.3 sigma.
   K 56 − K 48 on D = 70 ... 240 falls in size from 1.2e-16 (D 70) and 1.3e-16 (D 80) to 6.8e-17 and 1.5e-17 (the sign flips), and is at most 4.2e-18 in size from D = 90 up (table in the results). At D 70 to 90 it is still 2.6e-18 to 6.8e-17, 50 to 1400 times an `err_sum`.
3. **Step 3: K 48 misses more than K 56 at every one of the four D.** A7-only K 48 misses (err_sum): 0.13 (D 206), 0.41 (196), 1.01 (187.5), 37.3 (150); K 56: 0.01, 0.04, 0.10, 6.2. The issue's 4.7e-20 and 1.25e-18 reproduce to 0.1%.
   Leave-one-out, the other three rows in: K 48 0.05, 0.14, 0.28 and **33.9** (z 3.76, above the 3.5 bar); K 56 0.02, 0.05, 0.12, 4.19. At each D the solve lies on the K 56 side of K 48, beyond K 56: K 48's miss is 1.10 to 1.20 times (K 48 − K 56). K 64 is worse than K 56 (A7-only 206 err_sum at D 150).
4. **Step 4: the largest gap spread sits at the left end (D 67.8 to 90), and a single new row helps there or not at all.** A7: max |K 56 − K 48| 1.40e-16 (D 75); with the four rows 8.4e-17 (D 67.8); 9.2e-17 with D 179.5 and D 180 added as synthetic rows.
   One added row lowers J only for D ≤ 92 (and by about 1% at D 151 to 154); the best is the lowest stored state (D 72.8: ×2.8, D 74: ×2.3, D 80: ×1.4, D 90: ×1.05). Every other candidate raises it: D 93 to 150 by 0.7% to 39% (a row there pins K 56 locally and it bends harder at the edge), D ≥ 155 by 0.03% to 7%. D 179.5 and 180 do not lower it (adding them as synthetic rows takes J from 8.4e-17 to 9.2e-17). Sets act as units: the best 4-sets bring J from 9.2e-17 to 1.2e-18 (chain states only) or 4.7e-19 (with T81's states), the worse of two fit pairs and three synthetic values, each member's removal costs a factor 3 to 130.
5. **Recommendation (design estimate, not a measurement):** D 74.0, 78.0, 92.0, 120.0, then 125.0 (or D 72.8 if T81's state can start a solve). Details and alternatives below.
6. **Defects and amendments found on the way** (details in Appendix B and the discrepancy list): E0(b) as written fails on coefficients (the values are fine); the greedy search on J stalls, so I added an exhaustive search; `arb_mat.solve` at 512 bits returns a wrong K 48 fit with no exception (256 and 1024 are fine; audited); the K 56 − K 48 spread is not an order-to-order convergence estimate below D 140 (with the four rows K 64 − K 56 is 1.5 to 44 times larger at D 70 to 140).

## Recommendation: the next solves, in order

All five use stored `anm_pin3` states of `T138-win2/chain` (the layout of the chain starts of #1220 at D 206, 180, 150, 100). J is the largest |K 56 − K 48| (pair 1) or |K 64 − K 56| (pair 2) on the fine grid after adding synthetic rows of sigma 5e-20; the worse of the two pairs and of three synthetic values (the K 48 value, the K 56 value, their mean) is quoted as "robust J". Baseline: the A7 rows, the four new rows and synthetic D 179.5 and D 180 (robust J 9.2e-17 for pair 1, 6.3e-17 for pair 2).

| order | D | stored state | robust J after it, pair 1 / pair 2 | role |
|---|---|---|---|---|
| 1 | **74.0** | `T138-win2/chain/anm_pin3_D74.0000.npz` | 4.0e-17 / 3.6e-17 | the lowest chain-layout state; in 89% of the near-optimal chain 4-sets and 100% of the 5-sets |
| 2 | **78.0** (77 to 79) | `.../anm_pin3_D78.0000.npz` | 1.3e-17 / 1.5e-17 | a second row at the left end (value and slope there) |
| 3 | **92.0** (88 to 93) | `.../anm_pin3_D92.0000.npz` | 3.7e-18 / 1.8e-18 | the lower middle of the hole |
| 4 | **120.0** (115 to 125) | `.../anm_pin3_D120.0000.npz` | 1.2e-18 / 6.2e-19 | the upper middle of the hole |
| 5 | **125.0** (120 to 130) | `.../anm_pin3_D125.0000.npz` | 6.6e-19 / 6.7e-19 | the last gain: pair 1 only |

The rows work together (the optimum is a family: 1389 of the 5-sets of the 26-state pool are within 3 times of the best). Removing any one of the four first rows from the 4-set costs a factor 3 to 26 (leave-one-out robust J 3.1e-17, 2.0e-17, 9.8e-18, 3.7e-18 without 74, 78, 92, 120: `step4/step4e_final_B` output in Appendix C), so
schedule all four before judging the result. After all four the largest K 56 − K 48 is 1.2e-18 (24 err_sum; at D 67.8), against 9.2e-17 now: a design estimate that is 77 times smaller. After all five 6.6e-19.

If T81's D 72.8 or 73.0 state can start a full solve (the files are pin 7 and pin 5 layouts, not the chain's pin 3; nothing here tests it), take it as the first row and move the rest: the best 4-set over every stored state is D 72.8, 77, 90, 130 (robust J 4.7e-19 over both pairs), the best 5-set 72.8, 76, 78, 92, 130 (3.8e-19), and adding D 72.8 to the chain set as a fifth row gives 2.3e-19 (pair 1; 7.5e-19 pair 2). Two rows near D 73 to 74 are what the left end wants.

If only D ≥ 100 is allowed (the tested range of chain starts): best 3-, 4-, 5-sets 101/110/135, 101/105/110/140, 101/110/115/135/140 reach 1.8e-17, 1.4e-17, 1.3e-17 (robust over both pairs): 10 to 30 times worse than the sets with D 74 and 78. Even spacing (80, 100, 120, 140) gives 4.4e-17, no better than the single row at D 74 (4.0e-17).

Before spending 54 minutes each, run the cheap test of `I1220-win2` (the jump and the ks gate from the stored state, about 2 minutes each at 4 threads) at D 74, 78 and 92. Chain starts were tested at D 206, 216.13, 228.13 (to the jump), D 180, 150, 100 (exploratory), D 206 and 150 (to a full solve); the stored state's held-harmonic mismatch grows as D falls (first-order dDelta at the held solution −1.2e-6 at D 100, against +8e-11 at D 180), and D 74 to 99 are untested.
D 179.5 and D 180 do not change this list: they lower no part of the largest spread in the design estimate.

What the estimate cannot say: it places the new rows on the existing curve (or on K 56's), and a real row will differ (D 150 missed K 48 by 37 err_sum). Both K 48 and K 56 will move toward the new solves, so the spread will fall roughly as estimated if the truth lies between the two fits and not outside them. At the four known D the truth was outside them, by 10 to 20% of the spread.

