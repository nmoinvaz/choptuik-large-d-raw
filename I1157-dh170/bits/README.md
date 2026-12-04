# I1157-dh170/bits: x86 Linux bit check of origin/main's hp after the multishoot 5.3.2 merge (#1157)

Machine dh170 (Fedora 45, Linux x86-64, i7-7700, 8 threads, 31 GB, rustc/cargo 1.99.1), runner claude-me.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1157. Written 2026-12-04 02:46 UTC, before the build started.

## Order (t5, hc 2026-12-04, after wip/i1158-m2la merged)

Native release build of origin/main in a new worktree and venv, low-memory recipe (CARGO_PROFILE_RELEASE_LTO=false
CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16, same bits as the fat build per #600/#604), under `systemd-run -p MemoryMax=26G` so an
overrun kills only the build. Then, from `hp/`: `highm_check.py ref --compare=T81/ref_main.json --Ms=48,64,80`,
`scaled --compare=T81/scaled_main.json`, `jets --compare=anm-mac/jets_inputs/jets_inputs.json` and the same jets with
`--mutate=kappa` (must fail). If the build is killed at the cap: report its peak and stop. Post the exit codes on #1157, report
to t5.

## Setup (fixed before the run)

| item | value |
|---|---|
| worktree | `~/Source/choptuik-1157`, detached at origin/main f3ef2182. Its `hp/src`, `hp/Cargo.toml`, `hp/Cargo.lock`, `hp/pyproject.toml`, `hp/python` are identical to 740b026d (the merge #1157's win2 run built, 8cf05770 had the same hp); only `hp/data/chain_fit_vs_series*.txt`, `hp/dinf_budget.py` and `hp/planted_dinf.py` differ, and none is read by the checks |
| venv | `~/Source/choptuik-1157/.venv` (uv, Python 3.14.10, `uv pip install -r requirements.txt`: numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0, python-flint 0.9.0, maturin 1.16.0) |
| build | `hp/build.sh` (`RUSTFLAGS=-C target-cpu=native`, `nice -n 2 maturin build --profile release`), fresh `hp/target`, `CARGO_BUILD_JOBS=6`, nice 15, `/usr/bin/time -v` |
| cap | transient user unit `i1157run`, `-p MemoryMax=26G -p MemorySwapMax=0` (the cgroup's `memory.max` read back: 27917287424); the whole driver, build and checks, runs inside it |
| crates expected (hp/Cargo.lock) | multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1; Python package multidouble at 372709037a (hp/pyproject.toml) |
| references | `refs/`, copies of the raw repository's blobs at 464982d04: T81/ref_main.json 7fa3eba9, T81/scaled_main.json ba9d3f40, anm-mac/jets_inputs/jets_inputs.json 0807f73d with jets_inputs_inputs.npz 6e804f1c, T45-win/scratch/t45/diag/ref_new.json cb5525a6 (the Windows reference, an extra run) |
| checks | from `hp/`, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`, nice 10, `--threads` left at its default 2; three chains side by side (ref; jets; scaled) |

## Pass criteria (written before the run; from the Windows run of this order, #962, #1058, #935)

| check | passes when |
|---|---|
| build | exit 0 with the cap on. If the cgroup kills it: the result is the peak (`memory.peak`, and time -v's maximum RSS), and nothing else runs |
| crates | `hp/Cargo.lock` and the strings in the built .so name multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1 |
| ref (T81) | exit 0, "PASS: N outputs bit-identical" with N = 72 as in the Windows run (a different N would be reported, not rounded) |
| scaled (T81) | exit 0, every line bit-identical (22 of 22 at Windows), and its own control (scale wrong at order 7) fires |
| jets (anm-mac) | exit 0, 28 of 28 bit-identical. The "input DIFFERENT" line for M 32 may appear (numpy's resampling); it does not decide |
| jets `--mutate=kappa` | exit 1, 28 of 28 differ |
| control for ref | a copy of ref_main.json with one hash character changed: `ref --Ms=48` against it exits 1 and names that output (ref has no control of its own, so a pass that cannot fail is ruled out) |
| extra, not asked | `ref` against the Windows reference T45-win ref_new.json: exit 0 would mean the three platforms agree |

A check that gives another exit code than its row is a result, reported with its first differing line, not retried with a changed
flag. No threshold is changed to make a row pass.
