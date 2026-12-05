# I1185-sprite1: the sprite's #1185 result (REPORT, patches, small outputs): every fit on the k20 and k22 stage paths through la

Machine: choptuik-sprite1 (Fly sprite, x86-64 Linux, Python 3.14, numpy 2.5.4, python-flint 0.9.0, multidouble 6.8.0). The sprite ran on 2026-12-05 01:24 to about 02:50 UTC from main `fc8af861`; its worktree and `~/out1185b` were not committed or pushed.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185

This folder is the sprite's text output as t5 handed it to the independent review on dh370 (`I1185-dh370/`). The review applied `changes.patch` on origin/main `24b2a3b2` (branch `wip/i1185b-review`).

## Contents

| Path | What it holds |
|---|---|
| `REPORT.md`, `TASK.md` | the sprite's report and the task it was given |
| `changes.patch` | the change: 17 files, sha256 `ea510559f7b31d19...` (`git diff` of the sprite's worktree, new files added with `git add -N`) |
| `alt_shared_raw.patch` | optional, on top of `changes.patch`: `entire_cert.py` `resummed` and `plot_selection.py` `root` left on `np.polyfit` with measured exemptions in `check_la_sites.py` |
| `compare_rows.txt`, `rows_k20.csv`, `rows_k22.csv`, `watch_rows.md` | change of each quoted row against the stored file, in units of its last digit |
| `items_*.json` | `check_numbers` items per variant (`stored`, `before`, `after`, `ext3`, `tree`, `ctrl*`) and per check set |
| `summary_tables.txt` | the audit tables per tree (committed, before, after, ext3) |
| `fit_sites_{before,after,ext3}.txt`, `closure_k20.txt`, `closure_k22.txt`, `callers.txt` | fit sites per stage, the raw sites left in the import closure, the callers of the shared functions |
| `diff_keys_inplace_vs_stored_k2?.txt`, `rec_diff_k2?.txt`, `ratio_law_probe.txt` | key diffs of the regenerated stored files, estimator differences of the plant records, the ratio-law probe |
| `snapshot_after.diff`, `run.log` | a snapshot of the worktree diff and the sprite's run log |

## Not in this folder

The sprite's `scripts/` and `logs/`, its `table_*/float64_audit.csv`, `rundir_*`, `p5/` and `svg/` folders, and the 767 MB of full outputs (`ck/`, `tree_after/`, `alt_tree/`, `tree_ext3/`) stayed on the sprite and t5's machine. REPORT.md names them in its section 9; the review's own reruns of the same stages are in `I1185-dh370/`.
