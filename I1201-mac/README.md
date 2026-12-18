# I1201-mac: blind check of I1201-sprite2's stored law fits on the 69 low-D rows below D 3.01125

Machine: MacBook Air M5 (macOS 27.0.1), python 3.14.7, numpy 2.5.4, python-flint 0.9.0, mpmath 1.3.0
(`/Users/nathan/venv-314`), one process at `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1201
Code: choptuik-large-d main a69777e5, plus the new `solver/lowd_law/blind_bars.py` on branch `wip/i1201-blind`.

## Criteria

Written 2026-12-18 21:20 UTC by the clock, before any number of this check was computed. What was read before: stored
files only. hp/data/delta_tilted_lowD.csv (main a69777e5) has 69 rows below D 3.01125, at D 3.00884375 to 3.011, all
M 320, status clean, chart horizon-node, best 1. The stored fits' `pred` key. The fits' input table,
`I1201-sprite2/tables/delta_table_added.csv`, whose lowest below row is D 3.01125. No fit was evaluated at a new D.

The full rule of #1201 is not rerun: F538 says more rows do not validate it, since its power-law control fails on the
P/Q tie at window 0.2.

### Inputs

- Fits: `I1201-sprite2/R4/added/real_{R,C,S}.json` at raw 671832dab (2026-12-11 10:11:57 UTC). Never refit here.
- Table: `solver/lowd_law/build_table.py --mode added` with the inputs of `I1201-sprite2/scripts/build_tables.sh`:
  `--sprite I1200-sprite/results/delta_table.csv` (blob 66f1d9c2), `--series I1067-dh610/series_D3.0475_M512_N12.npz`
  (blob 3ce6fe45), `--pred I1153-mac/p3/pilot_predictions.csv` (blob 00f0c957), and `--tilted
  hp/data/delta_tilted_lowD.csv` of main a69777e5 (last changed at 77332426).
- Rows under test: the table's below rows at D ≤ 3.0112 (`blind_check.py --dmax 3.0112`), expected to be the 69 rows
  above. A different count is reported, and the check runs on the rows that are there.

### Checks before the bars (each can fail)

- **T1, table.** `build_table.py` exits 0, so its series control passes at every D. The table's rows at D ≥ 3.01125
  are compared field by field with `I1201-sprite2/tables/delta_table_added.csv`. A difference is listed with its D. It
  does not touch the fits, which are stored.
- **T2, table control.** `build_table.py --mutate series` must exit nonzero.
- **T3, reproduction.** At D 3.01, `blind_check.py`'s prediction of model C, window 0.05 must equal the stored
  `real_C.json` `pred` value for each family (F 2.06459209352908, P, Q, L as stored) to 1e-12. A miss means
  `part2.predict` does not reproduce the stored fits, and the bars are then not read.
- **T4, blindness.** (a) No row under test is in the fits' table. (b) For each row, the first commit of main that
  added its line to hp/data/delta_tilted_lowD.csv (`git log -G`), with its time. The fits' criteria were written at
  2026-12-11 06:58:34 UTC on a worktree at main 780432ea. A row already in main at 780432ea is marked "not blind".

### The bars (I1201-sprite2/CRITERIA.md R3, bars A1 and A2, applied to the new rows)

- **Quantity.** diff = F − measured: the stored F fit of model C, window 0.05, at the row's D, minus the row's Δ.
- **Bar.** spread = max − min of F's predictions at that D over the six stored fits (R, C, S × windows 0.05, 0.1), as
  `blind_check.py` computes it. A spread over fit choices, not a bound.
- **Per-D word.** "within" if |diff| ≤ spread. "miss" if |diff| > spread. A miss at a D where |diff| − spread ≤ e320_hi
  (below) reads "miss, inside the M error".
- **A1** passes if no row is a miss (of either kind). One miss fails it.
- **A2** passes if diff < 0 (the sign of the planted selection bias) at ≥ n − 2 of the n rows. That is the rule of
  `I1201-sprite2/scripts/blind_bars.py`, which read 12 of 14 on 2026-12-11. For 69 rows it is 67 of 69.
- **Overall word.** "pass" if A1 and A2 pass, else "fail".
- Reported with no bar: P, Q and L's diff over their own spread; whether the measured Δ lies inside the range of F's
  six predictions; diff over σ_R, σ_C and σ_S.

### Error of each row

σ_R is the 1e-10 floor at every row under test, since each has M 320 only. σ_C = max(σ_R, 0.01 |Δ − Δ_series|) and
σ_S = max(σ_R, |Δ − Δ_series|), as `build_table.py` defines them, with Δ_series the M 512 series at D₀ 3.0475. None is
a bound, and the series' 1 % calibration covers only D 3.031 to 3.038.

### Controls

- **C1.** `blind_check.py --mutate shift` (+1e-4 on every measured Δ) must raise the largest |diff/σ_C| over rows and
  families. Its exit code is recorded. `blind_check.py` itself checks nothing, so `blind_bars.py` makes the comparison
  and exits 1 if the largest |diff/σ_C| does not rise.
- **C2, controls of the new check.** `blind_bars.py --mutate spread` (each spread × 1e-3) must fail A1 and exit 1.
  `--mutate sign` (diff negated) must fail A2 and exit 1. The unshifted JSON given as the shifted one must fail C1 and
  exit 1.

### The rows' M error (reported; no bar is changed for it)

- e320(D) = |e(320, D)| of form F2 of `hp/i1153/m_wall.py`: its fit "nine", β extrapolated flat, as the e320 column of
  hp/data/m_wall_lowD.csv. Its range e320_lo to e320_hi is over the four fits × two β modes, as `m_wall.py wall` forms
  it.
- Reproduction: at D 3.00915625 (W56) and 3.008, it must give m_wall_lowD.csv's e320, e320_lo and e320_hi to 1e-6
  relative. A miss is reported.
- Per D, the flag "M ≥ bar" is set where e320 ≥ spread.
- Every stored M change of the tilted rows is negative (Δ falls as M rises), so F2 reads the M 320 row as lying above
  Δ(M → ∞) by e320. The M-corrected difference diff + e320 is reported beside diff, as a reading, not a bar.
- The measured change at W56, Δ(384) − Δ(320) = −7.6037e-6 (hp/data/m_wall_score.csv, state 5, a stated deviation in
  notes/LOW_D_CONTINUE.md section 9), is quoted beside F2's value there.

### What each number is

The spread is over fit choices. σ_R, σ_C and σ_S are error models, not bounds. e320 is a model reading (F2), numerical
evidence. There is no rigorous enclosure in this task.

### Addendum A (2026-12-18 21:21 UTC by the clock, before any number of the check was computed)

hp/data/m_wall_lowD.csv stores e320 with 6 significant digits (`m_wall.py write_csv`, `%.6g`). Half a unit of the
sixth digit of 1.58014e-05 is 3.2e-6 relative, so the registered 1e-6 relative tolerance of the e320 reproduction can
miss on the file's rounding alone. The check is made as registered and also as equality of the `%.6g` strings, and both
results are reported. The registered tolerance is not changed.

## Files

Results are added below this line after the criteria's commit.

## Results (2026-12-18 21:22–21:27 UTC, after the criteria's commits 35de5442c, 9973cc774 and 3bd893ccd)

Code: choptuik-large-d branch `wip/i1201-blind` at 90089f43, two commits on main a69777e5: `solver/lowd_law/blind_bars.py` (new),
and `hp/i1153/series_at.py`, which now prints each D in full. Every number below is in the file named beside it.

Commands, from the checkout root, each under `nice -n 10 /Users/nathan/venv-314/bin/python`, with `IN` holding the
three inputs (git show of the blobs above), `O` this folder and `FITS` `I1201-sprite2/R4/added`:

```
solver/lowd_law/build_table.py --sprite $IN/delta_table.csv --series $IN/series_D3.0475_M512_N12.npz \
    --pred $IN/pilot_predictions.csv --tilted hp/data/delta_tilted_lowD.csv --mode added|sprite [--mutate series] --out ...
