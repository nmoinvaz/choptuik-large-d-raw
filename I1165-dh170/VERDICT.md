# I1165-dh170 verdict: the sprite's #1165 fix against a rerun, and the regeneration it needs

Reviewed: `origin/wip/i1165-sprite` (3 commits, 208f42f5, ce436d6a, 69f4f12f); report = #1165 comment 7394759691.
Review branch `wip/i1165-review` = 7ad89f98 (8 commits on origin/main 6acc54d6), worktree `~/Source/choptuik-1165rev`.
Run on dh170, 2026-12-03 22:54 to 23:28 UTC, `~/Source/choptuik-large-d/.venv`, `nice -n 10`, python-flint 0.9.0. Raw tree for
the regeneration: `~/Source/raw-pinned` (`hp/pinned_raw.sh`: raw a4f16c63 plus 13 overlays). Logs in `logs/`, commands in
`logs/commands.txt`, `logs/commands_b.txt`, `logs/regen/commands.txt`, `logs/regen3/commands.txt`.

## Verdict

The fix is right and its report holds in every figure I could check. Two things the report did not have:
a list of quoted numbers that is 10 fold quotes short, and a stored file (`track_c_fold.json`) that was already stale.
The regeneration is done by the documented commands; the data, the notes and `check_numbers.py` are on the branch.
`check_numbers.py --selftest` fails on 8 items, all of them the README's text at two sites (below), and passes 2374 of 2374
with the proposed README text (tried on a temporary copy, not committed).

## Step 1 and 2: the cherry-pick and the reruns

| # | check | report | rerun | verdict |
|---|---|---|---|---|
| 1 | cherry-pick of the 3 commits onto 6acc54d6 | | no conflict; every file equals the sprite's except `check_numbers.py` (main's `gamma_tau_3044`) | OK |
| 2 | `dd_parts.py check` | exit 0 | exit 0 (P1 to P3, S1 0 lines, S2 8 files) | OK |
| 3 | `--mutate=text`, `--mutate=source` | exit 1 each | exit 1 each (P3 fails; S1 names `hp/track_c.py:418`) | OK |
| 4 | `--root=<old tree>` | exit 1, S1 11 lines in 8 files, S2 8 files | the same | OK |
| 5 | `parts_diff.py OLD OLD --mutate=blind`, `parts_quoted.py --selftest` and `--mutate=absent`, `parts_items.py OLD NEW --mutate=same` | each as the note says | exit 0; exit 0 and 1; exit 0, "0 of 31 items move" | OK |
| 6 | `parts_rerun.sh`, old and new tree | every command exit 0 | every command exit 0 | OK |
| 7 | Δ(250) and E from `track_c.py real` | 1.684955205950 to 1.684955205949; 8.13×10⁻¹¹ to 9.07×10⁻¹¹ | the same; 49 of 187 printed numbers differ | OK |
| 8 | `delta_series.csv` | 170 of 170 rows differ, at most 7.7×10⁻¹²; 687 of 1531 numbers | the same (7.74×10⁻¹² at most) | OK |
| 9 | the old code against main's stored `delta_series.csv` | identical byte for byte | identical byte for byte | OK |
| 10 | quoted items that move | 13 of 31 | 13 of 31 (12 quoted, the 13th is the degree-18 limit printed in `eeg_gap.txt`) | OK, but incomplete (D1) |
| 11 | `track_c_fold.json` against the old code | differs, cause not traced | differs; cause traced (D2) | OK |

## Step 3: regeneration

By the documented commands only, on the pinned raw tree.

