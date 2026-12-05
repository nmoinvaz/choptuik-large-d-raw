# I1177-win2/step3: a plan to replace the weak rows of the band D 253-260 by direct solves (desk work, nothing run)

Written 2026-12-05 for t5 (#1177 step 3). Data: `hp/data/delta_all.csv` of origin/main 3679ae7b with the two rows of branch `wip/i1177-direct-rows`
(6a8b773e); the seven stored M 32 states around the band; the ladder fit's predictions (`hp/i1087/predict.py` machinery, `band_plan.py` here);
the rerun's measured costs (`../predicted_times.md`). No solve was started.

## 1. Which rows

The weak rows are the 138 chain_fit rows past D 245.64 with err above 1e-6 (the 153 of the weak-pivot check less the 15 at or below 1e-6): D 253.068 to 259.8994,
112 "weak pivot" and 26 "fits extrapolated". Three of them are D of the pilot (D 255.055, 258.068, 259.8994: direct solves of `I1177-mm5`, M 32 to 48, err_sum 1.4e-20,
8.7e-21, 6.3e-21 against the rows' 3.9e-5, 9.5e-3 and 1.5), so the plan is **135 new solves and 3 records to ingest**. By err of the row they replace
(`band_plan.csv`, column err_row):

| err of the row | rows (new solves) | where |
|---|---|---|
| 1 to 1.5 | 13 | D 259.8945 to 259.8992 |
| 1e-1 to 1 | 57 | D 259.5702 to 259.8940 |
| 1e-2 to 1e-1 | 26 | D 258.1600 to 259.5502 |
| 1e-3 to 1e-2 | 8 | D 256.7615 to 257.9208 |
| 1e-4 to 1e-3 | 4 | D 255.7661 to 256.5686 |
| 1e-5 to 1e-4 | 12 | D 253.9096 to 255.3711 |
| 1e-6 to 1e-5 | 15 | D 253.0682 to 253.8960 |

Of the 138, 86 lie in D 259 to 260 and 73 in D 259.5 to 259.9, where the chain's steps shrink toward the fold (rows 3e-4 apart). A direct row at the **same D** replaces the
chain_fit row only if the loader ranks it above (it does not today: RANK has direct below chain_fit); that change is on `wip/i1177-step3-rank` (0c4f6d95, section 5).

## 2. The guess and its distance, predicted first

Each solve is the rerun's recipe (`ladder_new.sh`, form S, jump, h5 to h13 at M 32, M 48 tail to h23, k* stage), seeded by `form_s_lastnode.py guess` (degree 2 in 1/n through the three nearest stored M 32 states;
the seven: D 250 `I1177-mm5/inputs/D250_h31.npz`, 255.055, 258.068, 259.8994 (`I1177-mm5/D*/rls13`), 259.0 and 259.903 (`I1177-win2/rerun/D*/rls13`), 263 (`I1087-mm5/D263/rls13`)).
Its distance in Delta from the ladder fit's value (E about 1.4e-19 in the band) is computed for each row before any solve (`band_plan.csv`: dist_from_stored_seeds):

| D | rows | largest predicted distance in Delta |
|---|---|---|
| 253 to 254 | 18 | 4.05e-11 (D 253.068) |
| 254 to 255 | 8 | 2.3e-11 |
| 255 to 256 | 3 | 6.6e-12 |
| 256 to 258 | 11 | 7.4e-12 |
| 258 to 259 | 12 | 3.6e-13 |
| 259 to 260 | 86 | 1.3e-13 |

Median 4.3e-14, 90% under 2.5e-11. **The prediction holds where it could be tested:** for the two rerun points it said +3.7e-14 and −3.95e-12, and the guesses were off the final Delta by
+3.84e-14 and −3.945e-12 (same sign, 4% and 0.1%). The leave-one-out of the same rule on the seven stored solves runs from 7e-15 (D 259.899 and 259.903) through 3.7e-12 (258.068) and
7e-11 (255.055) to 4.9e-10 (D 250) and 4.3e-11 (263), the last two being the ends of the span, where the rule extrapolates; the plan's rows lie inside it. The jump converged from guesses
whose max |F| was 1e-8 in the pilot (Delta 2.7e-8 away) and 1e-12 to 1e-13 in the rerun: the farthest row of this plan (4e-11 in Delta, a guess residual of the order 1e-11) is three orders inside what the jump has already done. No row needs a second seed round; if a batch is solved first (greedy bisection, `band_plan.json` "order": 46 batches of three) the
largest distance falls from 4e-11 to 7e-12 after three batches, which is an option and not a need.

## 3. Cost, machines

Measured on win2 beside D 100000 (3 threads each, two at once): 90.1 min (D 259.903) and 99.2 min (D 259.0), 4.5 and 5.0 thread-hours; `sv.py` is not part of a table row (+1.3 thread-hours if wanted).
On mm5 (the pilot, 3 threads): 133 min at D 258.068, 6.6 thread-hours; 92 min at 4 threads at D 259.8994, 6.1. Memory was not the limit (the two points together added under 3 GB commit to D 100000's 30 to 44 GB).

| | thread-hours | wall |
|---|---|---|
| 135 solves, win2's rate (4.8 each) | 650 | with 7 free threads while D 100000's tail holds 5 (to about 8 Dec): 2 at once, 1.25 points/h, 108 h; with 12 threads (4 at once, 2.5 points/h, assuming the per-point time of the rerun's 11 busy threads): 54 h |
| the same at mm5's rate (6.4 each) | 860 | mm5 ran two at once (6 threads) in 133 min, 0.9 points/h: 150 h alone (its other threads were not used in the pilot) |
| by machines | | wall = 135 / (sum of points/h). win2 (12 threads) 2.5 + mm5 0.9 + one more Mac of mm5's size 0.9 = 4.3 points/h: **31 h**; win2 + mm5: 40 h |

The points are independent (every one seeded from the seven stored states; no solve waits for another), so any split works: one contiguous block of D per machine, in the order of the tiers below
so that the rows with the largest err go first. Which machines are free, and their threads, is yours; I can give a block list per machine as soon as you name them.

## 4. The pilot of the hardest, and its stop rule

Hardest by the guess's distance: **D 253.06821491606533** (predicted 4.05e-11, the farthest from every stored state: 2.99 from D 255.055, 3.07 from D 250); no row is harder by the fold, because the nearest to W
(259.8994 and 259.903, 3.9e-3 and 3.0e-4 below it) are solved and smooth (R = 1.39). One point, win2, 3 threads, the rerun's tools, HP and kernel, predicted 100 minutes (the rerun's 90 to 99).
Stop rules, fixed before the run:
1. Every Newton stage stops at its floor (a step that cuts max |F| by less than 10x); no stage is restarted with other settings.
2. The guess's Delta off the final by more than 10 x 4.05e-11 (4e-10), or the jump not converging from it, stops the plan: the predictor is wrong.
3. B1 as in the rerun: |Delta - ladder prediction| <= E + err_sum with E = 1.4e-19 (`band_plan.csv` E_h), the prediction 1.6844624695313814034573904363 at D 253.068; B2: final od |F| <= 1e-48, k* rc 0, ks gate <= 1e-64, err_xcheck_M <= err_sum.
4. The log is read at twice the predicted time of each step (the rerun's table, `../predicted_times.md`), and nothing runs when commit headroom is under 12 GB or D 100000's tail fails.
5. A failed 1 to 3 is reported with the numbers and the plan waits for you.
If it passes, the other 134 follow in tiers (the pilot is in tier C): tier A (err of the row at least 1e-2: 96 rows, D 258.16 to 259.8992), tier B (1e-4 to 1e-2: 12, D 255.77 to 257.92), tier C (1e-6 to 1e-4: 27, D 253.07 to 255.37), each batch's guess checked against its predicted distance (a row off by more than 10x stops that machine's block).

## 5. The loader and the checks, and what the replacement changes

- `wip/i1177-step3-rank` (0c4f6d95, on top of `wip/i1177-direct-rows`): `row_rank`: a direct row with a ladder err_sum ranks 2.5, above chain_fit; `--verify` checks that each ladder record's D holds its direct row and
  `--mutate=rank` (the row given the kind chain_fit) must fail. Tested with the pilot's three records laid in a scratch copy of the pinned raw tree: three chain_fit rows are replaced, 2541 of 2541 rows equal their sources, `err_classes.py check` 0 problems,
  `check_numbers.py` fails only the counts that move (chain_fit rows with an err 343 to 340, full solves 28 to 31 and their D range text in README 93).
- The three pilot records are in `I1177-mm5/D*/record.jsonl` (and their states in `tail/`); the loader reads `direct_s.jsonl` in a `record` folder: the owner of `I1177-mm5` (mm5) or you would add `I1177-mm5/D*/record/direct_s.jsonl`
  and the pattern `I1177-*/D*/record` to DIRECT_DIRS; I did not write into mm5's folder.
- At the end of the plan: chain_fit rows with an err 343 to 205, full solves 28 to 166 (the README says "26 full solves"), and the weak-pivot coverage check "153 of 153 chain_fit rows past 245.64" counts the rows that remain (15). These are README and check count updates, to be made with the last batch.
- A solved row's `seconds` is empty unless `data/ladder_seconds.csv` has the D (as for D 50000); `ladder_seconds.py` can add them.

## 6. Two cheaper options, for your choice

- **B, the tiers only**: tier A's 96 rows (err at least 1e-2) are 460 of the 650 thread-hours; tiers B and C are 190 for the 39 rows from 1e-6 to 1e-2.
  A stop after tier A leaves 39 weak rows, err 3e-6 to 1e-2, at D 253.07 to 257.92.
- **C, no compute for the rows in the span of the stored solves**: the ladder fit's prediction at the row's D has E about 1.4e-19 and has hit all seven direct solves inside [250, 263] to 2e-22 (D 259.0 and 259.903 to 2.0e-22 against E = 7.7e-20 and 8.0e-20;
  the pilot's three the same way). A row "ladder fit" at every weak D would carry err E: a new kind and a planted-calibrated F, not a direct solve; it answers "what is Delta there" and not "does a solve agree there",
  which the seven checks have answered at seven D. Your call whether that counts.
