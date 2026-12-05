# #1185: independent review of the sprite's result (I1185-sprite1)

Reviewer: dh370 runner, machine dh370-fedora (Fedora 45, i7-8700, 6 cores / 12 threads), `~/Source/venv-1169` (Python 3.14.10, numpy 2.5.4, scipy 1.18.1,
python-flint 0.9.0, multidouble 6.8.0). Every run `nice -n 10`. I had not seen the sprite's work before. Nothing in the code was changed beyond applying
`changes.patch`; the scripts that ran the checks are in `scripts/` and write only here.

Branch `wip/i1185b-review` on origin/main `24b2a3b2`: `git apply changes.patch` in six commits. `git diff origin/main HEAD` has sha256 `ea510559f7b31d19...`, equal
to `changes.patch`'s.

| Commit | Title |
|---|---|
| `cb524c40` | planted: route the fits of the k20 and k22 stage paths through la |
| `b967e259` | entire_cert, plot_selection: route the shared fit sites through la |
| `8d8c8108` | check_la_sites: scan the routed planted files for raw fits |
| `a9883e35` | planted_checks: regenerate k20 and k22 with the routed fits |
| `2638762e` | float64_audit: say partial when a stage ran none of its fit calls |
| `14187676` | data: rebuild float64_audit.csv with the stage coverage |

## Result per claim

| # | Claim | Result | Evidence |
|---|---|---|---|
| 2a | `check_la_sites.py`: 0 sites left, 0 stale | PASS | 1140 sites, 1140 exempt, 0 left, 0 stale: `logs/check_la_sites.log` |
| 2b | `check_la_sites.py --selftest` | PASS | 246 ok, 0 FAIL: `logs/check_la_sites_selftest.log` |
| 2c | `float64_audit.py`, `float64_audit_table.py`, `float64_audit_stages.py` selftests; the new mutations fire | PASS | exits 0, 0, 0; `--mutate=stage` and `--mutate=stages` exit 1: `logs/selftests.txt` |
| 2d | `k20_stages` 166 items and `k22_stages` 188 items, 0 fail, every row keeps its digit | PASS on the committed files | `logs/stages_branch.log`; largest change against main's stored file: 6.7e-5 unit (K20, noise shift of arg_20), 2.5e-6 unit (K22, C22-ARC best omega_t, low) |
| 2d' | the same after every stage is rerun here (the sprite's method: 3 of 51 plants) | PASS | K20 166/166, K22 188/188, 0 units change against the sprite's stored file: `stages/`, `logs/mitems_final_*.json` |
| 2d'' | the same after all 51 plants and every downstream stage are rerun on the routed tree (mine, beyond the claim) | PASS at K20; K22 187/188 | one row moves, see D1: `ds/`, `logs/mitems_final_dsfull.json` |
| 2e | `float64_audit` honest rerun: main k22 19 BAD 29 WATCH, k20 9 BAD 16 WATCH; routed all OK, err 1.05e-16 | PASS, figures of the same order | table below |
| 2f | control: one fit input moved by 10 ulp moves the zero by 1.30 units, 2 rows fail | PASS | K22 +1.30 units, rows `C22-BP [8/14] zero` and `ring-free completions, low (K = 22)` fail; K20 the same two rows; moved by 0 changes nothing: `logs/ctrl_k2?_move*.log` |
| 2g | `k21_stages` 180 items, 0 fail, on the K21 chain of the routed tree (REPORT 4.6) | PASS | every K21 stage but plants (K21 has none) rerun here on main's code and on the routed tree, merged into each tree's stored files: 180/180, 0 fail, 180/180 caught by `shift`; largest change 5.6e-9 unit (main) and 3.3e-9 unit (routed): `stages/{main,final}/k21/`, `logs/mitems_*_k21after.json`, `logs/cmpkeys_k21_*.txt` |
| 3 | two shared sites routed (`entire_cert.py:190`, `plot_selection.py:84`) | PASS for what was rerun, with a list of what was not | below |
| 4a | `data/float64_audit.csv` changes in every row, flips 704 rows to partial | PASS | rebuilt at the producing commit `f8d7c518`: k19_real 31, k19_stages 107, k20_stages 166, k21_stages 180, k22_stages 188, selection_range 32 = 704; only `coverage`, `note` and the new `stages_no_calls` column differ |
| 4b | the rebuild command works from main's documented path | FAIL | D2: `KeyError: 'series_input_kinds'` on main and on the branch alike |

## Honest audit rerun (2e)

