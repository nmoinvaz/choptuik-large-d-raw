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

### Addendum A (2026-12-18 21:25 UTC by the clock, before any number of the check was computed)

hp/data/m_wall_lowD.csv stores e320 with 6 significant digits (`m_wall.py write_csv`, `%.6g`). Half a unit of the
sixth digit of 1.58014e-05 is 3.2e-6 relative, so the registered 1e-6 relative tolerance of the e320 reproduction can
miss on the file's rounding alone. The check is made as registered and also as equality of the `%.6g` strings, and both
results are reported. The registered tolerance is not changed.

## Files

Results are added below this line after the criteria's commit.
