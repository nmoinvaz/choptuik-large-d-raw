# I1157-win/bits-avx512: AVX-512 bit check of origin/main's hp after the multishoot 5.3.2 merge (#1157)

Machine: the laptop (winb, surface-laptop-4, Windows 11, i7-1185G7 = tigerlake, 4 cores / 8 threads, 32 GB), runner winb, coordinator t5 (nathans-macbook-air-m5-3/t5).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1157 (closed; the result goes there as a comment, on t5's order). Its labels are not touched.

Written before the build, 2026-12-04 06:24:45 UTC. Nothing of this order had been built or run when this was written. Run beforehand, read-only: the toolchain and CPU-feature query in `versions_prebuild.txt`.

## Order (t5, hc of 2026-12-04)

The AVX-512-specific bit check of main's hp on a native build (#1157: multishoot 5.3.2; x86 Linux and Windows passed as AVX2 builds, ARM is pending on mm5). A new worktree of origin/main (`C:\choptuik-main-avx512`) and a new venv; build hp by the Windows recipe in `notes/LARGE_D_MIXED.md` with `RUSTFLAGS="-C target-cpu=native"`, at below-normal priority with at most 4 jobs (the laptop's negative-mass sessions share it), started through WMI so it survives the session; confirm `python -c "import hpkernel; print(hpkernel.isa())"` reports AVX-512; then, against the stored references: `highm_check.py ref --compare=<raw>/T45-win/scratch/t45/diag/ref_new.json --Ms=48,64,80`, `scaled --compare=<raw>/T81/scaled_main.json`, `jets --compare=<raw>/anm-mac/jets_inputs/jets_inputs.json`, and `jets --mutate=kappa` (must fail). Stop and report if the build fails or memory runs short. Raw `I1157-win/bits-avx512` (README with machine, ISA and commit), post the exit codes on #1157, report to t5.

## Setup (fixed before the build)