Each stage of `planted_k20.py` and `planted_k22.py` ran under `float64_audit.py` in a scratch copy of the data with that stage's stored work removed
(`scripts/chain.sh`; the plants stage drops 3 of the 51 plants, as the sprite's did). Longest stage: ring at K = 22, 719 s. `audit/main` and `audit/routed` hold the tables
(`float64_audit.csv`, `float64_audit_runs.csv`) built by `float64_audit_table.py` over `rundirs/` (a copy of the win2 runs with these stage runs replaced).

| Table | OK | WATCH | BAD | worst err (call) | min margin |
|---|---|---|---|---|---|
| main, `k22_stages` (188) | 140 | 29 | 19 | 4.09e-8 (`planted_post.py:89`) | |
| main, `k20_stages` (166) | 141 | 16 | 9 | 3.85e-8 (`planted_post.py:89`) | |
| routed, `k22_stages` | 188 | 0 | 0 | 7.45e-17 (`np.sqrt`, `planted_post.py:78`) | 1.34e6 |
| routed, `k20_stages` | 166 | 0 | 0 | 8.72e-17 (`np.log10`, `planted_k20.py:677`) | 1.15e7 |

The REPORT quotes 1.05e-16 and margins 9.5e5 (K22) and 9.5e6 (K20). The audit samples calls, so the exact figures differ by run; the counts and the order agree.
`selection_range` is 4 WATCH on main and 32 OK routed. The full plants stage (all 51 plants) on the routed tree audits 0 float64 fit calls (all routed) and 702 (K22) and 602 (K20)
`scipy.optimize.minimize` tolerance calls (`pfull/k2?/plants.json`); it took 1764 s (K22) and 1253 s (K20) under the audit beside another job, so a full plants stage is over 20 min here.

## 3. The two shared sites

`entire_cert.py` `resummed` (the quadratic through three nodes, cond about 8.6e4; line 190 on main, 192 on the branch) and `plot_selection.py` `crossings.root` (84, 86).
Both go through `la.polyfit` in `changes.patch`. `alt_shared_raw.patch` leaves them raw with two measured exemptions.

What I ran, on main and on the routed tree:

| Test | Result |
|---|---|
| `entire_cert.py` CLI at K = 20, 21, 22 (`logs/entire_cert_{main,final}_K2?.log`) | byte-identical output |
| `plot_selection.py` SVGs `selection.svg`, `selection_print.svg`, `selection_zoom.svg`, regenerated (`svg/`) | byte-identical between the trees |
| stored-file checks that read these two files: k19_real 31, k19_stages 107, k21_stages 180, selection_range 32, k19_converge_nodes 35, p5_sigma22 16 | all pass on both (they read stored files, so this tests the committed files, not a rerun) |
| every stage of K = 20 and K = 22 rerun, 3 of 51 plants (`stages/`) | 166/166 and 188/188 pass; 0 units change against the sprite's stored file; main's own reruns differ from its stored file by up to 2.6e-8 (K20 recomplete) and 2.1e-6 (K20 noise_shift), 3.3e-10 unit at most in a row |
| the routed reruns of recomplete, project, combine, calib against the sprite's stored keys | bit for bit equal, so the routed outputs do not depend on the machine (the sprite's and this one) |
| all 51 plants and every downstream stage rerun on the routed tree (`ds/`; plants 21 min at K20 and 29 min at K22 under the audit, then 7 and 10 min of stages without it) | K20 166/166 (largest change 2.2e-5 unit, the noise shift of arg_20); K22 187/188, the one failing row is D1 |
| every stage of K = 21 but plants rerun on main and on the routed tree (`stages/*/k21/`; section "The K = 21 chain") | 180/180 on both; largest change 5.6e-9 unit (main), 3.3e-9 unit (routed); the audit shows both shared sites gone from the routed K21 stages, 1800 calls |
| `alt_shared_raw.patch` applied on top | applies; `check_la_sites` 1142 sites, 0 left, 0 stale |
| the plants' reproduction number at K = 22 with the same three plants rerun by main, routed and alt code (`probe/`) | main 1.019e-12, routed 1.118e-12, alt 1.081e-12 (stored 1.373e-12): the two sites move it by 0.4e-13, the whole routing by 1e-13 |

Judgment: routing both sites does not move any quoted row I could rerun beyond the machine's own float64 noise, and with them routed the honest audit has no WATCH or BAD row. Leaving them raw (the alt
patch) also passes. I back `changes.patch`, with the limits below.

Unverified, in the order of weight:

1. **K = 19 chain.** The sprite reran it, I did not. K21 I did rerun (the section "The K = 21 chain"). The stored files of K19 and K21 are untouched by the patch, so `k19_stages` and
   `k21_stages` pass on both trees from the stored files without testing the routed sites; the K21 rerun does test them, the K19 one is not tested here.