| # | command | result |
|---|---|---|
| 1 | `export_delta_all.py <pinned raw> --verify` on the old tree (baseline) | exit 0, 2539 of 2539 (after D6's overlays; exit 1 on the unmodified pinned tree) |
| 2 | `track_c.py csv`, `track_c.py real` | exit 0; 170 of 170 rows differ from the old file |
| 3 | `export_delta_all.py <pinned raw>`, then `--verify` | exit 0, 2539 of 2539 rows equal their sources; 12 rows change (the series rows, D 260 to 390): Δ by 2.2×10⁻¹³ to 1.8×10⁻¹², err by up to 12% |
| 4 | `--verify --mutate=series` (control) | exit 1, 2537 of 2539 |
| 5 | `--lam_screen`, `--lam_screen --mutate=lam` and `lam_pred` | 344 of 344 as before; the controls exit 1 (338 and 343 of 344) |
| 6 | `--interp_check` and `--mutate=interp` | 16 of 16; control exit 1 (0 of 16) |
| 7 | `compare_published.py`, `compare_gamma_published.py` | exit 0; no change |
| 8 | `make_all_values.py` | exit 0; `all_values.csv` takes the 12 rows |
| 9 | `track_c_fold.py run --out=data/track_c_fold.json` | exit 0 (274 s); 540 of the JSON's lines change |
| 10 | `track_c.py planted` | exit 0 (calibration 0.23, F 1.00) |
| 11 | `plot_solver_limits.py <pinned raw>` | exit 0; 9 lines of `hp/solver_limits.svg` |
| 12 | `update_delta.py <pinned raw>` on the final tree | exit 0, 37 ok, 4 skipped (no rows: chain, projector, qd_neighbours, one_sided); every table 0 new, 0 changed, 0 gone; the tree stays clean |

## Step 3: the notes and `check_numbers.py`

| file | edit |
|---|---|
| `notes/LARGE_D_WALL.md` | table 623 to 625; 664 to 666; 677; 680 to 682; 1512 to 1513 |
| `notes/QUAD_DOUBLE.md` | 955 to 957 |
| `notes/LARGE_D_BASICS.md` | 309 |
| `notes/DD_PARTS.md` | the table of moved numbers (line numbers corrected, 10 fold quotes added, a = 0 row), the regenerated files, other copies |
| `check_numbers.py` | `proposed_readme` and `series_rows` (series quotes), `track_c_fold` (13 quotes and 3 snippets) |

`check_numbers.py` (full) and `--selftest` after the edits: 2366 of 2374 pass, and 2374 of 2374 reject a one-unit shift.
The 8 failing items, each failing on "text missing" in the README and on nothing else:

| # | check | item | README site |
|---|---|---|---|
| 1 | `proposed_readme` | the series at D 250 | README.md:551 |
| 2 | `proposed_readme` | its E at D 250 | README.md:552 |
| 3 | `proposed_readme` | the series at D 300 | README.md:551–552 |
| 4 | `proposed_readme` | its E at D 300 | README.md:552 |
| 5 | `proposed_readme` | the series at D 400 | README.md:552 |
| 6 | `proposed_readme` | its E at D 400 | README.md:552 |
| 7 | `track_c_fold` | smallest bound | README.md:2027 |
| 8 | `track_c_fold` | largest bound | README.md:2027 |

With the README text of `proposed_README.diff` applied (a temporary edit, reverted): `check_numbers.py` 2374 of 2374.

## What differs from the report

| # | item | report | rerun |
|---|---|---|---|
| D1 | quoted numbers that move | 13 of 31 items (README 551–552, 2028; notes) | 10 more fold quotes move and are checked by `track_c_fold` (range 2.3–3.0 to 2.5–3.3×10⁻¹⁰, 1.4 to 1.3×10⁸, shift over E 1.4–2.6 to 1.6–2.5, residuals 7.1–8.5σ to 7.5–9.0σ, real 2.76σ to 2.74σ, first change 1.0–2.4 to 0.9–2.3×10⁻¹⁰) |
| D2 | `track_c_fold.json` older than the code | cause not traced | the data tables changed after 2026-11-15: the tree at commit 3fdedb48 reproduces the stored file with 0 differing leaves |
| D3 | a = 0 line (LARGE_D_WALL 677) | "about 10⁻¹⁶ after" | 4.8×10⁻³⁰ after regeneration (7.5×10⁻¹³, 5.6×10⁻¹⁴, 7.7×10⁻¹² before); `check_numbers` item now 5×10⁻³⁰ |
| D4 | line numbers | README 2028, LARGE_D_WALL 674 | README 2027, LARGE_D_WALL 677 (off by 1 and 3) |
| D5 | `chain_fit_vs_series.txt` "unchanged" | unchanged in main | true of the file; but it was stale before the fix (9 `delta_qd.csv` rows missing) and the fix changes the `delta_qd.csv` rows by at most 1.1×10⁻¹⁵. Not regenerated |
| D6 | `hp/pinned_raw.sh` | the documented `--verify` runs | on the unmodified pinned tree it fails (`I1072-dh370/solve_step3.jsonl` missing): the tau-mapped gamma's three folders (I1072-dh370, I1078-win2, I1078-dh370) are not in a4f16c63. Fixed in 7ef34ee8, tested on a fresh worktree (13 overlays) |
| D7 | other copies of the old numbers | none named | `LARGE_D_WALL.md:1130` (±8.1×10⁻¹¹), `findings.csv:189`, `REPRODUCTION.md:200`, `hp/parts_quoted.py --selftest` (looks for the old README digits), `hp/solver_limits.svg` title; none edited except the svg (below) |
| D8 | `track_c_direct.py` outputs | | in raw `I1095-mac` only; nothing in main quotes them |
| D9 | `hp/solver_limits.svg` | not named | its title carries the series err range; the committed file already differed from its generator (row counts), so the regeneration (9 lines) is its own droppable commit |

None of D1 to D9 changes the fix.

## Commits on `wip/i1165-review`

| commit | subject | note |
|---|---|---|
| aec9ae3b, 434de637, 0b4e099b | the sprite's three (dd_parts.py; parts_rerun.sh; DD_PARTS.md) | the DD_PARTS.md commit carries my edits folded in |
| 7ef34ee8 | pinned_raw: overlay the tau-mapped gamma's three raw folders | D6 |
| 272be5ae | Delta tables: regenerate the series rows from the parts' doubles | A: `delta_series.csv`, `delta_all.csv`, `all_values.csv` |
| 871eca7b | notes: requote the series values the regenerated rows move | B |
| fece234c | track_c_fold: regenerate the stored bounds and requote the fold's numbers | C: droppable with its notes |
| 7ad89f98 | solver_limits.svg: regenerate from the rebuilt delta_all rows | D: droppable |

## Proposed README text (the README is not edited here)

`proposed_README.diff` in this folder: README.md:551–552 and 2027.

## Proposed AGENTS.md bullet (under "Tools and how to run them")

- **Stored Δ parts:** `delta_all.csv`, `delta_qd.csv` and `delta_series.csv` store each Δ part as the `repr` of an f64.
  Read one with `hp/dd_parts.py` (`part(text)`, `total(row, names)`), never with `mp.mpf(text)`: the decimal is up to
  1.1×10⁻¹⁶ from the double, and Track C's σ floor of 10⁻¹⁶ turns that into a change of Δ(250) and its E.
  `python3 hp/dd_parts.py check` fails on a new reader that does.

## What this does not show

- No solver was run. The regeneration reads stored raw output.
- `chain_fit_vs_series.txt` and its plant file were not regenerated (D5), and `form_s.py` and `jump.py` were not run
  (they need `hpkernel` and a solve).
- The README and the papers are not edited.
