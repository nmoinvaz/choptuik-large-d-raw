# REPORT 1326s78: solution 7 on the series route, D 14.75 to 50 (#1326)

Written 2026-12-26 22:08 UTC (D 14.75 finished at 22:01, a solve already running at the cap). Branch `wip/i1326-seven`. Raw folder I1326-1326s78 of choptuik-large-d-raw.

## Verdict

Solution 7 has 20 accepted series rows from D 50 to D 14.75 (`hp/data/points_series78.csv`). Each has an M step and a J step below 1e-6,
a leave-one-out below 1e-3 (D 50 and D 14.75 are end rows, extrapolations), and a constraint residual below 1e-8 from code that shares nothing
with the solver. D 14.75 is a row: M 73 J 1500, M step 5.3e-8, J step 4.6e-7 (the larger), second a +8.4e-8. Solution 8 went to dh170 and is not in this report. No grid row of solution 7 or 8
was accepted: `hp/data/points_1326s78.csv` is a header only. The RT walk was not started. Status: numerical evidence.

## Commits on wip/i1326-seven (14 before this report, then)

| commit | what |
|---|---|
| 4d5d83621 to 91bcb1820 | the 15 node rows D 56 to infinity, then low rows D 50 to 42 |
| d88da3d72 to c32923e36 | low rows D 38 to 20 |
| 33f70fea3, 889fac624, 1fbbdea71, cd03a5204 | D 19, 18, 17, 16, and M 73 at D 19 and 18 |
| 3a800ca0b | `points_series78_csv.py`, `hp/data/points_series78.csv`, `notes/POINTS_1326s78.md` |
| 6eaaf6808 | registry row of the empty `points_1326s78.csv` |
| 95a490eae, cdff884db | the D 15 row; fix of the note and the doc index |
| next | the D 14.75 row and `REPORT_1326s78.md` |

Raw pushes: df4a78d9b (logs, 39 states), cb8234b79 (18 row states as text), d8c9c4126 (D 15 logs, march states).

## Per D: which step is larger

All steps at the row's own M, J and a. M step is the last step of the M chain 41, 49, 57, 65, 73. J step is Delta at J against J + 25%
at M 41 (J + 11% at D 45.05, 42.05, 40).

| D | M | J | a | M step | J step | larger | leave-one-out |
|---|---|---|---|---|---|---|---|
| 50 | 49 | 270 | 0.03 | 4.0e-8 | 0 | M | -1.0e-6 (end) |
| 46 | 49 | 270 | 0.03 | 7.5e-8 | 4.0e-15 | M | +6.5e-8 |
| 45.05 | 49 | 270 | 0.03 | 8.7e-8 | 3.6e-14 | M | -5.0e-8 |
| 42.05 | 49 | 270 | 0.03 | 1.5e-7 | 1.5e-11 | M | -2.0e-9 |
| 42 | 49 | 270 | 0.03 | 1.5e-7 | 1.7e-11 | M | +2.0e-9 |
| 40 | 49 | 270 | 0.03 | 2.2e-7 | 1.3e-10 | M | +8.7e-8 |
| 38 | 49 | 250 | 0.046 | 3.3e-7 | 0 | M | +3.8e-7 |
| 34 | 49 | 250 | 0.046 | 7.8e-7 | 4.8e-13 | M | +2.8e-6 |
| 31 | 57 | 330 | 0.048 | 1.1e-8 | 4.4e-16 | M | -3.1e-6 |
| 28 | 57 | 400 | 0.052 | 3.8e-8 | 0 | M | -2.5e-6 |
| 26 | 57 | 430 | 0.054 | 1.0e-7 | 0 | M | -2.2e-6 |
| 24 | 57 | 470 | 0.056 | 3.2e-7 | 0 | M | -2.8e-6 |
| 22 | 65 | 570 | 0.058 | 5.4e-9 | 0 | M | -3.3e-6 |
| 20 | 65 | 700 | 0.06 | 2.6e-8 | 7.5e-15 | M | -1.8e-6 |
| 19 | 73 | 1020 | 0.06 | 3.9e-11 | 0 | M | -9.2e-7 |
| 18 | 73 | 1020 | 0.06 | 1.8e-10 | 5.7e-14 | M | -8.5e-7 |
| 17 | 65 | 1020 | 0.06 | 3.8e-7 | 1.2e-11 | M | -1.1e-6 |
| 16 | 73 | 1020 | 0.06 | 5.2e-9 | 3.4e-7 | J | -1.1e-6 |
| 15 | 73 | 1500 | 0.06 | 3.3e-8 | 1.5e-7 | J | +8.0e-7 |
| 14.75 | 73 | 1500 | 0.06 | 5.3e-8 | 4.6e-7 | J | -1.3e-6 (end) |