2. **The stored plant records.** `planted_results_k20.jsonl` and `planted_results_k22.jsonl` were left as they were (the task said so), so 48 of 51 plants per K keep their float64 estimates. A routed
   rerun differs from them by up to 2.1e-8 relative in one estimate (P-ARC wt=1.0000, `aitken_quad/6`, K22) and 3.4e-9 (K20); `cmp_plants.txt` has the list. No quoted row depends on that
   difference beyond D1, which I found by recomputing them.
3. **BP calibration sums** and the K19 `real` stage: `planted_k19.py real --nodes scan41J1250` exits 1 on main and on the routed tree (D3), so no clean rerun of it exists.
4. **`pade_*` `ratio_law` callers** and the 12 raw `stage_project` sites of K15 to 19 and 21 (`closure_k2?.txt` of the sprite): their stored outputs were not rerun.
5. **New `import la` dependency.** `entire_cert.py` imports `la` at module level (la needs python-flint and `detla`), so any script that imports `entire_cert` fails at import without python-flint;
   `plot_selection.py` imports it inside `root()` and appends `solver/proof` to `sys.path`. I ran both only in this venv, which has python-flint 0.9.0.
6. **No enforcement of `entire_cert.py:192`.** `check_la_sites.py` exempts `entire_cert.py` as a whole (`DD`: "prints, and writes no file"), which is no longer true of `resummed`, whose result
   feeds stored files through `planted_estimators.py`. A later `np.polyfit` there would pass `check_la_sites`. The audit would catch it, `check_la_sites` would not.

## The K = 21 chain (2g)

The patch does not touch `planted_k21.py` or `planted_checks_k21.json`, but the K21 stages call the two shared sites (`entire_cert.py` `resummed`, `plot_selection.py` `root`), the
`planted_post.py`, `planted_plants.py` and `planted_k14.py` sites the patch routes, and two sites of its own (`planted_k21.py:681`, `:724`). I ran every stage of K21 except plants
(K21 has none) on main's code (`choptuik-1185m`, `24b2a3b2`) and on the branch (`14187676`), each from its stored files with the stage's records dropped, under `float64_audit.py`.

| Stage | Records dropped | main, seconds | routed, seconds |
|---|---|---|---|
| converge | 0 | 1 | 1 |
| plants-check | 0 | 1 | 1 |
| real | 3 | 82 | 81 |
| ring | 15 | 425 | 428 |
| calib | 0 | 1 | 1 |
| recomplete | 0 | 110 | 111 |
| project | 0 | 2 | 2 |
| combine | 0 | 47 | 47 |
| table | 0 | 1 | 1 |

Every stage exits 0 (`final_k21.chain.log`, `main_k21.chain.log`).

Result:

| Check | main | routed |
|---|---|---|
| `k21_stages` items, 0 fail | 180/180 | 180/180 |
| caught when every value is shifted by one unit (`shift`) | 180 | 180 |
| items that move against the stored file | 4, largest 5.6e-9 unit (`G minima span at K = 21, low`) | 5, largest 3.3e-9 unit (same row) |
| items that move more than 1 unit | 0 | 0 |
| routed against main, largest | | 2.2e-9 unit (same row) |

The `planted_checks_k21.json` keys that differ from the stored file are the same six on both trees (`K21 converge`, `real`, `ring test`, `recomplete`, `project`, `combine`), by up to
1e-14 relative in `real`, 1.25e-9 (main) and 6.7e-9 (routed) in `recomplete`, 7e-7 in `project` (the same on both trees, so not the routing) and 1.0 in `ring test` (`C20-ARC .../K20_equals_real`, 0 against 8.9e-16 on both trees: a
float64 zero that did not stay zero on this machine). Main's rerun on this machine differs from the stored file as much as the routed one does, so the difference is the machine's.

Audit of the K21 stages (`stages/*/k21/STAGE.json`):

| Site | main | routed |
|---|---|---|
| `entire_cert.py:190` (`resummed`), 234 calls | err up to 4.5e-12 (result 1.06e-10) | gone |
| `plot_selection.py:84` (`root`), 1566 calls | err up to 2.8e-12 | gone |
| `planted_post.py:55`, `:89`; `planted_plants.py:135`, `:300`; `planted_k14.py:511`, `:732` | err up to 2.8e-12; `:89` 4.1e-8 at cond 8.5e8 | gone |
| `planted_k21.py:724` (`project`, 20 calls), `:681` (2 calls) | 2.6e-12 (result 1.5e-11), 1.7e-15 | the same, still raw |
| `np.sqrt` `planted_post.py:78`, `planted_k21.py:720`; `np.log10` `planted_k21.py:681` | at most 8.7e-17 | the same |

