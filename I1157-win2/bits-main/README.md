# I1157-win2/bits-main: Windows bit check of origin/main's hp after the multishoot 5.3.2 merge (#1157)

Machine win2 (Core Ultra 7 265K, 20 threads, 95 GB, Windows 11), runner t2b (account claude-me).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1157 (closed; the result goes there as a comment, on t5's order).
The folder `I1157-win2/` also holds the earlier #1157 run's files and its README (another win2 session: the octo-double mode
matrix, #542's Beyn residues, and its own bit checks of a pre-merge build). This subfolder is separate from them. My first setup
push (b4fc43699) overwrote that README by mistake; it is restored byte for byte in 9a6333ba3.

## Order (t5, hc 2026-12-03)

#1157 is merged into main (740b026d: multishoot 5.3.2 and the octo-double mode matrix). Do the Windows bit check of main's hp:
a native release build of origin/main in a new worktree and a new venv, by the Windows recipe in notes/LARGE_D_MIXED.md
(`RUSTFLAGS=-C target-cpu=native`), at below-normal priority, started outside the session through WMI. Then, against the
stored references in the raw clone: `highm_check.py ref --compare=<raw>/T45-win/scratch/t45/diag/ref_new.json --Ms=48,64,80`,
`scaled --compare=<raw>/T81/scaled_main.json`, `jets --compare=<raw>/anm-mac/jets_inputs/jets_inputs.json`, and `jets` with
`--mutate=kappa` (must fail). Do not touch the D 100000 run or its raw folder. Push `I1157-win2/bits-main`, post the exit codes
on #1157, report to t5.

## Setup (fixed before the run)

| item | value |
|---|---|
| worktree | `D:\choptuik-main-1157`, detached at origin/main 8cf05770 (a notes commit; `git diff 740b026d 8cf05770 -- hp` is empty) |
| venv | `C:\Users\nathan\Source\venv-main1157` (`python -m venv` from PowerShell, `pip install -r requirements.txt`: numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0, python-flint 0.9.0, maturin 1.16.0) |
| build | `hp/build.sh`: release profile (fat LTO, one codegen unit), `RUSTFLAGS="-C target-cpu=native"`, `CARGO_BUILD_JOBS=6`, fresh `hp/target` |
| priority, launch | BelowNormal; started by WMI `Win32_Process.Create` (`conhost.exe --headless cmd.exe /c main1157_run.cmd`), outside the session |
| cap | 36000 s on the exact root pid of the build (command line checked first, `taskkill /T /F`) |
| crates expected (hp/Cargo.lock) | multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1; Python package multidouble at 372709037a (hp/pyproject.toml) |
| references | `D:/choptuik-large-d-raw-743p`, blobs equal origin/main's of the raw repository: ref_new.json cb5525a6, scaled_main.json ba9d3f40, jets_inputs.json 0807f73d |

## Pass criteria (from the earlier Windows runs, #962, #1058)

| check | passes when |
|---|---|
| ref (T45-win) | exit 0, 72 of 72 |
| scaled (T81) | exit 0, 22 of 22, its control fires |
| jets (anm-mac) | exit 0, 28 of 28 (the M 32 "input DIFFERENT" line is numpy's resampling, expected) |
| jets `--mutate=kappa` | exit 1, 28 of 28 differ |

The checks run from `D:\choptuik-main-1157\hp` with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`, three chains side by side.
Any other result is reported with its size and place; nothing is loosened.

## Memory and stop rule

The commit charge limit is 108 GB. The D 100000 tail (t5's, 5 threads) runs beside the build at about 33 GB of commit.
`commit_watch.ps1` logs once a minute to `commit.log` and writes `commit_alerts.txt` under 8 GB of headroom. It kills nothing.
If the headroom falls under 8 GB, the build (mine, the lower priority) is stopped by hand by its exact pid; the tail is not touched.

## Files

`run_main1157.sh` (build, then checks, then the push), `start_main1157.ps1`, `main1157_run.cmd`, `main1157_mem.cmd`,
`commit_watch.ps1`, `push_main1157.sh` (own push worktree, not the D 100000 one); outputs `build.log`, `build.times`, `commit.log`,
`cargo_lock_report.txt`, `versions.txt`, `exit_codes.txt`, `bits_*.log`.

## Result (2026-12-04)

Build and checks ran 00:17:39 to 01:15:36 UTC, every check as the criteria above.

| step | result |
|---|---|
| build (`hp/build.sh`, fat release) | exit 0 after 3040 s (00:17:39-01:08:19); rustc peak working set 5.92 GB; commit charge peak 40.0 GB (with the D 100000 tail beside it), minimum headroom 67.9 GB, no alert |
| import | `hpkernel avx2 multidouble avx2`; Cargo.lock multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1; Python package multidouble 6.4.0 from commit 372709037a (direct_url.json) |
| ref (T45-win, M 48, 64, 80) | exit 0 (64 s): PASS, 72 outputs bit-identical |
| scaled (T81) | exit 0 (436 s): PASS, 22 of 22 bit-identical; control (scale wrong at order 7, M 192): Newton step differs, fires |
| jets (anm-mac) | exit 0 (130 s): PASS, 28 outputs bit-identical; the M 32 input differs from the reference's (this machine's 21b5b259, the reference's 710ec990), the known numpy resampling; M 48 and M 64 inputs are the same |
| jets `--mutate=kappa` | exit 1 (130 s): FAIL as it must, 28 of 28 outputs differ |

`bits_ref.log`, `bits_scaled.log`, `bits_jets.log`, `bits_jets_control.log` hold the per-output lines. `build.times.dry_run` and
`commit.log.once_test` are the dry run's and the sampler test's output.
