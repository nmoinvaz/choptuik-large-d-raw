# I1239-dh170b: x86 loop check of PR 2, the f64 and f64h loops and the retries on multisolver 0.5.1

Machine: dh170-fedora (Linux x86-64, i7-7700, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1239
Task (t5, 10 Dec 2026): build commit a8f02ad66a735b597adfa6c992914c3b63ec32de of wip/i1239-newton-loop-f64 (three commits on 1c5868899,
the I1239-dh170 build's commit; multisolver 0.5.1 from crates.io) in worktree ~/Source/choptuik-1239b and a new uv venv ~/Source/venv-1239b,
the recipe of I1239-dh170 (`build_1239b.sh` here: low-memory, 6 jobs). Then, from hp/, `loop_check.py --threads=6` (pass: "bit for bit" for the
12 cases delta, far, stall, calls, refuse, f64, f64h, f64floor, f64retry, dd4, retry, dd4retry, exit 0; it also exits 1 when no case reached one of
the paths it lists) and the controls `--cases=dd4retry --mutate=ulp` and `--cases=stall --mutate=armijo` (each must exit 1 with differences).
Stop rules: build over 45 min or 16 GB; a case over 20 min.

## Commits
Built and run: a8f02ad66a735b597adfa6c992914c3b63ec32de (wip/i1239-newton-loop-f64).
PR 2 is now #1242, squashed and rebased onto main as 6d3147eb5 (t5, 09:27 UTC). t5 states its hp/src, Cargo files and loop_check.py are byte for byte
those of a8f02ad66, so these results stand for it. Checked here with `git diff a8f02ad66 6d3147eb5`: hp/src, hp/Cargo.toml, both Cargo.lock files,
hp/loop_check.py and hp/pyproject.toml are identical; hp/python/hpkernel/driver.py differs by 7 lines (`renode` sums the centre series in its
scaled variable; c2939d98f, from main). `loop_check.py` does not call `renode` (it imports `hpkernel.driver` only for the loop), so the 12 cases are unaffected by it,
but the installed driver of this build is not 6d3147eb5's.
t5 (09:28 UTC): the 7 lines are renode's centre series, which came from main (c2939d98f, not #1240) in the rebase. No loop_check case calls renode.

## Results (10 Dec 2026, 09:14-10:01 UTC)
Build of a8f02ad66: 08:58:10-09:13:57 UTC, wall 15:46.84, peak 8.6 GiB (9042984 kB), rc 0, hpkernel from ~/Source/venv-1239b (avx2). Case size D 3.7, M 80.

| run | exit | result |
|---|---|---|
| `loop_check.py --threads=6` (09:14-09:55) | 0 | PASS: every case bit for bit, all 12 |
| `--cases=dd4retry --mutate=ulp` | 1 | fires: zl 5121 of 5121 differ, record 0 F 3.8671630141e-07 against 3.8671630159e-07 |
| `--cases=stall --mutate=armijo` | 1 | fires: zl 5051 of 5121 and lu_solve lo 5121 of 5121 differ, record 3 lam 0.125 against 0.0009765625 |

| case | steps | lam | end | s |
|---|---|---|---|---|
| delta | 3 | 1, 1, 1 | converged | 254 |
| far | 6 | 1 x 6 | converged | 443 |
| stall | 5 | 1, 1, 1, 0.125, 0.5 | stall | 323 |
| calls | 5 | 1, 1, 1, 0.125, 0.5 | stall | 315 |
| refuse | 3 | 1, 1, 1 | line search | 258 |
| f64 | 3 | 1, 1, 1 | converged | 25 |
| f64h | 3 | 1, 1, 1 | converged | 135 |
| f64floor | 8 | 1 x 6, 0.00390625, 0.001953125 | stall | 300 |
| f64retry | 6 | 1, 1, 1, 1, 0.5, 0.125 | line search | 108 |
| dd4 | 6 | 1 x 5, 0.5 | stall | 32 |
| retry | 3 | 1, 1, 1 | converged | 210 |
| dd4retry | 3 | 1, 1, 1 | converged | 49 |

Longest case 443 s, inside the 20 min stop rule. The main run's last line is "PASS: every case bit for bit"; it exits 1 when a listed path is not reached, and it exited 0.
`driver.py:161: RuntimeWarning: overflow encountered in square` (the residual norm of `Fh + Fl`) is printed once in loop_check.log, between the dd4 and retry lines, and in the ulp control's dd4retry run. It does not change a result: both sides give the same bits. Its origin (stderr and stdout are ordered separately) is not traced.
