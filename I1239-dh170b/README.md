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
hp/loop_check.py and hp/pyproject.toml are identical; hp/python/hpkernel/driver.py differs by 7 lines (c2939d98f, `renode` sums the centre series in its
scaled variable, c2939d98f, from main). `loop_check.py` does not call `renode` (it imports `hpkernel.driver` only for the loop), so the 12 cases are unaffected by it,
but the installed driver of this build is not 6d3147eb5's.
t5 (09:28 UTC): the 7 lines are renode's centre series, which came from main (c2939d98f, not #1240) in the rebase. No loop_check case calls renode.
