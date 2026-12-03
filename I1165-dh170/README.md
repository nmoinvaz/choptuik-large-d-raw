# I1165-dh170: review of the sprite's #1165 fix (stored Delta parts read as doubles), rerun, regeneration

Machine: dh170 (Linux x86-64, 8 threads, python-flint 0.9.0, `~/Source/choptuik-large-d/.venv`). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1165 (report: comment 7394759691, branch `origin/wip/i1165-sprite`).
Review branch: `wip/i1165-review` (worktree `~/Source/choptuik-1165rev`, the sprite's 3 commits cherry-picked onto origin/main
6acc54d6, then my commits). Old tree = `git archive origin/main` (6acc54d6) with `hp/parts_rerun.sh` copied in.

## Criteria (written before the runs)

1. The three commits (208f42f5, ce436d6a, 69f4f12f) cherry-pick onto origin/main; every file they touch equals the sprite's
   except `check_numbers.py` (main's `gamma_tau_3044` is the only other difference).
2. `dd_parts.py check` exits 0 on the new tree; `--mutate=text` and `--mutate=source` exit 1; `--root=<old tree>` exits 1 with
   S1 naming 11 lines in 8 files and S2 8 files. The three comparators' controls (`parts_diff OLD OLD --mutate=blind`,
   `parts_quoted --selftest` and `--selftest --mutate=absent`, `parts_items OLD NEW --mutate=same`) behave as the note says.
3. `parts_rerun.sh` on the old and the new tree: every command exits 0. Figures to confirm: Delta(250) 1.684955205950 ->
   1.684955205949 and E 8.13e-11 -> 9.07e-11; `delta_series.csv` exact sums differ in 170 of 170 rows (at most 7.7e-12), 687
   of 1531 numbers; the old code reproduces main's `delta_series.csv` byte for byte; `chain_fit_vs_series.txt` unchanged in
   main; `track_c_fold.json` already differs from the old code; 13 of 31 quoted items move.
4. Regeneration by the documented commands only: `track_c.py csv` (`delta_series.csv`), `track_c.py real`, the pinned raw
   tree (`hp/pinned_raw.sh`), `export_delta_all.py <pinned raw>` then `--verify`. Baseline first: `--verify` on the old tree
   against the pinned raw. After regeneration `--verify` must pass its series rows and the series fingerprint, and change no
   row but the 12 series rows (and rows copied from them).
5. `check_numbers.py --selftest` after the notes' copies are updated: fails only on the README items whose numbers change.
   Each failure is listed by name.
6. A control that fires on real data stops the work until the cause is known; no threshold is loosened.

## Contents

- `VERDICT.md`: the verdict, the figures against the report, the regeneration, the 8 failing README items, the
  differences D1 to D9, the commits of `wip/i1165-review` (7ad89f98).
- `proposed_README.diff`: the README text proposed for lines 551–552 and 2027 (not applied).
- `run1.sh`, `run2.sh`, `run3.sh`: the commands, in order (checks and reruns; regeneration; controls and checks).
- `logs/`: one log and exit code per command of step 2 (`NN_*`), the baseline `--verify` and `--lam_screen` on the old tree
  (`b*`), the old and new reruns of the readers (`rerun_old/`, `rerun_new/`), the regeneration (`regen/`), its
  controls and the final `check_numbers.py` runs (`regen3/`), with `commands*.txt`.