| item | value |
|---|---|
| worktree | `C:\choptuik-main-avx512`, detached at origin/main e423f28353f84eb91ae5bd32b12045b426f27ec0 (2026-12-03 21:51 -0800). Its `hp/` tree is e5d20eb8, the tree dh170 built and checked (#1157 comment of 03:16 UTC) |
| venv | `C:\choptuik-main-avx512-venv`: the stdlib `python -m venv` of the installed Python 3.14.10, then `pip install -r requirements.txt` (numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0, python-flint 0.9.0, maturin 1.16.0). `uv` is not installed on this laptop and I did not install it; SETUP.md allows venv and pip |
| build | `hp/build.sh`, the recipe's first form (`bash build.sh`): release profile (fat LTO, one codegen unit), `RUSTFLAGS="-C target-cpu=native"` (build.sh sets it; the .cmd sets it too), fresh `hp/target`, `CARGO_BUILD_JOBS=4`. The recipe's PowerShell form (`maturin build` and `pip install` of the wheel) would not install multidouble's Python package, which `highm_check.py` needs, so I follow win2's `hp/build.sh` |
| toolchain | rustc 1.95.0 (59807616e), cargo 1.95.0, host x86_64-pc-windows-msvc, LLVM 22.1.2, maturin 1.16.0. `rustc --print cfg -C target-cpu=native` gives `tigerlake` with avx512f, avx512dq, avx512bw, avx512vl, avx512cd, avx512ifma, avx512vbmi (full list in `versions_prebuild.txt`) |
| priority, launch | BelowNormal; started by WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c go_bits.cmd`, outside the session; a second WMI process (`mem_watch.ps1`) logs memory |
| crates expected (hp/Cargo.lock) | multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1; Python package multidouble at 372709037a (hp/pyproject.toml) |
| references | copies of the raw repository's blobs (`C:\choptuik-main-avx512-refs`, `git cat-file blob`, hashes checked): ref_new.json cb5525a6, scaled_main.json ba9d3f40, jets_inputs.json 0807f73d with jets_inputs_inputs.npz 6e804f1c (raw origin/main 0f2e36bad when copied) |
| checks | from `C:\choptuik-main-avx512\hp`, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`, `RAYON_NUM_THREADS=4`, one after the other |

## Pass criteria (written before the build; from win2's and dh170's runs of this order, #1157)

| step | passes when |
|---|---|
| build | exit 0 |
| ISA | `hpkernel.isa()` reports avx512. Any other string stops the run before the checks (`NO_AVX512.txt`) and is reported: the checks would not be the AVX-512 ones |
| crates | `hp/Cargo.lock` as above |
| ref (T45-win, M 48, 64, 80) | exit 0, 72 of 72 bit-identical |
| scaled (T81) | exit 0, 22 of 22 bit-identical, and its own control (scale wrong at order 7, M 192) fires |
| jets (anm-mac) | exit 0, 28 of 28 bit-identical; the "input DIFFERENT" line for M 32 (numpy's resampling) does not decide |
| jets `--mutate=kappa` | exit 1, 28 of 28 differ |
| extra, not asked (dh170's control, since `ref` has none of its own) | `ref --Ms=48` against `ref_new_tampered.json` (the same file with the first hex digit of its first hash changed, 4 to 1, one byte) exits 1 and names that output |

A different result is reported with its size and place, and not retried with a changed input or a looser bar. A build failure or a memory stop is reported with the log's last lines.

## Memory and stop rule

Total 31.8 GB; 22.1 GB available and 33.1 GB commit headroom at the start, with four `negative-mass-venv314` python.exe of another project running beside (BelowNormal, not touched). Earlier builds of this tree peaked at 5.92 GB (win2, rustc working set) and 8.11 GB (dh170, low-memory recipe). `mem_watch.ps1` logs available memory and the rustc working set every 30 s to `memory_log.csv`; if available memory is under 1500 MB twice in a row it kills the process tree of this folder's build driver (only that) and writes `MEMORY_SHORT.txt`.

## My estimates (not part of the order)

- Build: win2 took 3040 s with 6 jobs on 20 threads. Here 4 jobs on 4 cores at BelowNormal beside other load: 2 to 4 h.
- Checks, after win2's times (ref 64 s, scaled 436 s, jets 130 s each) at 1.5 to 3 times: 15 to 25 min in all.

## Files

`go_bits.cmd` (build, ISA gate, the checks and their exit codes), `mem_watch.ps1`, `versions_prebuild.txt`, `ref_new_tampered.note.txt`; outputs `build.log`, `build.start`, `build.end`, `build.exit`, `isa.txt`, `check_*.log`, `check_*.exit`, `driver.end`, `memory_log.csv`, `versions.txt`. Added after the driver ended: `go_control48.ps1`, `ref_new_tampered48.note.txt`, `check_ref_control48.log`, `.exit`, `.err` (the second control, below).

## Result

Pushed 2026-12-04 08:04:48 UTC. Built and checked. All four ordered checks passed as the criteria above say; the one extra control I added did not fire the first time, for a reason in my setup, and fires when set up correctly (below). Clock: build 06:25:00 to 07:39:26 UTC, checks to 08:02:06, second control 08:03:37.

| step | result |
|---|---|
| build | exit 0; cargo `release` finished in 72 m 41 s, build.sh in 74 m 26 s (4 jobs, BelowNormal, beside the other project's python.exe); rustc working set peak 6191 MB, cargo + rustc 7017 MB, lowest available memory 13906 MB; the watcher never fired |
| ISA | `hpkernel.isa()` prints `avx512` (`isa.txt`), multidouble's Python package too |
| crates | multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1 (`versions.txt`); checkout e423f283, `hp/` tree e5d20eb8, clean |
| ref (T45-win `ref_new.json`, M 48, 64, 80) | exit 0, `PASS: 72 outputs bit-identical` |
| scaled (T81 `scaled_main.json`) | exit 0, 22 of 22 bit-identical, control (scale wrong at order 7, M = 192) fires |
| jets (anm-mac `jets_inputs.json`) | exit 0, `PASS: 28 outputs bit-identical`; the M 32 input line says DIFFERENT (numpy's resampling), M 48 and M 64 inputs the same; it does not decide |
| jets `--mutate=kappa` | exit 1, `FAIL: 28 of 28 outputs differ` |
| extra control, first try (`ref --Ms=48` against `ref_new_tampered.json`) | exit 0, `PASS: 24 outputs bit-identical`: did not fire. Cause: the one changed hash is in the reference's "8" entry (residual_hi of M = 8), and `ref` compares only the entries of the M it ran (`--Ms=48`), so it never looked at it. My setup was wrong (I had assumed the first hash was M 48's); it says nothing about the build. `check_ref_control.log` and `.exit` are kept as they were |
| extra control, second (`ref --Ms=48` against `ref_new_tampered48.json`, the same change inside the "48" entry) | exit 1, `FAIL: 1 of 24 outputs differ`, naming `M = 48 residual_hi 8fe09f6cbd109d1d DIFFERS from 0fe09f6cbd109d1d`. The first run of it (08:03:16) wrote an empty `.exit` (PowerShell 5.1 returns no exit code unless the process handle is taken first, see `go_control48.ps1`) and was run again; the log is the same |

Reading: the AVX-512 build of main's hp (multishoot 5.3.2) is bit-identical to the stored references on all 72 + 22 + 28 outputs, and the two checks that can fail (jets with kappa, `ref` with one changed byte) do. Nothing differs, so nothing was retried and no bar was changed. Not run here: `ref --Ms=...` at other M, the Linux and ARM builds (#1157's other lines).