A J step of 0 is two equal doubles: it is evidence only where both solves took a Newton step from their own start. I did not re-read
each log for the rows above D 20 for this report (steplogs are in `ser7/low/steplogs`). The leave-one-out is the cubic in 1/(D-2)
through the four nearest other rows, as `points_series78_csv.py` prints it: a spread over fit choices, not an enclosure.

M step by M at D 20 to 15 (J as above):

| D | 41-49 | 49-57 | 57-65 | 65-73 |
|---|---|---|---|---|
| 20 | 2.0e-4 | 5.1e-6 | 2.6e-8 | |
| 19 | 5.3e-4 | 1.1e-5 | 6.1e-8 | 3.9e-11 |
| 18 | 1.4e-3 | 2.7e-5 | 1.5e-7 | 1.8e-10 |
| 17 | 3.6e-3 | 6.8e-5 | 3.8e-7 | 9.1e-10 |
| 16 | 1.0e-2 | 1.8e-4 | 9.5e-7 | 5.2e-9 |
| 15 | 2.7e-2 | 4.8e-4 | 2.1e-6 | 3.3e-8 |
| 14.75 | 3.2e-2 | 6.2e-4 | 2.4e-6 | 5.3e-8 |

The M step at 65-73 grows by about 2.2 to 2.5 per unit of D downward from D 18 to D 15. A row at D 14.75 or lower needs M 73 or higher.

## J step at D 15 (the t5 request)

| J | Delta at M 41, D 15 | step from the one before |
|---|---|---|
| 1020 | 4.2417262457 | |
| 1500 | 4.2409371457 | 7.9e-4 |
| 1900 | 4.2409372926 | 1.5e-7 (+27%) |
| 1880 (checked41, FASTDD6) | 4.240937292671 | 1.5e-7 (+25%) |

J 1500 is enough at D 15 and J 1020 is not. At D 16 J 1020 gave a J step of 3.4e-7.

## Commands and results

