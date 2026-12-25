# REPORT: review of the cone condition for every D >= 200 (#89, P10 and P12)

Branch `wip/i89-cone-review` of `~/w89conerev` (from 9d704989c). Started 2026-12-25 15:28 UTC (`start.txt`), report 16:2x UTC (about 1 hour of the 5).

## Verdict

**The claim stands as written.** For every real e in (0, 1/198] and every solution in the ball of its box, sup |c| <= m <= 1.5376,
e m^2 <= 0.011661 < rho = 41/1024 and |Y(0, 1)| >= 2.719. I found no wrong bound and no constant in `cone_range.py` smaller than my own.
Status words: the numbers are *certified* (python-flint balls; trusted: `cone_range.py`, now reviewed and reproduced; the join logs' r; the
four rows of A_finite_D_review.md 3); the theorem of A_all_spacetime.md 5 for the whole family stays *conditional* on (H) and (H2).

Five findings, all low (proof/A_finite_D_cone_review.md): a mislabeled D (planted check is at e = 1/200, D 202), a rounded-up
0.01694 (is 0.01693), no tie between a poly.json and its join log but the file name, four of six planted faults missed by the program's
own checks, and a Lipschitz constant 6 times the true one (harmless).

**Step 6 (the gap between runs).** Boxes 1 and 3: yes, the claim holds for main's records' solutions, *given t5's 7e-17* (not checked by
me: no earlier polynomial; the records' omega polynomials are within 7e-18 of the later ones, which I did check). Box 2: yes, by a chain
that needs no earlier polynomial: earlier boxes 1 and 2 are 6.3e-19 apart at e = 1/2000 (main's join), t5's 7e-17 links earlier and later box 1,
the later boxes 1 and 2 are 9.8e-22 apart (mine), all far below the uniqueness radii (5e-10 to 1e-9), so the zeros at 1/2000 coincide; each
zero is a continuous branch in e (Z < 1), so they coincide on the whole of box 2. Missing, for a direct distance: the earlier box 2 Y polynomial.

## Commits (git format-patch in ~/out89conerev/patches/)

```
review_cone_range.py: second implementation of the cone condition
review_cone_range.py: first and last intervals of the four boxes, box 4 whole
review_cone_join.py, review_cone_faults.py: centre distances and planted faults
review_cone_range.py: float defect and tail checks, controls
proof: A_finite_D_cone_review.md, cone condition for D >= 200
review_cone_faults.py: folders as arguments
```
(the proof commit also carries `SOFTWARE.md` from `make_doc_index.py write`). Titles were shortened to 72 characters at the end.

## What I did, each command with its exit code and decisive line

All from `solver/inner_conv`, `BOXn` = `--box=n,LO,HI,POLY,JOINLOG` as in `~/out89conerev/boxes.sh`; logs in `~/out89conerev/`.

| step | command | exit | decisive line |
|---|---|---|---|
| 3 | `review_cone_range.py box BOX1..4 --sub=32 --only=first,last --N=80 --L=48` | 0 | PASS; box 4 hi: m 1.5194101 e m^2 1.1659632e-02 |
| 3 | `... --N=60 --L=40 --append` | 0 | PASS; box 4: largest e m^2 1.1659847e-02 |
| 3 | `review_cone_range.py compare --csv=data/review_cone_range.csv --ref=data/cone_range.csv` | 0 | box 4 hi: m 1.5194101 against 1.5194525, `compare: ok` |
| 3 | `review_cone_range.py box BOX4 --sub=40 --only=all --N=80 --L=48` | 0 | 40 intervals, largest e m^2 1.1651619e-02, PASS |
| 3, 4 | `review_cone_range.py float BOX4 --at=1/200` (also at six more e, boxes 1 to 4) | 0 | float ‖c‖ 1.516985482590, defect 3.7e-15 |
| 3 | `... float BOX4 --at=1/200 --rscale=1e6` | 0 | ratios <= 0.02, `float: ok` |
| 3 | `... float ... --rscale=1e6 --mutate=nochange` | 1 | `|dc| ... (bound a 0.000e+00, ratio inf)`, `float: FAILS` |
| 3 | `... float ... --mutate=notail` | 1 | `bound of c 0.000e+00 against float 6.642e-15`, FAILS |
| 3 | `... box BOX4 --only=31 --mutate=cone` | 1 | e m^2 1.0493863e-01, FAIL (unmutated: exit 0) |
| 3 | `... box BOX4 --only=31 --mutate=wrongbox --wrong=<box 3 poly>` | 1 | `DEFECT TOO LARGE`, defect 7.70e-02 |
| 6 | `review_cone_join.py join BOX1..4 --out=data/review_cone_join.csv` | 0 | boxes 1/2 9.786e-22, 2/3 3.7e-20, 3/4 3.5e-20 apart |
| 6 | `review_cone_join.py join BOX1 BOX2 --mutate=shift` | 1 | 1.000e-09 apart, FAIL |
| 6 | `review_cone_join.py omega --box=BOXn,data/nk_boxn.json` (four) | 0 | largest ‖dw‖ 5.8e-18, 6.7e-18, 6.8e-18, 2.6e-37 |
| 5 | `review_cone_faults.py --mutate=none` (twice, before and after the last edits) | 0 | `unmutated copy: all checks pass` |
| 5 | `review_cone_faults.py --mutate=tail` | 1 | `fault tail: checks that fire: D2` |
| 5 | `... --mutate=e1` | 1 | `run box 4`, `planted` x2, `single` x2, `D5` |
| 5 | `... --mutate=lipschitz` | 1 | `D4` only (copy 0.1007 against 0.2014) |
| 5 | `... --mutate=width` | 1 | `D3` only (m 1.522986 below float 1.523087) |
| 5 | `... --mutate=r12` | 1 | `program:planted rscale=1e6` (false) and `D1:box1` |
| 5 | `... --mutate=coef` | 1 | `run` x2, `planted` x2, `single` x2, `D5` |
| 5 | program's unmutated `cone_range.py planted --at=1/200 --rscale=1e-6` | 1 | `actual/bound 1413.0509`: the same number as the r12 fault |
| 5 | `cone_range.py run --sub=4` on the e1 and coef copies | 1 | `BOX 4 FAILS ... defect 6.80e-04` and `5.34e-03` |
| lint | `wrap_prose.py --since 9d704989c`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`), `check_la_sites.py`, `check_csv_makers.py` | 0 each | see the end of this file |

Which planted faults the program's own checks miss: tail above the window, Lipschitz constant halved, width of the e interval left out, r
1e12 too small (its one apparent catch is float noise). Caught by them: e1 = e (`run` box 4 by the defect, `planted`, `single`) and a changed
coefficient (`run`, `planted`, `single`). Only my detectors D1 to D4 see the first four.

## Points that were not obvious

* The paper derivation (a) to (e) agrees with the code row by row; no constant of the code is smaller than mine. The code uses r for both
  ‖dY‖ and |dw|, mine would split them (smaller). The column bound for the mu-weighted c is my derivation too (c_theta = dc[Y_theta]).
* (d) r is in the norm of Lemma 2: `nk_box.py` line 136, `nk_point.py` lines 115 (omega column unscaled) and 260 (block with both signs of mu),
  poly.json Y scaled by rho^p (‖Y‖ 12.88 against 12.90 at D = infinity).
* A wrong box's polynomial passes every bound: box 3's polynomial in box 4 gives m 1.52336, e m^2 0.01172. The 3-point defect check is the
  only provenance guard in the program. Its true value is 4e-15 in float64 (6e-12 in the program's balls); the wrong one 0.077.
* My `reach` (3.6e-4 to 7e-3) is much smaller than the program's (0.058 to 0.6) because my |dw| term is cruder (window M0 = 48 against the
  mu-weighted norm). Both are far above r (5e8 times at least). The claim does not use reach.
* The Lipschitz constant 0.205 is 6 times the largest column sum of Phi' (0.033, float64, box 4 at e = 1/200).

## What is not done

Statements 1 to 3 and (H2) of A_all_spacetime.md; the join runs (`nk_box.py`, `nk_point.py`); `c_change_89.py`'s planted solver; `nodes` and `fit`
of `cone_range.py` not rerun (only read). The earlier box 2 polynomial. No subagents were used.

## Anything wrong in the notes (text changes for main, not made)

proof/A_finite_D.md section 6:

```diff
-(no independent review yet), data `data/cone_range.csv` and `data/cone_range_nodes.csv`.
+(reviewed: [A_finite_D_cone_review.md](A_finite_D_cone_review.md)), data `data/cone_range.csv` and `data/cone_range_nodes.csv`.
@@ Which ball
-one solution is not checked.
+one solution is checked for boxes 1 and 3 from the 7×10⁻¹⁷ distance of the centers (t5, not rerun here) and for box 2 by continuation from e = 1/2000
+([A_finite_D_cone_review.md](A_finite_D_cone_review.md) 5).
-**e → 0, and which D.** e m² ≤ 2.365 e on every box, so ρ/(e m²) ≥ 0.01694 (D − 2).
+**e → 0, and which D.** e m² ≤ 2.365 e on every box, so ρ/(e m²) ≥ 0.01693 (D − 2).
-`c_change_89.py`'s float64 FFT solver at D = 200 gives ‖c‖ =
+`c_change_89.py`'s float64 FFT solver at e = 1/200 (D = 202) gives ‖c‖ =
```

Also in the table of the note: nothing else wrong; every number I recomputed (m, e m^2, ρ/(e m^2), |Y(0, 1)|, D ranges, interval widths) agrees.
The note's `Checks` sentence "at all 190 nodes my ‖c‖ + a is below the samples' n[1]" was not rerun.

## Proposed findings row (<= 400 characters)

#89 P10/P12: the cone condition e·m² ≤ 0.011661 < ρ and |Y(0, 1)| ≥ 2.719 for every real D ≥ 200 (four boxes, every solution in the ball): *certified* (python-flint balls; trusted: cone_range.py, reviewed and reproduced by a second implementation to 7×10⁻⁵ in m; the join logs' r). The theorem for the whole family: *conditional* on (H), (H₂). proof/A_finite_D_cone_review.md.

## Proposed issue comment

> #89 cone condition, review: the claim of A_finite_D.md section 6 stands (every real D ≥ 200: e m² ≤ 0.011661 < ρ, |Y(0, 1)| ≥ 2.719). A second implementation (review_cone_range.py, own window, own bound of the ω term, Clenshaw sums) reproduces m, e m² and |Y(0, 1)| on the first and last interval of all four boxes to 7×10⁻⁵ (always below the program's bound) and on box 4 in my own 40 intervals. Five low findings (a mislabeled D, a rounded-up constant, no polynomial/log tie but file names, four of six planted faults not caught by the program's own checks, q 6× the true). The earlier runs' solutions are covered for boxes 1 and 3 (given t5's 7×10⁻¹⁷) and for box 2 by continuation from e = 1/2000. Status: numbers *certified*, theorem *conditional* on (H), (H₂). Note: proof/A_finite_D_cone_review.md on wip/i89-cone-review.

## Lints at the end

From the root of the worktree, final commit (`git log --oneline 9d704989c..HEAD`: five commits):

```
wrap_prose.py --since 9d704989c             exit 0  (0 of 260 files gained prose lines over 120)
proof_status_lint.py                        exit 0  (0 lines listed, 53 results in the reference)
check_links.py                              exit 0  (2296 links checked, 0 broken)
make_doc_index.py check                     exit 0  (check: pass; after `make_doc_index.py write`)
check_la_sites.py   (in solver/proof)       exit 0  (3081 sites, 0 left)
check_csv_makers.py                         exit 0  (the three new CSVs are named in the docstring of review_cone_range.py and review_cone_join.py)
```
proof/A_finite_D_cone_review.md has 120 lines. No script needs an 80-bit np.longdouble. Input folders are options of `review_cone_faults.py` (`--data`, `--box4`); the other scripts take paths in `--box`. No home path is in the repository.