solver/lowd_law/blind_check.py --fits $FITS --table $O/tables/delta_table_added.csv --dmax 3.0112 [--mutate shift] --out ...
solver/lowd_law/blind_bars.py $O/blind/blind.json $O/blind/blind_shift.json --fits $FITS \
    --tilted hp/data/delta_tilted_lowD.csv --out $O/blind/bars.json --md $O/blind/bars.md
solver/lowd_law/blind_bars.py ... --mutate spread|sign|pred|beta      # and blind.json given as the shift
```

### Verdict: pass (A1 and A2), with every check and control as registered

| check | result | file |
|---|---|---|
| T1 table | `build_table.py --mode added` failed on main a69777e5 (KeyError 3.00884375): `series_at.py` printed D with `%g`, 6 digits. With the fix it exits 0: 138 rows, 103 below; 69 at D ≤ 3.0112 | `tables/build_added_main_a69777e5.log`, `tables/build_added.log` |
| T1 sprite mode | byte for byte the report's `delta_table.csv` (cmp exit 0) | `tables/build_sprite.log` |
| T1 against I1201-sprite2 | 60 of 66 rows at D ≥ 3.01125 equal in every field; 6 differ and 3 are new (below) | `tables/T1_summary.txt`, `tables/T1_diff_vs_sprite2.txt` |
| T2 | `--mutate series` exits 1 | `tables/build_mutate_series.log` |
| T3 | 4 stored values at D 3.01 (F, P, Q, L), worst 4.4e-16: PASS | `blind/bars.txt` |
| T4a | 0 of the 69 rows in the fits' table (31 below rows, lowest D 3.01125): PASS | `blind/T4a.txt` |
| T4b | 0 rows in main at 780432ea; the rows entered main from 2026-12-11 09:10:33 UTC (D 3.011, 6bca7a59) to 2026-12-17 12:18:22 UTC (77332426) | `blind/bars.json` (entry_commit, entry_time) |
| A1 | 0 misses in 69 rows; largest \|diff\|/spread 0.039: PASS | `blind/bars.txt` |
| A2 | diff < 0 at 69 of 69 (bar 67): PASS | `blind/bars.txt` |
| C1 | `blind_check.py --mutate shift` exit 0 (it checks nothing); max \|diff/σ_C\| 97.15 → 106.9: PASS | `blind/blind_shift.txt`, `blind/bars.txt` |
| C2 | `--mutate spread` exit 1 (A1 FAIL, 69 misses), `sign` exit 1 (A2 FAIL), `pred` exit 1 (T3 FAIL), `beta` exit 1 (e320 reproduction MISS, 16–20 %), unshifted JSON as the shift exit 1 (C1 FAIL) | `controls/` |
| e320 reproduction | W56 max rel 4.9e-7, D 3.008 2.9e-7, `%.6g` strings equal: PASS | `blind/bars.txt` |

The T1 differences at D ≥ 3.01125 do not touch the stored fits. D 3.01125, 3.0115 and 3.012 are now horizon-node
re-solves, which move Δ by +2.84e-8, +5.8e-9 and −1.1e-10 from the half-node rows. D 3.0155, 3.016 and 3.017 now
have M 384 rows. D 3.0193, 3.0202 and 3.0211 are new, at M 384 only.

### Readings (numerical evidence; no bar)

- **F's primary difference** (C, window 0.05) runs from −2.42e-6 at D 3.011 to −2.29e-5 at 3.00884375. The spread
  over fit choices is 2.70e-4 to 5.92e-4, 26 to 111 times |diff|, so A1 is a weak bar at these D.
- **Every stored F fit is low at every row.** The measured Δ lies above all six F predictions at all 69 rows. The
  closest, R 0.05, is low by 7.7e-8 to 3.2e-6 (`blind/extra_summary.txt`).
- In σ_C units F's diff is −0.40 to −2.23, and in σ_S units −0.004 to −0.022.
- **The other families**, at C 0.05: P −3.6e-4 to −1.0e-3 (58 to 97 σ_C), Q −6.2e-5 to −2.5e-4 (10 to 24 σ_C), L
  −1.9e-6 to −1.4e-5 (0.31 to 1.39 σ_C). Their largest |diff| over their own spread is 0.180 (P), 0.124 (Q) and
  0.145 (L).
- **The rows' M error.** F2's e320 is 3.0e-6 at D 3.011 and 9.7e-6 at 3.00884375. It is below the spread at all 69
  rows (flag "M ≥ bar" at 0 of 69), and it is 0.42 to 1.24 times |diff|. The M-corrected difference diff + e320 runs
  from −1.32e-5 to +5.8e-7, and is positive at the 8 rows at D ≥ 3.01075.
- **At W56** (D 3.00915625) F is 1.73e-5 below the M 320 row and 9.72e-6 below B384's M 384 value (state 5, a stated
  deviation). F2's e320 there is 8.13e-6, and the measured M 320 → 384 change is −7.60e-6 (`blind/w56_b384.txt`).
- σ_R is the 1e-10 floor at all 69 rows, as registered, and it is not an error estimate of them: F2 reads their M
  error as 3e-6 to 1e-5, and the chart change at D 3.01125 alone is 2.8e-8.
- **Fits.** No fit is made here except F2's, whose Gauss-Newton solves are `la.lstsq` (`hp/i1153/m_wall.py`). The
  stored fits are evaluated by `part2.predict` and not refit.

`blind/bars.md` has the full table of the 69 rows.