| command | exit | decisive line |
|---|---|---|
| `points_series78_csv.py RAW --csv=hp/data/points_series78.csv` | 0 | 20 rows count, 0 fail |
| `points_series78_csv.py RAW --check=hp/data/points_series78.csv` | 0 | 20 rows count, 0 fail |
| same with `--mutate=jump` (middle Delta + 1e-2) | 1 | continuation fails at 4 rows |
| same with `--mutate=step` (J step 2e-6) | 1 | step fails at the middle row |
| same with `--mutate=state` (first state's coefficient x (1 + 1e-6)) | 1 | constraint fails at the first row |
| `check_csv_makers.py` | 0 | 627 tracked CSVs, 85 registry rows; its control `--mutate=gone` exits 1 |
| `wrap_prose.py --since origin/main` | 0 | 0 of 288 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed, 53 results |
| `check_links.py` | 0 | 0 broken |
| `make_doc_index.py check` | 0 after `write` | it failed first: notes/README.md and SOFTWARE.md were stale |
| `check_la_sites.py` (in `solver/proof/`; the root has no copy) | 0 | 0 left, 0 stale exemptions |

## Series and march facts

- Build: `FASTDD` (double-double, -DDDNUM); tol 1e-6 (`FASTDD6`) from 14:00 UTC (t5), tol 1e-10 (`FASTDD10`) for the second a. A pass is |R| < 1e-12.
  Times in the CSV are for that build; D 19 and D 18 hold the M 73 solve's seconds (1818, 1486).
- No log has nan or |R| exactly 0.
- M 33 bends below D 18.4 (guess miss -5e-3 at D 18.3); M 41 passes D 18.25 to D 13.5. An M 33 truncation artifact, read from two M values.
- a conversion 0.06 to 0.062 at J 1160 hung over 72 min and failed at D 18.5. The march stayed at a 0.06.
- M 41 J 1020 march: the guess miss grows 2.6e-6 (D 17.75) to 8.7e-6 (D 16.25), then -6.0e-6 (15.75), -3.9e-5 (15.5), +3.0e-4 (15.0).
  At J 1500 the misses at D 14.75, 14.5, 14.25 are -2.2e-4, -4.5e-5, +2.2e-4 (a sign swing, not read as a result).
- M 41 at J 1500 reached D 13.5 (Delta 4.726971571). D 13.25 stopped at |R| 1.7e-12, the double-double floor (exit 1, nothing written).
  Only M 41 and the J 1500 guesses exist below D 15; no J step, a step or M step was taken below D 14.75.
- Coefficient sizes (`ser/coefsize.py`, 0.7 J against J): no growth in any row, 1e-5 to 1e-4. No row was rejected on them (t5).
- RT rules, OFF-state test and an RT walk: not started.

## Scoring forecast.md

| forecast | actual |
|---|---|
| Delta of 7 at D 74 1.6338 +- 2e-4 | 1.633809126491 (M 25, residual 1.8e-14): hit |
| per node 30 to 50 min, 5 solves | 22 to 25 min at M 49: faster |
| fold of 7 at D 49.45, the slope^-2 line zero near 38 or 34 | no fold at M 33; the M 17 fold was an M 17 artifact: miss |
| March of 7 to D 12 by 14:00 UTC (10:30 entry) | D 15 row at 21:15, M 41 only to D 13.5: miss by 7 h, J grew from 700 to 1500 |
| "second restart": no guess miss above 1e-5 at J 1020, D 16 by 13:00 | misses up to 8.7e-6 to D 16.25, D 16 row pushed before 17:22, over 4 h late |
| M 41 passes D 18.25 with miss below 1e-5 | yes down to D 16.25; first failure at D 15.5 |
| D 14.75 forecast of 19:19: J step 2e-7 to 1e-6, second a 1e-7 to 1e-6 | J step 4.6e-7, second a +8.4e-8 (second a just below the range); M steps 3.2e-2, 6.2e-4, 2.4e-6 against 5e-2, 5e-4, 3e-6: hit |
| earlier entries (M 48 lift, index of 120 rows, 16-node walk of 8, fold7 configs, a test at D 34) | not scored here: those belong to solution 8 and to the first day, and I did not re-read their logs for this report |

## Not done

- No RT walk, no OFF-state start, no second implementation of the series.
- No row below D 14.75. D 14 would likely need J above 1500 and M above 73 (the M step at 65-73 is 5.3e-8 at D 14.75 and growing); t5 said not to continue with the series.
- The march table as its own file was not made.
- `ladder_newton_n` was not rebuilt from main 447108a4.
- No grid rows (`points_1326s78.csv` has a header only).

## Anything wrong in the notes

- The nodes_seven.csv seconds of D 19 and D 18 were the M 65 solve's until 3a800ca0b; fixed there.
- My first draft of POINTS_1326s78.md quoted a node value and a second-a maximum I had not read from a file; both were removed before
  the first push. The pushed 95a490eae said "at D 15 the M step is again the larger"; it is the J step (1.5e-7 against 3.3e-8). Fixed in the next commit.

## Proposed findings row

`2026-12-26,dh610-fedora,solver/inner_conv,friction,"series 7 low D: J needed 1020 at D 19-16 and 1500 at D 15, M step 2.3-2.5x a unit of D; M 73 needed at D 15-14.75, one row 1.5-2 h at 2 threads, so D 14 is out of reach for this solver (numerical evidence)"`

## Proposed issue comment

Solution 7, series route: 20 rows D 14.75 to 50 in `hp/data/points_series78.csv` (branch wip/i1326-seven), each with M step and J step below
1e-6, leave-one-out below 1e-5 (largest 3.3e-6), constraint below 1e-8. J step is the larger of the two at D 16, 15 and 14.75 (3.4e-7, 1.5e-7, 4.6e-7). Delta(15) = 4.213739055038, Delta(14.75) = 4.283061661805.
The series needs J 1500 and M 73 at D 15; the M step grows about 2.3 to 2.5 times per unit of D, so a lower D needs another solver.