The routing removes the fits of every K21 stage but the two in `planted_k21.py` itself. REPORT 1.2 names them (outside the two paths). At err 2.6e-12 (result 1.5e-11) the margin
unit/(err × |value|) of the tightest `k21_stages` item (`C21-BP [6/15] zero`, `ring-free completions, high (K = 21)`) is 383 on the call error and 65 on the result error, REPORT's "65". I computed
that by hand from `mitems_final_k21after.json`, not with `float64_audit_table.py`, which I ran for K20 and K22 only.

## Discrepancies

| # | What | Where |
|---|---|---|
| D1 | `plants' reproduction at K = 22, worst` quotes 1.4e-12 (`check_numbers.py:1652`, `notes/PLANTED_SELECTION.md` 14.3, "to 1.4×10⁻¹² at worst"). A fresh plant rerun gives 1.12e-12 on the routed tree (FAIL, 2.55 units of 1e-13 from the stored 1.37e-12) and 1.02e-12 with main's own code (FAIL, 3.5 units from the stored value). It compares the new K20/K21 estimates of the K22 plants with the K21 records of another machine, so the quote is the float64 noise between machines. The routing moves it by 1e-13; the stored file passes only because the plants were not rerun. | `ds/k22/`, `probe/` |
| D2 | The documented rebuild of `data/float64_audit.csv` at head stops with `KeyError: 'series_input_kinds'`: the inventory has 108 checks, head has 113 (dd_unconverged, delta_table_size, kf21_rows, lowD_37_steps, series_input_kinds are missing). It fails on main itself, so the patch did not cause it. It needs hand resolution per #1175 step 1; I did not add entries. | `logs/rebuild_head_main.log`, `logs/rebuild_head_branch.log` |
| D3 | `planted_k19.py real --nodes scan41J1250` exits 1 on main (284 s) with two FAIL rows (K = 17 and K = 18, ratio inf at arg4). The routed tree gives the same two. The stored file passes. This is the sprite's discrepancy 3, confirmed. | `k19real/` |
| D4 | The stored `selection_print.svg` and `selection_zoom.svg` on main are stale against main's own generator. Pre-existing; the routed generator gives the same bytes as main's. | `svg/` |
| D5 | The coverage rule says `complete` when a stage saw at least one audited call, not all of its calls. The table says so only through `stages_no_calls`. The committed table keeps err, margin and verdict from the old runs (OK) with coverage `partial`. | `float64_audit_table.py` |
| D6 | A relative path to `float64_audit.py` attributes calls to `float64_audit.py:437`. The sprite's discrepancy 5, confirmed, and it holds on main too. I ran it by absolute path. | |

## What each number is

- A unit is the last digit of the quoted number (`check_numbers.py`'s own unit); "largest change" is the largest |after − before| / unit over the items of the check.
- err and margin in the audit tables are the table builder's: err is the largest relative float64 error of any audited call on the check's path (a bound at the level of the check, not of the number); margin is unit / (err × |value|).
- "differs by up to X relative" in the plant comparisons is the largest relative difference of any float leaf of a record (`seconds` excluded); a None on one side only is counted separately.
- No ± here is an error bar. The two sets of figures that differ between the sprite's and my audit (1.05e-16 against 7.45e-17 and 8.72e-17) are different samples of the audited calls of one rule.

## Files

| Path | Content |
|---|---|
| `README.md` | folder, machine, issue |
| `logs/` | check_la_sites and selftest logs, the K21 key comparisons (`cmpkeys_k21_*.txt`), the audit selftests (`selftests.txt`), the `check_numbers` items per tree (`items_*.json`, `mitems_*.json`), the entire_cert CLI logs, the control logs, the rebuild logs (`rebuild_*`), `cmp_plants.txt` |
| `audit/` | `main/` and `routed/`: `float64_audit.csv`, `float64_audit_runs.csv` of the honest rerun; `stages_reg_*.json`, the registries rebuilt from each |
| `stages/` | per tree (`main`, `final` = routed) and K: each stage's `.json` (audit), `.log`, `.out` and `data_STAGE/` (the checks file, and the records file where it differs from the converge stage's) |
| `pfull/` | the plants stage with all 51 plant records dropped, routed tree, K20 and K22 |
| `ds/` | all 51 plants replaced, then plants-check, real, ring, calib, recomplete, project, combine, table rerun in order; the final data |
| `probe/` | the single-plant probe: main, routed and alt code |
| `k19real/`, `svg/`, `rundirs/` | the K19 `real` reruns, the regenerated SVGs, the run directories fed to the table builder |
| `scripts/` | what produced them: `chain.sh`, `drive.sh`, `plants_full.sh`, `ds_chain.sh`, `plant_one.sh`, `merge_eval.py`, `cmpkeys.py`, `cmp_plants.py`, `diff_items.py`, `ctrl.py`, `ctrl_run.sh`, `mkrundir.py`, `run_stages.py`, `cmp_items.py`, `stage_raw.sh` |
