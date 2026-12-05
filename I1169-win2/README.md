# I1169-win2: the Windows half of hp's multidouble 6.8.0 bit checks (build and checks of PR 1173)

Machine: win2 (Windows 11, x86-64, Core Ultra 7 265K, 95 GB), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (the bump: PR https://github.com/nmoinvaz/choptuik-large-d/pull/1173).
Task (t5's hc of 4 Dec 2026): (1) build hp at origin/bump/multidouble-6.8 (154aa4ea) natively on win2, in a new worktree and a new venv, beside the running D 100000 far point
(never touch its venv or kernel); stop rule 150 min or 36 GB; check that the installed multidouble Python package is commit 6462310b. (2) Run dh170's bit checks (ref, scaled,
jets against `I1169-dh170/jets_md680/jets_md680.json`, la_dd_bits, modecount_check --quick) when both are posted, and post a table of PASS/FAIL per check with every control's exit code.

- worktree `D:\choptuik-i1169` (detached at 154aa4ea), venv `C:\Users\nathan\Source\venv-i1169` (Python 3.14.10; requirements.txt only, then hp/build.sh installs hpkernel and the
  multidouble package at the commit hp/pyproject.toml names). A first venv made with the PATH python (3.12.8) was set aside as `venv-i1169-py312-unused`, empty.
- `build/`: `start_build.ps1` (WMI, BelowNormal), `run_build.sh` (pins, fat-LTO release by hp/build.sh with `-C target-cpu=native`, 6 jobs, the stop rule by the exact pid of the build's
  own root, the import, the crate versions and the package commit), `commit_watch.ps1` (alert-only sampler once a minute: commit, headroom, the largest process), `build.times`, `build.log`.

## Build result (step 1, 4 Dec 2026)

`hp/build.sh` (fat LTO, one codegen unit, `-C target-cpu=native`, 6 jobs, BelowNormal) exit 0 after 3082 s (51 min), the largest rustc working set seen at 30 s sampling 6.52 GB, peak commit 41.6 GB (commit
headroom never below 66.3 GB). `import hpkernel, multidouble`: isa avx2 both. `Cargo.lock`: multidouble 6.8.0, multishoot 5.3.2, multisolver 0.3.1. The installed multidouble Python package is
`direct_url.json` commit `6462310b5ac4b4ac6e27468b0411a3dba4378297` (PASS). Files: `build/build.times`, `build/build.log`, `build/versions.txt`, `build/cargo_lock_report.txt`, `build/commit.log`.

## Checks (step 2): `checks/`

dh170's commands of PR 1173 (issue 1169 comment 7419309192, `I1169-dh170/` of the raw repository at 060fb0acb), on the build above, unchanged except for the paths. The references are read from a sparse
worktree of the raw repository at 060fb0acb (`reference_sha256.txt`: the first 16 hex digits of each file). One BLAS thread (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`); hp's kernel threads at the scripts'
default (2); `python -X utf8` (and `-I` for modecount_check, as dh170's command); BelowNormal; four chains at once beside the D 100000 tail (A: ref T45-win, scaled and their controls; B: jets, `--mutate=kappa`,
la_dd_bits and its control; C and D: check 5 with the new and the old cache, after `modecount_cx` is built for this tree by `cargo fetch --locked` and `hp/modecount_build.sh`).
Extras beyond dh170's Windows list, marked in the table: `ref` against T81 with its tampered control (dh170's Mac reference), `jets` against the old reference (expected to differ in 8 of 28).

- `run_checks.sh`, `start_checks.ps1`: the driver and its WMI launcher. `steps.log`: the clock of every step. `<step>.log` and `<step>.exit`: output and exit code of each; `exit_codes.txt` at the end.
- `la_dd_bits_win2.txt`: the eight lines of win2's `la_dd_bits.py`. `la_dd_bits_6.8.0_first_digit_changed.txt`: dh170's reference with the last digit of its first line changed (the control's input).
- `c5_new_out.jsonl`, `c5_old_out.jsonl`: check 5's `--out` files.

## Result (all steps ended 18:57 UTC 4 Dec; `checks/steps.log` has the clock)

| # | check (dh170's command, comment 7419309192) | exit | expected | result |
|---|---|---|---|---|
| 1 | `ref --compare=T45-win/.../ref_new.json --Ms=48,64,80` | 0 | 0 | **PASS**: 72 outputs bit-identical (60 s) |
| 1c | its control, `ref_T45win_tampered.json --Ms=48` | 1 | 1 | FAIL, 1 of 24 outputs differ |
| 2 | `scaled --compare=T81/scaled_main.json` | 0 | 0 | **PASS**: 22 of 22 bit-identical, the in-run scale-wrong control fires (428 s) |
| 2c | its control, `scaled_main_tampered.json` | 1 | 1 | FAIL, 21 of 22 identical, `M = 192 centre_hi` differs; scale-wrong control fires |
| 3 | `jets --compare=jets_md680.json` | 0 | 0 | **PASS**: 28 of 28 bit-identical (124 s) |
| 3c | its control, `--mutate=kappa` | 1 | 1 | FAIL, 28 of 28 differ |
| 4 | `la_dd_bits.py \| diff --strip-trailing-cr - la_dd_bits_6.8.0.txt` | 0 | 0 | **PASS**: no diff, all 8 lines equal dh170's |
| 4c | its control, first line's last digit changed | 1 | 1 | `diff` reports line 1 (`p+3` against `p+4`) |
| 5 | `modecount_check --quick`, new cache `..._evals_md680.jsonl` | 0 | 0 | **PASS**: "all checks pass"; check 5's four points equal 4 of 4 floats; its control (Re λ one ulp up) equal 2 of 4, fires; check 6's two controls fire (1975 s) |
| 5c | the same, old cache `I473-macm3/data/..._evals.jsonl` | 1 | 1 | FAIL as dh170 saw: "check 5 failed at 4.047931818181818+4.79811235253509i", 3 of 4 equal; the third float (pmin) is `5.307248717998676e-05` here against the stored `5.3072487179986764e-05` (the macOS libm value); the other three points and check 6 pass (2005 s) |

Extras, not in dh170's Windows list:

| | check | exit | result |
|---|---|---|---|
| E1 | `ref --compare=T81/ref_main.json --Ms=48,64,80` (the Mac's reference) | 0 | **PASS**: 72 outputs bit-identical, so win2's bits equal the Mac's reference and the T45-win one |
| E1c | its control, `ref_main_tampered.json --Ms=48` | 1 | FAIL, 1 of 24 differ |
| E2 | `jets --compare=anm-mac/jets_inputs/jets_inputs.json` (old 6.4.0 reference) | 1 | FAIL, 8 of 28 differ: the qd jets M 32 part 3 and M 48 parts 1 to 3, at nout 8 and 20, the same 8 as dh170 saw |

All 15 steps (the `modecount_cx` build, exit 0 in 140 s, included) exited as expected; none unexpected. Not run: dh170's non-Windows items (`sample_det.py`, `cargo check`, `names_check`, the selftests).

**Reading.** On win2 (x86-64, Windows, AVX2) the 6.8.0 build gives the same bits as the references of both other platforms where those are stored: the T45-win and T81 `ref` files (72 of 72 each), the `scaled` file (22 of 22) and the new jets file (28 of 28); the 8 la_dd_bits lines equal dh170's Linux lines and the file win2 wrote on 4 Dec before the bump (`I1167-win2/fitaudit/logs/la_dd_bits_auto.out`). The new check-5 cache passes where the old one fails at the single libm-dependent float, and win2's value there is dh170's Linux value, not the macOS one: F432 holds on Windows too. Each control fired for the reason it was made for. The `ref` and `scaled` controls are tampered references (one hash), so they show that the comparison can fail, not that the kernel can: the kernel's own control is `scaled`'s scale-wrong run and `jets --mutate=kappa`.

**Setup.** Build as in the previous comment (fat LTO, 51 min). References from the raw repository at 060fb0acb (`checks/reference_sha256.txt`). One BLAS thread, hp's threads at the scripts' default (2), `python -X utf8` (`-I` for modecount_check), BelowNormal, four chains at once beside the D 100000 tail (which was not touched). The first line of `steps.log` has an empty sha256 field (`sha256sum` failed without a console); the hashes are in `reference_sha256.txt`. Raw: `I1169-win2/checks/` (driver, one log and exit file per step, `exit_codes.txt`, check 5's two `--out` files).

**Slips.** I made the reference worktree with `git worktree add /d/...`; git.exe read it as `D:\d\...`, so the worktree was made at `D:\d\choptuik-i1169-raw-ref` (empty, nothing checked out; a safety check would not let me remove it, so it is still there: `git worktree remove D:/d/choptuik-i1169-raw-ref` and `rmdir D:\d` clear it), and the following `git sparse-checkout` commands ran in my own push worktree `D:\choptuik-i1157-raw-push` because the `cd` before them had failed. I restored its sparse rules from the list printed just before (HEAD df72499aa, clean; every file there is committed and pushed, nothing lost). A dry-run command also carried a stray `rm -f /dev/null`, a no-op on the device.

## md690: hp on multidouble 6.9.0 (t5's order of 5 Dec 2026; dh370's branch `wip/i1169-md690`, `757ecf97`, post 7429242180)

Folder `md690/`: `build/` (the build) and `checks/` (the five bit checks and their controls). Worktree `D:\choptuik-i1169b` (detached at `757ecf97`), venv `C:\Users\nathan\Source\venv-i1169b` (Python 3.14.10; requirements.txt only, so no multidouble package before `hp/build.sh`, which installs the one `hp/pyproject.toml` names, commit `6462310b`, the 6.8.0 package: dh370's note says 6.9.0's package is not needed). The scripts are the 6.8.0 job's with the paths, commit and crate pin changed.

- **Build** (`build/build.times`, `build.log`, `commit.log`): `hp/build.sh`, fat LTO, `-C target-cpu=native`, 6 jobs, BelowNormal, 01:28:23 to 02:20:52 UTC 5 Dec, **exit 0 after 3148 s (52.5 min)**; the largest rustc working set at 30 s sampling 6.38 GB, peak commit 45.7 GB, commit headroom never below 62.2 GB (the D 100000 tail running beside it). `Cargo.lock`: multidouble 6.9.0, multishoot 5.3.2, multisolver 0.3.1. Installed multidouble package: commit 6462310b. `hpkernel.__file__` = `C:\Users\nathan\Source\venv-i1169b\Lib\site-packages\hpkernel\__init__.py`, isa avx2, multidouble avx2.
- **Checks** (`checks/`, started 02:21:14 UTC, four chains at once, one BLAS thread each, BelowNormal; references from the raw repository at `1d5157b14` in `D:\choptuik-i1169-raw-ref`, sha256 prefixes in `reference_sha256.txt`):

| check | reference | result | seconds | control | control result |
|---|---|---|---|---|---|
| `ref --Ms=8,16,32,48,64,80,96,128` | `I1169-dh370/ref_md690/ref_md690.json` | PASS, 192 of 192 bit-identical | 566 | (extra, not on the list) the same file with one M 48 hash changed, `--Ms=48` | fails, 1 of 24 differ (exit 1) |
| `scaled` | `T81/scaled_main.json` | PASS, 22 of 22 | 413 | its own control, wrong scale at order 7, M 192 | fires |
| `lu` | `I1169-dh170/lu/lu_md680.json`, inputs `jets_md680.json` | PASS, 31 of 31 | 1461 | `--mutate=norefine --Ms=32` | fails, 16 of 20 differ (exit 1) |
| `jets` | `I1169-dh170/jets_md680/jets_md680.json` | PASS, 28 of 28 | 116 | `--mutate=kappa` | fails, 28 of 28 differ (exit 1) |

Every exit code is as expected (`checks/exit_codes.txt`). The counts equal dh370's on Linux: ref 192 of 192 (its second run), scaled 22 of 22, lu 31 of 31 with 16 of 20 differing under the control, jets 28 of 28 with 28 of 28 differing under the control.
