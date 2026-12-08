# I1220-win2/table_branch3: the gates of commit 3 of wip/i1220-tables, the #1231 lifts enter as dd rows (head 1ab4bd77)

Machine win2 (terminal t3b). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1220 (t5's order of 8 Dec 2026, with #1231).
Continues I1220-win2/table_branch2 (commits 1 and 2, head c6b821ad). Code worktree D:/choptuik-i1220t, branch pushed 21:17 UTC.

## What was done

| Step | Result |
|---|---|
| cherry-pick 53d2414b7 (mm5's `export_lowD.py`, branch wip/i1231-lift-rows) | clean, 0c9ec91c |
| overlay of I1231-dh170, -dh370, -macm3, -mm5 from raw origin/main 880f6e4ff into raw-pinned-i1177 | overlay_I1231.txt (out/ trees, 32 `lift_D*_points.jsonl`); the whole folders were checked out, the exporters read only out/ |
| `export_lowD.py --raw` and `export_dd.py --raw` rerun | export_lowD.log, export_dd.log: 232 rows of delta_dd_lowD.csv, 1263 of delta_dd.csv |
| byte comparison with mm5's committed files | **equal**, `git status` empty after the rerun; sha256_dd.txt: delta_dd.csv cf9d79d3..., delta_dd_lowD.csv 66406fab... against `git show 53d2414b7:...` |
| `export_lowD.py --raw --verify_lifts` | exit 0, 54 of 54 clean lift rows are a converged pass 2 record (verify_lifts.log) |
| `--mutate=lift` | exit 1, five rows (D 3.08125 M 384, 3.0875 M 384, 3.1 M 512, 3.125 M 384, 3.35 M 192): 53 of 58 (mutate_lift.log) |
| `export_delta_all.py --verify` | exit 0, 2545 of 2545 rows equal their sources, 45 of 45 cells of gamma_tau_lowD.csv (verify_all.log) |
| `export_delta_all.py --verify --mutate=dd` | exit 1, 2543 of 2545 (verify_mutate_dd.log) |
| `update_delta.py` on the pinned tree, first run | update_delta_c3.log, rc 1: all 62 ok but the two `err_classes.py check` runs (below) |
| `update_delta.py` on the committed head 1ab4bd77, rerun | update_delta_c3b.log, rc 0: 64 ok, 0 FAIL, 5 skips, every table 0 new 0 changed 0 gone (the tree is a fixed point) |
| `check_numbers.py --selftest` | cn_c3_self.log: 2606 of 2608 shifted values rejected, 18 of 18 input mutations rejected (commit 2 had the same counts; which two checks are not caught was not compared) |

## The one fix outside the order: data/err_kinds.csv (commit 1277abe4)

`err_classes.py check` failed on the first run: the registry cites `hp/export_lowD.py:213` for dM and `:253` for dM neighbours, and the lift
reader added above `build()` moved those lines to 254 and 311 (update_delta_c3.log, update_delta_c3.stderr). The two citations are changed
and nothing else; err_classes_*_after_fix.log: `check` 0 problems (2545 rows), `controls` rc 0, `check --table=data/gamma_all.csv` rc 0.
It is its own commit, so it can be folded into mm5's or dropped.

## The 30 rows (table_diff_c3.txt; mm5's expectation in mm5_changed_rows.csv, from raw I1231-mm5/enter)

Every expectation of mm5 and t5 is confirmed:

| Claim | Measured |
|---|---|
| 30 of 1263 dd rows change, D 3.0475 to 3.8, kind stays dd, no row added or lost | 30 changed in delta_all.csv and in delta_err_terms.csv (same 30 D), 0 added, 0 gone; 9 at D <= 3.15, 21 at D >= 3.175 |
| the 30 rows against mm5's changed_rows.csv (M old and new, Delta, err, err_kind, seconds) | no disagreement |
| 6 rows go from err 1.3e-9 (dM neighbours) to dM | D 3.72, 3.74, 3.75, 3.76, 3.78, 3.8: err 1.3e-9 -> 5.5e-15, 5.3e-15, 4.6e-15, 3.7e-15, 1.9e-15, 6.7e-16 |
| the other 24 | dM -> dM |
| 5 published_diff values move, no match flips | D 3.175 (2.14e-10 -> 2.09e-10), 3.72 (-2.62e-8 -> -2.69e-8), 3.74, 3.75, 3.76, all against EEGJ2026; in delta_published_compare.csv 18 rows move (ours_Delta, ours_err), 5 in `diff`, 0 in `within` |
| size of the moves | abs(dDelta) 2.2e-16 (D 3.68) to 6.9e-10 (D 3.72); over err_old 5.0e-6 to 0.53, median 0.0038; err_new over err_old 4.4e-11 to 0.05; err_new at most 5.4e-12 (D 3.175) |
| M steps | 160->256 x7, 80->160 x6, 320->384 x3, 128->256 x3, 384->512 x2, 256->384 x2, 256->320 x2, 192->256 x2, 192->320, 160->320, 128->160 |

Columns that move in delta_all.csv: Delta, M, seconds, err, err_kind, source, published_diff, Delta_q0, Delta_q1.

Side effect: the `--mutate=dm_neighbours` control of update_delta.py now reports "no dm_neighbours rows, so nothing to mutate" (exit 2, a skip).
It fired at commit 2. The rule is still in export_lowD.py (line 311) but no row of the table uses it, so its control is dormant.

## check_numbers.py

cn_c3_default.log 2562 of 2608 (commit 2: 2564), cn_c3_full.log 2591 of 2637 (2593). The two new failures are quotes that the lifts move,
in `table_errs_all` (check_numbers.py lines 4036 and 4041), neither tied to a README or notes text by the check:
`low-D rows with the neighbouring dM` computed 0, quoted 6, and `M 80 err at 3.72 (dM neighbours)` computed 5.5e-15, quoted 1.3e-9.
check_numbers_lift_quotes.patch (edit_check_numbers_c3.py makes it) changes them to 0 and to `M 160 err at 3.72 (dM)` 5.5e-15. It is not applied on the branch.
With it and commit 2's I1220-win2/table_branch2/check_numbers_notes_quotes.patch together (`git apply` takes both): cn_c3_patched_default.log
2604 of 2608, the four left being the ones of commit 2 (notes "209 rows in all", README "7.1e-20 to 3.7e-18", README line 93's "44 full solves"
and "D = 100-5e4"); cn_c3_patched_self.log 2607 of 2608 shifted values rejected, 18 of 18. (The `.rc` files are 1 where a quote fails.)

## Figures and all_values.csv

make_all_values_c3.log: 2960 rows, 30 changed (all_values.csv, commit 1ab4bd77). figs_check/compare.txt and figs_c3.log: of the eight figures the
branch's figs_below216.sh makes, error_sizes.svg and solver_limits.svg change (the dd rows' err and the low-D points); six are the same.
Of the four low-D figures regenerated into the scratchpad, lowD_values, lowD_limits and lowD_sqrt change with the lifts and lowD_logslope does not;
none of the four committed hp/lowD_*.svg equals a regeneration at commit 2 either. No figure file is changed on the branch.

## README lines that would go stale (not edited; from mm5's list and a grep of the README at 1ab4bd77)

- README line 454, the table row "3.04375 (the T105 leg, M = 384, ...)": still true. The I1231 lifts have no record at D 3.04375 (the first is D 3.0475), and its
  delta_all.csv row is unchanged (M 384, err 8.8e-11, dM). mm5 flagged this line; against this branch's tables I find no change to it.
- lines 415 to 416 and 419 to 420, "M = 80 alone at D >= 3.7, where M 80 -> 96 is 1.2e-9": no D has M 80 as its best now (D 3.72 to 3.8 are M 160 and above).
- any quote of the six dM neighbours rows (err 1.3e-9 at D 3.72 to 3.8).
