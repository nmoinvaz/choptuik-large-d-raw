# #1212: quoted commands of notes/FORMULA_FORMS.md and notes/LADDER_BAND.md

Haiku agent on the sprite, 2026-12-05. Tree: `~/w1212` at `6f2991aa`, clean at the end (no file changed, nothing committed,
pushed or posted). Outputs and scripts: `~/out1212`. Logs: `~/out1212/logs/<id>.log`, each with its command, directory,
times and `EXIT` code.

## Summary

- Control: **passes** (76 of 76 quotes in the first comparison, 88 of 88 after the formula_cut items were added, flagged in both directions).
- Compared numbers: 88 quoted numbers in the two notes (49 FORMULA_FORMS, 12 of its cut section, 27 LADDER_BAND); **all 88 MATCH** the printed values to the digits quoted.
  One is a rounding boundary: the note's 3.6×10⁹ against the printed 3.55×10⁹ (see below).
- Commands: 27 rows. Three quoted commands fail as written here for want of `hpkernel` (rows 17, 18, 23), and
  `short_forms.py` (row 1) does not finish in 10 min. `python3` lacks numpy here, so `~/venv/bin/python` was used.
- Discrepancies (not fixed, reported):
  1. The ladder fit's value at D 2828.427125 and D 5656.854249 depends on the run: a single-target run gives a value
     3.3×10⁻¹³ and 1.6×10⁻¹³ away from the stored file, against E = 8.4×10⁻²⁶ and 6.8×10⁻²⁶ there. D 1414 agrees to all digits.
  2. `formula_all.py --refit` prints refit distances (1.9×10⁻⁹, 7.0×10⁻¹⁰, 7.8×10⁻⁹, 1.7×10⁻⁸) that differ from the Mac values quoted
     in FORMULA_FORMS.md (9.5×10⁻¹⁰, 6×10⁻⁹, 6×10⁻⁸, 1.1×10⁻⁷). The note says the refit is machine-dependent and the quoted
     values are the Mac's; the difference is expected but the command's output does not reproduce the quote here.
  3. The full regeneration command of LADDER_BAND.md, run with all 175 D of the file, exits 1 (checks and controls below).

## Deviations from the commands as written (all stated per row)

- `python3` on the sprite is `/.sprite/bin/python3`, which has no numpy, scipy, mpmath or python-flint. Every script ran with
  `~/venv/bin/python` (Python 3.14.4, numpy 2.5.4, scipy 1.18.1, mpmath, python-flint 0.9.0) in place of `python3`.
- The raw-data repository: `~/raw` belongs to another session, so I did not pull into it. I made my own blobless clone,
  `~/out1212/raw-clone` (fetch only, `--filter=blob:none`), and checked out only `I1098-mac-a`, `T73`, `T75` and `T85-mac`
  (sparse checkout). Commit `37f3fb7e`.
- `hp/jump.py` imports `hpkernel` at load time, and `check_numbers.py` imports it at its `hopf_law` check. Neither can run
  here. Where a quoted command could be run without the kernel's functions, I ran it through a stub module:
  `~/out1212/run_jump_nohk.py` (the stub is never called on the `series_check` path). `check_numbers.py` was run as written and
  then with its check function alone (`~/out1212/ladder_check_alone.py`, `formula_check_alone.py`).
- `ladder_band.py` writes `hp/data/ladder_fit_band.csv` by default. I gave it `--out` in my folder so the tracked file is untouched.
- `plot_delta.py` writes `../delta.svg` by default. I gave it `-o` in my folder.
- The regeneration of `ladder_fit_band.csv` used all 175 D of the stored file (162 `row`, 12 `check`, 1 `open`). The note says
  "143 targets in one run" and that the series and held-bias rows come from other runs. I did not run those other runs
  except for the three held D below.

## Results

Verdicts follow the rule in the control section. "Numbers" are the quotes in the note that the command's output prints, compared to the digits quoted.

