# I349-dh610: clean-room rerun of the commands README.md quotes, by README section (#349), part by part

Machine: dh610 (dh610-fedora, i7-12700), one process at nice 10, no builds. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/349.
Tool: `reproduce_readme.py` of `origin/wip/i349-reproduction` (5c40fcff, dh170's pass of 2026-11-22, not on main), copied untracked beside the README it reads.
Clone: fresh `git clone` of main at 5617cb05; venv as SETUP.md says (uv, Python 3.14.10, `requirements.txt`: numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0,
sympy 1.14.0, python-flint 0.9.0 with FLINT 3.6.0, maturin 1.16.0); every SETUP.md step up to `pip install .` ran and exited 0 (`setup.log`).

## Written before the runs

Part 0, the controls (`--control`, fast rows): a planted number in a scratch README flags its row and no other, a planted command its row as STALE,
a command that exits 1 and a missing named file flag theirs (dh170's control passed the same way). `--links` and `--coverage` run on the real README.
Part 1, Main results (README lines 85 to 189), predicted from the dh170 pass of the same section:
- `largeD_formal_check`, `largeD_transport_sympy`, `heat_form`, `fast_eigenvalues`: run, exit 0, no number quoted: OK, in about 39 s, 18 s, 2 s and
  (dh170's time for `fast_eigenvalues`), within a factor 2.
- `fixed_point`, `fixed_point_M`, `validated_int`, `krawczyk`: NOT RUN as named code with no quoted invocation or number, as before.
A different verdict is a change since 2026-11-22 and is reported with its cause if one is known.

## Part 0 results (2026-12-03, dh610)

- **SETUP.md steps** (`setup.log`): `uv python install 3.14`, `uv venv --seed --python 3.14 .venv`, `uv pip install -r requirements.txt` all exit 0 (uv had 3.14 cached,
  so the 0.8 s is not a first-install time). `git clone` of the raw-data repository beside the checkout, as SETUP.md says, took 7 min 53 s (objects received after 4 min 20 s, then the checkout), 9.1 GiB on disk. (This part first said it
  was still running: wrong, my process check matched its own command line.) SETUP.md's table says "about 1 GB" of disk and "the raw-data repository's about 220 MB": both are off by an order
  of magnitude. Reported, not fixed.
- **The tool against today's README** (`rows_list.txt`): 110 rows, 1 stale span (`formula_refit`), 0 lost locators; only 7 rows run a script that changed since
  d7d54ccf. The script is dh170's, with two changes in this copy (`reproduce_readme.py.diff`): the control's third plant target is now `| 1000 | 1.654240854146 | 0.499250 |`,
  and the whole-README `files_named` check runs only when `--only` is absent or names it.
- **Control** (`part0/control.md`, `control.log`): PASSED. A planted number flags `lowD_max` only; a changed command flags `lowD_max` only (STALE); a second planted number
  flags `values_table` only; a command that exits 1 and a missing named file flag; the unplanted rows are OK. **The first attempt did not run**:
  `AssertionError: the plant target of 'number planted in a second row' is not unique` (`part0/control_first_attempt.log`). Cause: README line 491 now reads
  `| 1000 | 1.654240854146 | 0.499250 |`, with more digits of Delta than when the script was written, so the old target matched nothing. One string was updated and the control rerun.
- **`--links`** (`part0/links.log`, exit 1): 28 external links (not fetched), 169 relative links, 18 images, 100 anchors resolve; 23 footnotes defined, 16 referenced; **7 broken:**
  [^15], [^16], [^18] to [^22] are defined and never referenced (dh170's proposed fix 6 still stands).
- **`--coverage`** (`part0/coverage.log`): 2 code spans that look like commands and are no row (line 279 `python3 ../formula_all.py --exact`, line 871 `hp/ladder_fit.py`). Its file-name check
  ran before the clone's checkout was complete. Rerun on the complete clone (`part0b/coverage.log`): 1 "not found anywhere", `_J1000_phys.json` (line 1602, an abbreviation). The whole-README `files_named` row
  (`part0b/`): FAIL, 125 file names in code spans: 94 exist as written, 29 found elsewhere in the repository or the raw clone, 1 pattern, 1 not found.

## Part 1 results: Main results, README lines 85 to 189 (`part1/`, `part1/table.md`)

4 OK, 4 NOT RUN, as predicted. None of the four run rows quotes a number, so each tests only "runs from its stated directory and exits 0".

| row | README line | verdict | wall here | wall on dh170 |
|---|---|---|---|---|
| `largeD_formal_check` | 158 | OK | 10 s | 39 s |
| `largeD_transport_sympy` | 160 | OK | 4 s | 18 s |
| `heat_form` | 164 | OK | 1 s | 2 s |
| `fast_eigenvalues` | 176 | OK | 1 s | 3 s |
| `fixed_point`, `fixed_point_M`, `validated_int`, `krawczyk` | 167 | NOT RUN | | as before: named as code, no invocation or number quoted |

The prediction of "within a factor 2" of dh170's times missed: dh610 is 2 to 4.5 times faster (i7-12700 against dh170's 8 threads and a busier machine). The verdicts did not change.
No trend in this part, so no graph.

## Part 2: Results, README lines 190 to 725 (31 rows). Written before the run

Cap 30 min for the part (dh170: 9.3 min), `--limit 1800` per row. Pass 1 in the clean venv; the 7 rows that need `hpkernel` (`gamma_dd`, `gamma_m48_gap`, `modecount_test`,
`dd_D5`, `eeg20`, `tilt`, `maxc`) are deferred to pass 2 with an existing build's interpreter, import only: dh610's newest main-ancestor build is
`choptuik-large-d-967` at d96a09a1 (2026-11-18), **940 commits behind main**, 17 files of `hp/src` and `hp/Cargo.toml` changed since, so a pass-2 verdict is for that kernel.
Predicted verdicts are dh170's for the same rows (`part2_predicted_dh170.json`): 14 FAIL, 16 OK (of them 5 whose regenerated file differs from the committed one, 4 existing build),
and `identity_check`, which dh170's table does not list. Rows whose script changed since d7d54ccf (`export_lowD`, `export_dd`, `plot_lowD_limits`, `track_c`) and the rows that
read the raw clone (`export_delta_all`, `export_delta_all_verify`, `plot_delta`, `plot_echo`, `identity_check`) may differ: a different verdict is reported as a change with its cause if known.
`formula_all` failed in dh170's pass with a NameError (`pd` undefined in `main()` since 90eeef5c): predicted to fail again unless main changed it.

## Part 2 results (2026-12-03 01:25 to 01:29 UTC, 3.9 min against the 30 min cap; `part2/`, `part2_pass2/`, `part2_merged.md`)

Pass 1 in the clean venv: 13 OK, 10 FAIL, 8 NOT RUN (the deferred rows), 2.4 min. Pass 2 with `choptuik-large-d-967`'s interpreter (d96a09a1, 940 commits behind main, import only): 4 OK, 4 FAIL, 1.5 min (`dd_D5` 80 s,
246 s on dh170). **Merged: 17 OK, 14 FAIL, 0 NOT RUN.** Every row has the same verdict class as in the dh170 pass of 2026-11-22; none changed. The same 5 rows regenerate a file that differs from the committed one
(`plot_physics`, `plot_delta`, `plot_lowD_limits`, `plot_lowD_logslope`, `export_delta_all`). `identity_check`, absent from dh170's table, is OK (2 s).

The 14 FAIL rows and why (from each row's log):
- **Command quoted without its directory or argument (8):** `rational_fit`, `plot_extrapolation`, `data_all` (`FileNotFoundError: scan_down_kc47.jsonl`: they run from `solver/data`), `plot_echo` (`raw` argument required),
  `gamma_dd` and `modecount_test` (`IndexError`: a path argument), `gamma_m48_gap` and `track_c` (print their usage or description and exit 1).
- **Needs the Ecker data clone `ecc/`, which the README does not name (2):** `cmp_ecker`, `lowD_formula` (`FileNotFoundError: ecc/...`).
- **`formula_all`:** `NameError: name 'pd' is not defined` at `solver/formula_all.py:292` (`main()`): still present on main 5617cb05.
- **`formula_cut`:** exit 1 on its check (1): 1236 points, largest |model - point| / sigma 521.30 at D 6.25 against the bar 3.5. Its checks (2) and (3) pass.
- **`export_delta_all_verify`:** exit 1: 2438 of 2458 rows equal their sources, 20 do not (207 rows of `delta_fits.csv` rebuilt). The committed table differs from the rebuilt one.
- **`gamma_compare`:** the README quotes (1.6 +- 2.2)e-6 for lambda_inf - 2 at 8 powers; the script prints +1.57e-06 +- 2.4e-06.

## Part 3: How the points are computed, Validation and controls, README lines 726 to 891 (10 rows). Written before the run

Cap 2 h for the part (dh170: 60 min), and a row limit of 3600 s instead of the 1800 s stated for the other parts, because dh170's `planted_dinf` took 2382 s at 2 threads and nice 19.
Pass 1 only (no row needs a kernel). Predicted from dh170 (`part3_predicted_dh170.json`): 8 OK and 2 FAIL.
- `plot_solver_limits` FAIL as quoted: it needs the `raw` argument (the adapted command, `python3 plot_solver_limits.py ../../choptuik-large-d-raw` from `hp/`, ran OK).
- `planted_dinf` FAIL: the README quotes centre offsets of 0.79 to 0.88e-8, dh170 measured 0.84 to 0.94e-8 (the committed log predates four updates of `delta_dd.csv`); the rest of its paragraph reproduces.
- The other eight, `rv2_noise`, `dd_fits_clean`, `dd_fits_10_45`, `dd_fits_10_375`, `dd_fits_mixed`, `dd_fits_1e9`, `dinf_budget`, `rv2_planted`: OK.

## Part 2 fixes (t5's request: causes under about 30 min fixed, one commit per cause; `part2_fixes/`)

Rerun with `reproduce_readme.py --tree run2 --only ...`, `run2` a throwaway clone of `wip/old-tasks-5` at 1f5f1e60 (`part2_fixes/table.md`, `run.log`): the 5 rows below, 5 OK.

| cause | commit | rows now OK |
|---|---|---|
| `NameError: name 'pd' is not defined` in `formula_all.py`'s `main()`, since 90eeef5c: `pd, qd, pg, qg` no longer set | 932fc680 | `formula_all` (D = 4: 3.4454524 and 0.3739610 agree 2 of 2) |
| `FileNotFoundError: scan_down_kc47.jsonl`: `formula_zoo`, `data_all`, `data_best`, `final_fit` read their data by a working-directory-relative name (`data_all._load` and `data_best` fall back to an empty table when it is missing), and `plot_extrapolation`'s default output `../extrapolation.svg` lands outside the checkout from the root | 2681211c | `rational_fit`, `plot_extrapolation`, `data_all` (D = 5 f64: 3.221701945 agrees); each gives output identical from the root and from `solver/data` |
| `plot_echo.py`: the `raw` argument is required, and the README quotes none | 1f5f1e60 | `plot_echo` (the default is the raw clone beside the checkout, as SETUP.md has it) |

`plot_extrapolation` still regenerates a figure that differs from the committed one (8 lines), and `plot_echo` one that differs by 1 line and a last-digit change (16th digit of one number in `hp/data/echo_shapes.csv`); those are dh170's stale figures, not changed here.

Not fixed, with the cause (the 9 other FAIL rows):
- **Named, not quoted with an invocation, and needs arguments (4):** `gamma_dd`, `modecount_test` (`IndexError`, a path), `gamma_m48_gap`, `track_c` (print their usage and exit 1: a subcommand). The README names these scripts as the source of numbers and quotes no command, so the row runs the bare name; a quoted invocation is a README fix.
- **Needs the Ecker data clone the README does not name (2):** `cmp_ecker`, `lowD_formula`.
- **A quoted number (1):** `gamma_compare`: the README's (1.6 +- 2.2)e-6 against the printed +1.57e-6 +- 2.4e-6.
- **`formula_cut`:** check (1) fails, 1236 points, largest |model - point| / sigma 521.30 at D 6.25 against 3.5. A science decision, not a fix.
- **`export_delta_all --verify`:** `track_c.py csv` takes 37 s and regenerates `delta_series.csv` cell for cell as committed, so the series is not stale. The failure is the rebuilt table: the raw clone's order-293 chain (`I966-dh370/ks_chain3b`, D 253.76 to 263.60) adds `chain_fit` rows that the committed table (138 rows past D 253, from `I603-win2/chain_nsr`, to 259.899, none from I966) and the series do not have, so its own check finds 19 rows with no series value. Including or excluding those states is a decision about the table.

## Part 3 results (2026-12-03 01:31 to 02:00 UTC, 28.5 min against the 2 h cap; `part3/`, `part3_fix/`)

Pass 1 in the clean venv: **8 OK, 2 FAIL**, as predicted from the dh170 pass; every row has the same verdict class. Wall times against dh170's: `dd_fits_clean` 268 s (335), `dd_fits_1e9` 252 s (344), `dinf_budget` 153 s (214),
`planted_dinf` 842 s (2382), the others under 80 s.
- `plot_solver_limits` FAIL as quoted (`exit 2`, the `raw` argument required), fixed by f8364b7f (the default is the raw clone beside the checkout, as `plot_echo` in 1f5f1e60); rerun on a clean clone of the
  branch at f8364b7f: OK (`part3_fix/`; the regenerated `hp/solver_limits.svg` differs from the committed one by 9 lines, a stale figure). **After the fix: 9 OK, 1 FAIL.**
- `planted_dinf` FAIL on the README's number only. The six centre offsets print 8.40, 8.41, 9.36, 8.40, 8.55 and 8.44 x 10^-9 (`part3/logs/planted_dinf.log`), the same six numbers as dh170's pass on another
  machine; the README quotes 0.79 to 0.88 x 10^-8 (README line 861), which `check_numbers.py` reads from the committed `hp/data/planted_dinf.log` (7.85e-9 in its T1). The paragraph's other claims reproduce: the limit
  inside the range in all six (range -1.8e-9 to 2.05e-8 about the planted limit), the junk missed in all six (20), exit 1. Not fixed: a refreshed log and the README number go together
  (`check_numbers.py` pins one to the other), and whether the "correction applied above" moves is dh170's open question 2.

## Part 4: Large D, README lines 892 to 1996 (40 rows). Written before the run

Cap 2.5 h for the part (dh170: 67 min) and a row limit of 3600 s instead of 1800 s, because `largeD_linear_poisson` was stopped at 30 min in dh170's pass and the README quotes no time for it.
Pass 1 only on `run/` (main 5617cb05); fixes, if any, are reruns on `run2` afterwards, as in part 3. Predicted from dh170 (`part4_predicted_dh170.json`): 33 OK, 5 FAIL, 2 NOT RUN.
- FAIL: `plot_wave_family` (the `raw` argument required; the adapted command was OK, the same cause as `plot_echo` and `plot_solver_limits`), `hier_schur` and `amp_flint_par` (exit 1), `arg_crossing`
  (exit 1 as quoted, OK adapted), `pert_check3` (worst deviation 2.1e-178 against the README's 10^-180 "in every harmonic through j = 11").
- NOT RUN: `largeD_linear_poisson` (not finished in 30 min on dh170; given 60 min here), `amp_flint` (named as the legacy basis).
- The other 33: OK, within about the dh170 times (this machine ran parts 2 and 3 in 0.25 to 0.7 of dh170's time).

## Part 4 results (2026-12-03 02:02 to 03:13 UTC, 70.5 min against the 2.5 h cap; `part4/`, `part4_pass2/`, `part4_merged.md`)

Pass 1 in the clean venv: 29 OK, 4 FAIL, 7 NOT RUN (70 min). Pass 2 with `choptuik-large-d-967`'s interpreter (d96a09a1, 940 commits behind main), 12 s: `largeD_scaling`, `largeD_F`, `largeD_exponent`, `largeD_Fratios` OK, `plot_wave_family` FAIL.
**Merged: 33 OK, 5 FAIL, 2 NOT RUN, every row in the same class as in the dh170 pass: none changed** (the predicted 33, 5, 2). The two rows that regenerate a file differing from the committed one are the same two.

- **FAIL (5):** `amp_flint_par` and `hier_schur` (exit 1: the README names the script, quotes no invocation, and the bare name prints usage), `arg_crossing` (exit 1, needs the scan directory), `pert_check3`
  (worst deviation 2.1e-178 against the README's 10^-180 "in every harmonic through j = 11"; 1.3e-180 at j = 1, 2 of 11 harmonics round to 10^-180), and `plot_wave_family` (`raw` argument required).
  **`plot_wave_family` is fixed** by e6e81b92 (the default is the raw clone beside the checkout); rerun on a clean clone of the branch at e6e81b92 with the existing build: OK (`part4_fix/`).
- **NOT RUN (2):** `amp_flint` (named as the legacy basis, no invocation or number quoted, the serial reference), and `largeD_linear_poisson`: **not finished in 60 min**, double dh170's limit (it was stopped by pid at 3610 s). It had printed its first two lines by then, and
  the first, `x 0.5 k 30 ... rel 1.0e-19`, is the README's "splits it into the singulant tower at x = 0.5, k = 30 within 10^-19" (README line 1341); the second, `x 0.5 k 60`, has rel 7.1e-5 and the README quotes no k = 60 value for it. The README quotes no run time.
- Walls against dh170's, for the OK rows over 20 s: `largeD_expand` 110 s (584), `harm_pred` 164 s (643), `struct_eqs` 141 s (376), `struct_symmetry` 39 s (227).

## Part 5: Limits and open problems, Computations and checks, README lines 1997 to 2180 (9 rows). Written before the run

Cap 20 min for the part (dh170: 2 min), row limit 1800 s; pass 1 in the clean venv, then pass 2 with `choptuik-large-d-967`'s interpreter for the rows deferred for a kernel. Predicted from dh170
(`part5_predicted_dh170.json`): 4 OK and 5 FAIL for these sections.
- `check_numbers` FAIL (dh170: 2260 of 2262 checks passed); main has changed since, so this may differ. The count the README quotes for it is the one to watch.
- `check_numbers_selftest`: dh170 FAIL. Predicted OK now: `python3 check_numbers.py --selftest` printed 2293 of 2293 on this machine five times today (venv-i1050, with a kernel). A change from dh170 if so.
- `mutation_controls`, `horizon_toy`, `plot_gamma`, `plot_modecount`: OK (the last two regenerate a figure that differs from the committed one).
- `track_c_fold`, `plot_dropoffs`: FAIL as quoted (subcommand and directory not quoted; adapted OK). `singularity_type`: FAIL (exit 1).

## Part 5 results (2026-12-03 03:15 to 03:22 UTC, 13 s of rows in pass 1 and 72 s in pass 2 against the 20 min cap; `part5/`, `part5_pass2/`, `part5_merged.md`)

Pass 1 in the clean venv: 4 OK, 3 FAIL, 2 NOT RUN (the two `check_numbers` rows deferred for a kernel). Pass 2 with `choptuik-large-d-967`'s interpreter: `check_numbers_selftest` OK (26 s) and `check_numbers` OK (47 s).
**Merged: 6 OK, 3 FAIL. Two rows changed class since dh170's pass: `check_numbers` and `check_numbers_selftest`, FAIL then and OK now** (2293 of 2293 checks pass; dh170 saw 2260 of 2262 and a failing selftest): main has changed since d7d54ccf.
- `mutation_controls`, `horizon_toy`, `plot_gamma`, `plot_modecount`: OK, as predicted (the last two regenerate a figure that differs from the committed one, as for dh170).
- **`singularity_type` FAIL, by design:** `planted` exits 1 because its contaminated plants fail the 10% bar. Its docstring records this from its first run on 2026-11-14 ("the contaminated ones FAIL the 10% bar... validated to 10% only for an isolated
  singularity"), and the clean plants pass (mu +0.5 and -1.0 to 1e-9). The README's claim (line 2015) is that Dlog Pade "returns an isolated planted square root", which holds; the exit code is the documented non-validation of the contaminated cases.
- **`plot_dropoffs` FAIL as quoted** (a folder argument not quoted): fixed by e2066b21 (the default is `T76` in the raw clone beside the checkout). **`track_c_fold` FAIL as quoted** (the `run` subcommand not quoted): fixed by e12460b7 (`run` is the default).
  Rerun on a clean clone of the branch at e12460b7: both OK (`part5_fix/`; `track_c_fold` took 340 s, `plot_dropoffs` regenerates a figure that differs from the committed one by 5 lines). **After the fixes: 8 OK, 1 FAIL.**

## Part 6: Reproduce, README lines 2181 to 2270 (11 rows). Written before the run

Cap 2 h for the part (dh170: 47 min), row limit 1800 s. Pass 1 in the clean venv; pass 2 with `choptuik-large-d-967`'s interpreter (940 commits behind main, hpkernel; import only) for `reproduce_sh_hp`, `reproduce_sh_full_hp` and
`test_bindings`. `git_clone_raw` is the setup's own clone, recorded in the script copy (7 min 53 s, 65758 files; dh170: 4 min 41 s, 36879 files). No builds: `pip_install`, `cargo_test`, `build_sh_main`, `hp_build_sh` NOT RUN.
Predicted from dh170 (`part6_predicted_dh170.json`): 2 OK, 4 FAIL, 5 NOT RUN, after counting `git_clone_raw` OK and `hp_build_sh`'s import check.
- `reproduce_sh` and `reproduce_sh_full` FAIL: 13 and 14 checks against the README's 14 and 15 (one needs the kernel, one fails on the held-out bar).
- `reproduce_sh_hp`, `reproduce_sh_full_hp` FAIL on the held-out bar: `reproduce.py` has `hold = [d for d in Dc if d > 45]` with no upper limit, so the data now to D 67.77 gives 3.2e-12 against the README's <= 3e-12 (dh170's fix 1: cap at 61.03 gives 7.4e-13).
  Main's `reproduce.py` still has that line.
- `test_bindings`: NOT RUN (none of the 10 builds on this machine has rustkernel).

## Part 6 results (2026-12-03 03:31 to 03:47 UTC, 8 min pass 1 and 8 min pass 2 against the 2 h cap; `part6/`, `part6_pass2/`, `part6_merged.md`)

Pass 1 in the clean venv: 1 OK (`git_clone_raw`, recorded from the setup: 7 min 53 s, 65758 files, 9.1 GiB; dh170 4 min 41 s, 36879 files), 2 FAIL, 8 NOT RUN. Pass 2 with `choptuik-large-d-967`'s interpreter: `hp_build_sh` OK (import check),
`reproduce_sh_hp` and `reproduce_sh_full_hp` FAIL, `pip_install` and `test_bindings` NOT RUN (no existing build has rustkernel). **Merged: 2 OK, 4 FAIL, 5 NOT RUN: the predicted classes, every row the same as dh170's.**
- The four `reproduce.sh` rows FAIL on one check: the held-out error of the 1/D series is 3.2e-12 on 813 points against the bar <= 3e-12 (`part6/logs/reproduce_sh.log` line 23), exit 1. dh170's cause, unchanged on main 5617cb05:
  `reproduce.py` section 3 is titled "predict 45 < D <= 61.03" and its code is `hold = [d for d in Dc if d > 45]`, with the data now to D 67.77. Walls 264 s and 219 s in pass 1 (dh170 1037 s and 510 s), 211 s and 244 s in pass 2.
  The README's check counts (14 and 15) hold only with hpkernel: the clean venv skips one check and counts 13 and 14, as dh170 found.
- **Fixed by 150d0981** (`reproduce.py`: `hold = [d for d in Dc if 45 < d <= 61.03]`, as the section's title says). Rerun on a clean clone of the branch (`part6_fix/`): the held-out error is **7.4e-13 on 471 points**, and `reproduce_sh_hp` (14 checks) and `reproduce_sh_full_hp` (15 checks)
  are **OK** with the existing build, exit 0, no failure. In the clean venv, `reproduce_sh` and `reproduce_sh_full` exit 0 with 12 of 13 and 13 of 14 checks passed, 0 failed, 1 skipped (no kernel): the row stays FAIL only on the count against the README's 14 and 15.
  **Control** (`part6_fix/mutated_control/`): a copy with 1e-11 planted on the held-out points makes the same check read 1.0e-11 and fail, and `reproduce.sh` exits 1.
- NOT RUN: `pip_install`, `cargo_test`, `build_sh_main` (no builds on this pass), `test_bindings` (no existing build has rustkernel), `states_module` (a module, no invocation quoted).

## Summary of the rerun (parts 0 to 6, 110 rows including the whole-README `files_named`)

On main 5617cb05 as cloned: **70 OK, 29 FAIL, 11 NOT RUN** (dh170 on d7d54ccf: 68, 32, 11 over 111 rows). Every row is in the class dh170 gave it except `check_numbers` and `check_numbers_selftest` (FAIL then, OK now) and `identity_check` (not in dh170's table; OK).
Fixed on `wip/old-tasks-5` and rerun OK: 11 FAIL rows (`formula_all`, `rational_fit`, `plot_extrapolation`, `data_all`, `plot_echo`, `plot_solver_limits`, `plot_wave_family`, `plot_dropoffs`, `track_c_fold`, `reproduce_sh_hp`, `reproduce_sh_full_hp`),
by eight code commits (932fc680, 2681211c, 1f5f1e60, f8364b7f, e6e81b92, e2066b21, e12460b7, 150d0981), so **81 OK, 18 FAIL, 11 NOT RUN** on the branch.
The 18 that remain: 9 where the README names a script and quotes no invocation or quotes it without its arguments (7: `gamma_dd`, `modecount_test`, `gamma_m48_gap`, `track_c`, `amp_flint_par`, `hier_schur`, `arg_crossing`), or counts checks that need a kernel
(2: `reproduce_sh` and `reproduce_sh_full` count 13 and 14 in the clean venv against the README's 14 and 15), 2 that need the Ecker data clone (`cmp_ecker`, `lowD_formula`), 3 quoted numbers (`gamma_compare`, `pert_check3`, `planted_dinf`), `formula_cut` (a failing check),
`export_delta_all_verify` (the rebuilt table adds I966's order-293 chain rows), `singularity_type` (exits 1 by design), and `files_named` (29 file names written without their path).

## Part 7: the record on wip/i349-record (t5's request: merge the script and the record, fix the code rows, rerun only the rows that were not OK)

Branch `wip/i349-record` from main be4ba310; script imported as `reproduce_readme.py` (7afbb55d; `reproduce_readme.py` here is the committed version, with
the singularity_type adapted rerun and the build-count text). Its control passes with four plants, each flagging exactly its own row (`record/control/control.log`): a changed number (`lowD_max`), a changed command (STALE),
a second planted number (`values_table`) and a planted number in the new `formula_all.py --exact` row (`formula_exact`).
`record/static/`: `--links` 0 broken (16 footnotes defined and referenced), `--coverage` 0 command-like spans without a row and one file name not found (`_J1000_phys.json`).

Code fixes (one commit each, titles at most 72 characters except the import, 73):
- `formula_cut.py` (6b05cfba): check (1) judges the tables as fitted (data_commit 437b82a5): 3.47 sigma on 1214 points, PASS; the 30 points the current tables added or moved are reported, not judged (largest 521 sigma, 5.2e-13 at D 6.25).
  `--mutate` (1e-12 on c_10) makes check (1) read 999.89 sigma and exit 1 (`record/formula_cut_after.log`, `formula_cut_mutate.log`; `formula_cut_before.log` has the 521 sigma FAIL).
- `singularity_type.py planted --clean` (52fd63d4): exit 0; with `--mutate=move` exit 1; the default planted run exits 1 as before (`record/singtype/`).
- **Not fixed, stopped:** `export_delta_all.py --verify`. `record/export_seq/` has the rebuild (export, `track_c.py csv`, export again: `--verify` exits 0, 2458 of 2458 rows) and `5_check_numbers_rebuilt.log`: 2303 of 2327 checks pass, 24 pinned README and ALGORITHM.md numbers change
  (the chain's reach 259.899 to 263.599, 343 chain_fit rows to 262, the figures' D 245.64 to 237.71, and the series' E values). Rebuilding changes the committed tables from 2539 to 2458 rows, 212 chain_fit rows replaced by 131 (I966-dh370's 76 and I903-win2's 55),
  and 54 rows of D 151 to 215 take another state's Delta (largest change 1.7e-13). Skipping I966 and I903 in the exporter does not reproduce the committed table. A decision is needed, and the README would change.
- The two Ecker rows need no code change: with `git clone --depth 1 https://github.com/EckerChristian/CriticalSpacetimeCrystal ecc` (0.5 GB on disk, 20 s) beside the checkout, the adapted runs exit 0 and print every quoted number (`record/ecker/`, `record/pass1/`).

Rerun (`record/pass1/`, `record/pass2/`, `record/rerun_ids.txt`): the 30 rows that were FAIL or NOT RUN (`largeD_linear_poisson` left out: 60 min), 04:22 to 04:48 UTC on `runR`, a clone of the branch at 87792195, the 81 OK rows keeping their verdicts from the branch runs
(`record/verdicts_branch_run.json`). Result: `formula_cut` FAIL to OK, the new row `formula_exact` OK (4 of 4 numbers), `ladder_fit` NOT RUN (named, no invocation), the other 27 as before. Merged by `make_record_table.py` (`record/record_table.md`):
main 5617cb05 as cloned 70 OK, 29 FAIL, 11 NOT RUN (+ the 2 new rows); now **83 OK, 17 FAIL, 12 NOT RUN** of 112 rows. The same table is in `notes/REPRODUCTION.md` (bb26e780).

## Part 8: hp/pinned_raw.sh and export_delta_all.py --verify (t5's step after the record; #1097)

`record/pinned/`: `pinned_raw.log` (raw-pinned = raw worktree at a4f16c63 with 10 overlays from origin/main 24b25944a, 14 s, 2.0 GB; kept in place beside the raw clone until t5 merges),
`1_verify.log` (`export_delta_all.py ../../raw-pinned --verify` from hp/ of wip/i349-record rebased on main 69460ef6: exit 1, 2537 of 2539 rows equal their sources; the chain_fit backbone is the committed one, 344 states to I603-win2 D 259.8997),
`2_verify_tiebreak_scratch.log` (the same with `max(..., key=(abs diff, path))` in a scratch copy of hp/: still 2 rows).
The two rows are delta_fits.csv D 74.0 and 75.0, label only (`states_d6`): committed `T140-win/pilot_d6/...`, rebuilt `T140-win/chain_d6/...`; every diff value equal; the two files are byte-identical (also pilot_d10 and chain_d10).

## Part 9: the pinned tree after main df4d2577 (t5: option (a), sorted glob and two labels in delta_fits.csv)

`wip/i349-record` rebased on main df4d2577 and pushed as the new branch `wip/i349-record2` (no force-push). All of `record/pinned/` ran on dh610 with the clean venv, on `../raw-pinned` (a4f16c63 plus 10 overlays):
- `3_verify_sorted.log`: `export_delta_all.py ../../raw-pinned --verify` from hp/: exit 0, 2539 of 2539 rows equal their sources, 0 DIFFERS (05:03 UTC; before df4d2577, `1_verify.log`: exit 1, the two `states_d6` labels).
- `4_export.log`, `5_track_c_csv.log`, `6_export.log`, `7_verify_scratch.log`: the rebuild (export, `track_c.py csv`, export, `--verify`: exit 0) in a scratch worktree of the branch at 29f57111, not in the checkout. `git status` there is empty after the rebuild:
  `delta_all.csv`, `delta_fits.csv` and `delta_series.csv` equal the committed files byte for byte (`cmp`).
- `8_check_numbers_scratch.log`: `check_numbers.py` on the rebuilt scratch copy, 2327 of 2327. The control that this check can fail is the rebuild from the current raw clone (`record/export_seq/5_check_numbers_rebuilt.log`: 2303 of 2327, the 24 pins).
- `record/control2/`: `--control` on the branch at 5a2a22e6 after the script gained `{PINNED}` and the export row's adapted rerun: PASSED, the four plants each flag only their row.
- `record/pass3/`: `--only export_delta_all_verify` (05:08 UTC, `runR` at 5a2a22e6, `choptuik-i349/raw-pinned` a link to `~/Source/raw-pinned`): the quoted command is FAIL (exit 1, the current raw clone), the adapted `export_delta_all.py ../raw-pinned --verify` is OK (exit 0, 3.5 s, nothing written).
- `record/record_table.md`: the merged table with pass 3 and each row's adapted verdict: 83 OK, 17 FAIL, 12 NOT RUN of 112 as quoted; 6 of the 17 FAIL rows pass in an adapted rerun.
