# I1106-dh170 verdict: the sprite's #1106 report against a rerun

Reviewed: `origin/wip/i1106-sprite` 7469a52f, report = #1106 comment 7392814545. Rerun on dh170, 2026-12-03 22:3x UTC,
`~/Source/choptuik-large-d/.venv` (python 3.14, python-flint), `nice -n 10`. Every command of the report's table was run
(logs/NN_*.log, .rc); exit codes in commands.txt.

## Commands

All 21 `err_scatter.py` commands have the report's exit code. `up6` and `premise` repeat bit for bit (20 against 09, 21
against 06, INFO lines included). `table` equals the committed `hp/data/err_scatter.csv` in every column.

## Figures

| # | check | report | rerun | verdict |
|---|---|---|---|---|
| 1 | qd scatter, p*, plateau (R1) | 4.84e-24, p* 10, 4.79e-24 to 5.23e-24 | 4.84e-24, p* 10, 4.79e-24 to 5.23e-24 (p 10 to 24) | OK |
| 2 | qd stated err against scatter | err 2.4e-23, 5 times | 2.4e-23, sigma/err 0.2 | OK |
| 3 | text reading of qd rows (P2) | 2.97e-17, from Delta column 4.84e-24 | 2.97e-17, 4.84e-24 | OK |
| 4 | text minus f64 of Delta_q0 (P1 INFO) | rms 3.14e-17, max 9.95e-17, planted 4.8e-17 | 3.14e-17, 9.95e-17, 4.81e-17 | OK |
| 5 | dd runs as f64 (P3) | 3.2e-21, 5.4e-20, 3.0e-19, 6.8e-19, 2.4e-18, 2.0e-17 | 3.223e-21, 5.447e-20, 3.037e-19, 6.833e-19, 2.426e-18, 1.990e-17 (T48-up70) | OK |
| 6 | dd runs as text | 3.6e-17 to 4.2e-17 | up7 to up12 3.6e-17 to 4.2e-17; local-up14 4.38e-17, T48-up70 4.30e-17 | BAD (range omits two runs) |
| 7a | up6 scatter | 1.63e-15 | 1.633e-15 (table, p 8) | OK |
| 7b | up6 max departure from the fit | 8.7e-15 | printed by no listed command; a separate fit at p 8 gives 8.683e-15 | BAD (not reproducible from the listed commands; the figure itself holds) |
| 8 | up6 unconverged counts | 37 of 149 above 1e-16, 19 above 1e-15, max 9.1e-15 | 37, 19, 9.1e-15 | OK |
| 9 | up6 final F | median 5.0e-15, max 1.7e-11, up7 2.8e-26 | 5.0e-15, 1.7e-11, 2.8e-26 | OK |
| 10 | up6 residual on dDelta_est (U1) | slope -0.927, r -0.963, +est 5.7e-18, -est 3.2e-15 | -0.927, -0.963, 5.72e-18, 3.24e-15 | OK |
| 11 | planted slope (E3) | -0.926 | -0.926 | OK |
| 12 | up6 offset from up7 (U4) | 6.24e-15 +- 3.4e-17 | 6.24e-15 +- 3.4e-17 | OK |
| 13 | residual structure (R6) | -0.23, -0.14, -0.25, -0.08, -0.11, bound 0.27 | -0.226, -0.14, -0.246, -0.082, -0.109, 0.27 | OK |
| 14 | final F, start spread (R4) | 9.4e-52, 8.9e-28 | 9.4e-52, 8.9e-28 | OK |
| 15 | M 48 - M 32 (R3) | 2.3e-25 to 3.1e-25 at D 80 to 150, 2.2e-24 at D 68 | 2.3e-25, 2.9e-25, 3.1e-25; 2.2e-24 | OK |
| 16 | kt (R7), series tails times gain (R5) | at most 4.2e-29; 2.9e-23 | 4.2e-29; 2.9e-23 | OK |
| 17 | P4 fractions | 0.78, 0.87, 1.00; 34 up6 rows + 1 outside | 0.78, 0.87, 1.00; 34 + 1 (local-up17) | OK (1.00 is close to tautological: err = check + \|est\| against the curve the est corrected) |
| 18 | D 65.0117 kf 15 against kf 13 | -1.2e-15 | -1.33e-15, and the pair differs in M (kf15 row M 32, kf13 row M 48) as well as in kfreeze | BAD (figure) / the check is confounded |
| 19 | 19 text-reading lines in 13 files | 19, 13 | 19, 13 | OK |
| 20 | `wrap_prose.py` | 33 over 120, none in ERR_SCATTER.md | 32 on the branch and 32 on origin/main (identical lists), none in ERR_SCATTER.md | BAD (33 against 32; the tree differs by one line, not the branch) |
| 21 | `check_links.py` | exit 0, 1290 links | exit 0, 1290 links, 0 broken | OK |
| 22 | `check_numbers.py --selftest` | not run (no hpkernel) | exit 0, 2364 of 2364 pass, 2364 of 2364 reject a one-unit shift | OK (new) |

## Controls

| control | report | rerun | verdict |
|---|---|---|---|
| planted `--mutate=deg2` | exit 1 | exit 1 by E1 | OK |
| planted `--mutate=sign` | exit 1 | exit 1 by E3 | OK |
| planted `--mutate=dround` | exit 1 | exit 1 by E4 | OK |
| premise `--mutate=decimal` | exit 1 | exit 1 by P2 alone | OK |
| premise `--mutate=old` | exit 1 | exit 1 by P4 alone | OK |
| up6 `--mutate=sign` | exit 1 | exit 1, U1 flips to FAIL | OK |
| up6 `--mutate=err` | exit 1 | exit 1, but U2 to U4 fail without it: only the printed count changes (41 to 27 of 149), no verdict | BAD (cannot fail by itself) |
| causes `--mutate=F`, `tail`, `pin`, `kt` | exit 1, each fails R4, R5, R6, R7 only | R4, R5, R6, R7 respectively, with R1 to R3 as on real data | OK |
| causes `--mutate=err`, `dround`, `M` | exit 1 only because R1 to R3 fail | same: R1 to R3 fail on real data, so no verdict can move; dround changes R2's printed ratio, M changes R3's printed figure | OK as reported (BAD as controls) |