| # | Note | Command (as written, from the stated directory) | Verdict | Numbers and evidence |
|---|---|---|---|---|
| 1 | FORMULA | `cd hp && python3 short_forms.py` (with `~/venv/bin/python`) | fails (timeout): killed at the 600 s limit, no output | Started 16:50, killed 17:00. No numbers printed. The note's short-form table is not checked. |
| 2 | FORMULA | `cd hp && python3 short_forms.py --selftest` | runs, exit 0, about 10 min (at the limit) | `selftest ok`; the planted misses lie inside their spreads; control 1 widens (1.1×10⁻⁵ vs 7.6×10⁻¹¹), control 2 is outside. The note quotes no selftest numbers. |
| 3 | FORMULA | `cd solver/data && python3 ../formula.py` | runs, numbers match | 42 cells of the power series table (rows 0 to 10; the fixed and dash cells skipped) and 6 prose numbers (1.6×10⁻⁸, 2.3×10⁻⁹, 1.45×10⁻⁹, 2.30×10⁻¹⁰, 3.5×10⁻¹⁰, 7.5×10⁻¹¹) all MATCH. Printed measured 3.48×10⁻¹⁰ and 7.48×10⁻¹¹. |
| 4 | FORMULA | `cd solver/data && python3 ../series_digits.py --check ../../notes/FORMULA_FORMS.md` | runs, numbers match, exit 0 | Checks (a) to (d) pass on 21 coefficients. The tolerance and bound lines are the ones item 3 compares. |
| 5 | FORMULA | `cd solver/data && python3 ../formula_all.py --refit` | runs, differs (by 2× to 9×, machine-dependent) | Printed: refit − stored Δ 1.9×10⁻⁹ on 4–30.2, +7.8×10⁻⁹ at D 61, +1.7×10⁻⁸ at D 80; γ 7.0×10⁻¹⁰. Quoted (Mac, same note): 9.5×10⁻¹⁰, 6×10⁻⁸, 1.1×10⁻⁷ at D 61 and 80, 6×10⁻⁹ for γ. The script's docstring says `--refit` is machine dependent. |
| 6 | FORMULA | `cd hp && python3 formula_cut_fit.py --data-commit 437b82a5 --verify` | runs, numbers match (exit 0) | `verify ... PASS, byte for byte` (note: "exits 0 on a byte-for-byte match"). |
| 7 | FORMULA | `cd hp && python3 formula_cut.py` | runs, numbers match (exit 0) | Largest misses 2.2×10⁻¹⁰, 6.9×10⁻¹⁰, 8.9×10⁻¹², 5.5×10⁻¹⁶, 5.4×10⁻¹⁵ and 5.3×10⁻⁹ at D 4.25, 3.47 σ, 1214 points, Δ∞ 1.643893745, Δ(3) 1.919, 23 sign changes: all MATCH (12 items). Check (2) is 2×10⁻⁵⁸ at most, the note's "10⁻⁵⁸". |
| 8 | FORMULA | `cd hp && python3 formula_cut.py --mutate` | runs, control fires (exit 1, as the note says) | Check (1) fails at 999.89 σ, the note's "1000 times the error". |
| 9 | FORMULA | `cd solver/data && python3 ../plot_delta.py --raw DIR` (`-o` in my folder; DIR = my sparse clone with T73, T75, T85-mac) | runs, numbers match (exit 0) | `T73 and T75 ... against the formula: 4.3e-08` (note: 4.3×10⁻⁸ ✓). The median 2.6×10⁻⁸ is not printed by this line; not checked. Its first run failed for the missing T85-mac folder, which was then added. |
| 10 | LADDER | `cd hp && python3 i1087/predict.py RAW/I1098-mac-a/ladder_records --targets=<175 D> --seeds=40 --out=PREFIX` (RAW = my clone) | runs, numbers match the stored file; exit 1 | Exit 1 at the note's documented points: D 1414 coverage FAIL (80%, 68%, 70% against 90%, E 8.04×10⁻²⁶, F_t 1.53 ✓ as the note says); the shift control does not fire for this list (the note says the far D need their own `--shift_record`). The regenerated `PREFIX.csv` gives the same 175 rows as the stored file: 1750 of 1750 fields equal, input fingerprint equal. Ran in about 3 min. |
| 11 | LADDER | `cd hp && python3 i1087/ladder_band.py PREFIX.csv --out=<my folder>` | runs, numbers match, exit 0 | 175 rows (162 row, 12 check, 1 open). Compared with `hp/data/ladder_fit_band.csv`: 1750 of 1750 fields equal. |
| 12 | LADDER | `cd hp && python3 i1087/predict.py ... --targets=1414 --shift_record=1291` | runs, exit 1 as the note says | Coverage FAIL at 1414 (documented open); control shift fires. E and Δ equal the stored file to all 40 digits. |
| 13 | LADDER | `... --targets=2828.427125 --shift_record=2828` | runs, differs (Δ by −3.3×10⁻¹³; E agrees to 10 digits) | Check PASS, shift fires. Δ = 1.647558421011844974518715477… vs stored 1.647558421012173508396498… (E 8.447958397730×10⁻²⁶ vs stored 8.447958397476×10⁻²⁶, agree to 10 digits). See discrepancy 1. |
| 14 | LADDER | `... --targets=5656.854249 --shift_record=5555` | runs, differs (Δ by +1.6×10⁻¹³; E agrees to 10 digits) | Check PASS, shift fires. Stored Δ 1.645726967109388…, this run 1.645726967109547…. See discrepancy 1. |
| 15 | LADDER | `... --targets=2828.427125` (no `--shift_record`, one target) | runs, differs (by −3.3×10⁻¹³, the same as row 13) | Shift control does not fire (note's far-record rule). Shows the value depends on the target list, not on the shift flag. |
| 16 | LADDER | `cd hp && python3 export_delta_all.py RAWDIR --verify` | not run | Needs the pinned tree of `hp/pinned_raw.sh` (a worktree of commit `a4f16c63`: 30,057 files in many folders, e.g. 761 in `I940-dh610`). I did not build or fetch it: too large for this budget. |
| 17 | LADDER | `cd hp && python3 jump.py series_check` | fails (error) as written: `ModuleNotFoundError: hpkernel` | With the stub (`run_jump_nohk.py`): runs, exit 0, `series_delta: 12 of 16 D ... 16 equal the file's value and E`. |
| 18 | LADDER | `cd hp && python3 jump.py series_check --mutate=old` | fails (error) as written, import as row 17 | With the stub: exit 1, DIFFERS at 340 to 390 (control fires, as the note says). |
| 19 | LADDER | `cd hp && python3 track_c.py chain_rows` | runs, numbers match, exit 0 | `153 stored in delta_series.csv, 153 selected from the tables: equal` (note: "checks the 153" ✓). |
| 20 | LADDER | `cd hp && python3 track_c.py chain_rows --mutate=old` | runs, control fires, exit 1 | `0 selected ... DIFFER` (note: "exits 1" ✓). |
| 21 | LADDER | `cd hp && python3 err_classes.py check` | runs, exit 0 | `verify: 2541 rows ... 0 problems`. |
| 22 | LADDER | `cd hp && python3 err_classes.py check --mutate=terms` | runs, control fires, exit 1 | C10, C11 and C13 trip (note: "still trips C11" ✓). |
| 23 | LADDER | `python3 check_numbers.py ladder_fit_band` (repo root) | fails (error) as written: `ModuleNotFoundError: hpkernel` | The command runs all checks and ignores the name; it dies at `hopf_law`. |
| 24 | LADDER | `check_numbers.ladder_fit_band` alone (`~/out1212/ladder_check_alone.py`) | runs, numbers match: 83 of 83 items pass; shift control fires (2 failures) | Covers the direct − fit and E quotes of the table (the note's "checked against the direct solves") and the held and series rows. |
| 25 | FORMULA | `check_numbers.formula_table` and `formula_refit` alone (`formula_check_alone.py`) | runs, numbers match: 4 of 4 and 10 of 10 pass | Not the full run (it needs `hpkernel`). |
| 26 | LADDER table | E column, prose E values, the fit value at D 245.637 and the weak-pivot E ranges, against the regenerated file | runs (compare.py), numbers match: 27 of 27 | Includes `direct − C = −1.83×10⁻²¹` (computed from the note's 40-digit direct value and C); the direct − fit column and err_sum are covered by row 24 and not recomputed. |
| 27 | FORMULA table + prose + cut | compare.py items from the logs of rows 3, 4, 7, 8 | numbers match: 49 of 49 (FORMULA), 12 of 12 (cut) | One boundary item: the note's ρ max 3.6×10⁹ against printed 3.55×10⁹ (MATCH only by round-half-even at 3 digits; the printed value cannot decide it). |

Quote count: 49 + 27 + 12 = 88, of which 88 MATCH. The `numbers match` verdicts in rows 3, 6, 7, 9, 11, 19, 24, 25, 26 and 27 rest on these counts.

## Control

Pass rule (written before the comparison on the real logs, above). Run:

    ~/venv/bin/python ~/out1212/compare.py --control

Result: `control: 88 MATCHing quotes altered by ±1 in the last digit; 88 of 88 flagged in both directions`, exit 0
(first run: 76 of 76, exit 0). Each quote was altered by +u and −u and each altered version DIFFERs from the printed value.
The control checks the comparison rule, not the numbers: a printed value that rounds to the quote can only be unmatched by a
one-unit change, so it is a test of the unit and rounding code. Items with 3 digits and an exact half (3.55 against 3.6) are
where the rule can go wrong; see row 27.

Also run: `~/venv/bin/python ~/out1212/compare.py` (88 of 88 MATCH, exit 0).

## Commands that produce these numbers

    cd ~/w1212/hp && ~/venv/bin/python short_forms.py --selftest                      # row 2, ~10 min
    cd ~/w1212/solver/data && ~/venv/bin/python ../formula.py                          # row 3
    cd ~/w1212/solver/data && ~/venv/bin/python ../series_digits.py --check ../../notes/FORMULA_FORMS.md   # row 4
    cd ~/w1212/solver/data && ~/venv/bin/python ../formula_all.py --refit             # row 5
    cd ~/w1212/hp && ~/venv/bin/python formula_cut_fit.py --data-commit 437b82a5 --verify   # row 6
    cd ~/w1212/hp && ~/venv/bin/python formula_cut.py ; ~/venv/bin/python formula_cut.py --mutate   # rows 7, 8
    cd ~/w1212/solver/data && ~/venv/bin/python ../plot_delta.py -o ~/out1212/delta_plot_test.svg --raw ~/out1212/raw-clone   # row 9
    cd ~/w1212/hp && ~/venv/bin/python i1087/predict.py ~/out1212/raw-clone/I1098-mac-a/ladder_records --targets=$(cat ~/out1212/targets.txt) --seeds=40 --out=~/out1212/pred_all   # row 10
    cd ~/w1212/hp && ~/venv/bin/python i1087/ladder_band.py ~/out1212/pred_all.csv --out=~/out1212/ladder_fit_band_regen.csv   # row 11
    cd ~/w1212/hp && ~/venv/bin/python i1087/predict.py ~/out1212/raw-clone/I1098-mac-a/ladder_records --targets=1414 --seeds=40 --shift_record=1291 --out=~/out1212/pred1414   # row 12
    ... --targets=2828.427125 --shift_record=2828 --out=~/out1212/pred2828   # row 13
    ... --targets=5656.854249 --shift_record=5555 --out=~/out1212/pred5656   # row 14
    ... --targets=2828.427125 --out=~/out1212/pred2828_default   # row 15
    cd ~/w1212/hp && ~/venv/bin/python -I ~/out1212/run_jump_nohk.py series_check [--mutate=old]   # rows 17, 18 (stub)
    cd ~/w1212/hp && ~/venv/bin/python track_c.py chain_rows [--mutate=old]            # rows 19, 20
    cd ~/w1212/hp && ~/venv/bin/python err_classes.py check [--mutate=terms]            # rows 21, 22
    ~/venv/bin/python ~/out1212/ladder_check_alone.py ; ~/venv/bin/python ~/out1212/formula_check_alone.py   # rows 24, 25
    ~/venv/bin/python ~/out1212/compare.py [--control]                                 # rows 26, 27, control

Scripts: `~/out1212/compare.py`, `spec.py` (the quoted numbers with their printed values, read from the note and the logs),
`run_cmd.sh` (runner, `nice -n 10`, 600 s limit), `run_jump_nohk.py`, `ladder_check_alone.py`, `formula_check_alone.py`.

## Could not do, and why

- `short_forms.py` (row 1): ran to the 600 s limit and was killed, with no output. Its table is therefore not checked here.
- `export_delta_all.py --verify` (row 16): needs the pinned raw tree (30,057 files), not fetched.
- Full `check_numbers.py` (row 23) and `jump.py` as written (rows 17, 18): need `hpkernel`, which needs the Rust build (not done, per the brief).
- The other LADDER runs (the 1-target and 13-target runs the note cites for the series and held rows, and the `--shift_record` runs
  for the other D): not run except rows 12 to 15.
- Mac refit values (row 5): cannot be reproduced on this machine; the note attributes them to the Mac.
- The median 2.6×10⁻⁸ in FORMULA_FORMS.md (row 9) is not printed by the line I ran; not checked.
- The chain rows' distances (6.0×10⁻¹¹ to 4.9×10⁻⁹ and 1.8×10⁻⁹ to 3.0×10⁻⁷) and err_sum column of the direct-solve table need the
  chain data and direct solves: not recomputed here (row 24 covers the table's direct − fit and E through `check_numbers`).
