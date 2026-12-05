# I1191-dh370: the float64 audit rebuild, planted_k19 real, the K22 plants' reproduction, the routed project fits and entire_cert's fits (items 1-5 of #1191): reruns, tables, controls

Machine: dh370-fedora (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB), `~/Source/venv-1169`: Python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, multidouble 6.8.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1191

Branch `wip/i1191`: items 1-3 are on main as `43d2d5c9`, `9d629e33` and `833f690d` (the commits `ffeaac0e`, `41d74078` and `45813a4b` that the item 1-3 folders name, before the rebase on main), then `9a472abf` (the second `formula_refit` renamed `formula_refit_dd`), `f5149e2c` (item 4) and `71257a0f` (item 5). Run 2026-12-05, every command at `nice -n 10`.

## Contents

| Path | What it holds |
|---|---|
| `audit/` | item 1: the documented rebuild of `data/float64_audit.csv` and `float64_audit_runs.csv`. `rebuild.sh TREE RUNDIR PILOT` runs `float64_audit_table.py --items` and the 7-argument form and byte-compares both files; `rebuild_head.log` is the run at `ffeaac0e` and `rebuild_final.log` at `45813a4b` (both end in "reproduces both files byte for byte") |
| `audit/runs3/` | `I1175-win2/runs2` plus the 3 runs the 7 unlisted checks needed (`run3.sh NAME` makes one), with their lines in `specs.txt`; the RUNDIR of the rebuild |
| `audit/pilot_head.json`, `pilot_old.json` | the pilot (`float64_audit.py` over `check_numbers.py`: every audited site with its calls and errors) on head and on `5f6039a5` with head's tools |
| `audit/items_head.json`, `items_old.json`, `t.csv`, `s.csv`, `t_old.csv`, `s_old.csv` | the check items and the two tables (`t`: runs, `s`: summary) built from head's and from `5f6039a5`'s tree; the old tree on this machine reproduces every row but the 13 `other_matter_sigma` rows (about 1% in err: machine float64 noise) |
| `audit/mut_*.log` | the builder's `--selftest --mutate=` with each of margin, exclude, notrun, transcription, resolved, stages and inventory: each prints `selftest: FAIL` with the rows the mutation must break (1 row, 4 for `margin`) |
| `audit/cn_item3.log`, `cn_selftest_item3.log` | `check_numbers.py` (2487 of 2487) and `--selftest` (2487 rows reject a one-unit shift, 14 of 14 input mutations rejected) at the item 3 tree |
| `rename/` | the rename of the second `formula_refit` (`check_numbers.py:1079`) to `formula_refit_dd`: `mutation_fires.txt` (the selftest's `formula_refit_dd` row, its a4 mutation, fires), `cn_rename.log`, `cn_selftest.log`, `rebuild_rename.log`, `pilot_rename.json`/`.log` (the pilot at the renamed check), `items_rename.json` |
| `audit/runs3/formula_refit_dlo10.*` | the run `hp/formula_refit.py --dlo=10` under the audit that the renamed check's inventory entry names (exit 1 is the documented A2 FAIL, not a crash); `specs.txt` has its line |
| `k4/` | item 4: the 12 raw `stage_project` fits of K15-19 and K21 through `la.polyfit`. `k??_base.out`/`.diff` is each stage run on the unrouted code and `k??_routed.out`/`.diff` on the routed code, in place, with `git diff` of the stored checks file; `planted_k??.routed.py` the scripts; `cmp_checks.py` compares two checks files leaf by leaf (routed against stored: `routed_vs_stored.txt`); `la_sites_control.txt` a raw `np.polyfit` planted back, reported at its line in each of the 6 scripts; `cn_item4.log`, `cn_selftest_item4.log` the `check_numbers.py` run and its selftest at that tree; `items_item4.json` |
| `k5/` | item 5: `entire_cert.py` held to its fits. `measure_entire.py` and `measure_K22.json` the float64 effect of the four sites left (ratio_law, ratio_fit, svd, the kbar search; K 22, `scan45J1250`) against 60-digit mpmath and against a shift of kbar; `la_sites_control.txt` the raw `np.polyfit` at line 192 reported (1 left), `la_sites_final.txt` 0 left, 0 stale, `la_sites_selftest.log` `check_la_sites.py --selftest` (SELFTEST PASS, exit 0); `entire_cert.routed.py` the file at the commit |
| `k19/` | item 2: `planted_k19.py real --nodes scan41J1250`, `run_real.sh` makes the four runs, each in a copy of the data |
| `k19/plain`, `audit`, `real`, `stored` | `real.out` (last line `exit N seconds S`) and the written `planted_checks_k19.json`. `plain`: the stored records (exit 0, ratio 0.61 at arg11 as stored). `audit`: the 3 N0 scan41J1250 records removed, so the stage recomputes them here, as the audit's stage `real` does (exit 0, ratio 0.61 at arg11, noise_comparison within 1.3e-2 of the stored ratios and 7e-16 of the stored differences). `real`: `--mutate=real` (exit 1: K = 18 ratio 4.96 at arg18). `stored`: `--mutate=stored` (exit 1: the K = 18 reproduction check, difference 1.0e-8) |
| `k19/v0_control_stored/`, `v1_unconditional_control/` | the two earlier versions of the change: the difference against the stored control (still ratio inf at arg4 when the record is recomputed on another machine than the stored control), and against a control always run again (a plain run on stored records then mixes machines, ratio 1.15 at arg6) |
| `k19/k19_diag.py`, `k19_nodes.py` | the rows of the check from stored records (no rerun); sigma_k of the scan41J1250 nodes against the 960-bit ones |
| `k22/` | item 3: `planted_k22.py plants-check` on the stored records (`plain`: exit 0, largest difference 1.4e-12; `repro`: `--mutate=repro`, exit 1, 1.0e-8, checks file unchanged) |

The scan inputs (`scan3?J*`, `scan4?J*`) are not copied: they are in this repository's `solver/inner_amp/` at the commits above.
