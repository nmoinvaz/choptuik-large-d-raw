# I1239-dh170: x86 loop check of the exact-Jacobian Newton loop on multisolver's Armijo rule (PR #1241)

Machine: dh170-fedora (Linux x86-64, i7-7700, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1239
Task (t5, 10 Dec 2026): build commit 1c5868899f68ddb9b2d839a103a6a173e7138f36 of wip/i1239-newton-loop (one commit on 261e7da9,
the I1238-dh170/md720 build's commit) in worktree ~/Source/choptuik-1239 and a new venv ~/Source/venv-1239 (made fresh with uv from
requirements.txt, not a copy of venv-md720, so no older multidouble to remove), low-memory recipe, 6 jobs, as `build_1239.sh` here.
Then, from hp/, `loop_check.py --threads=6` (pass: "bit for bit" for the 5 cases delta, far, stall, calls, refuse; exit 0) and its two
controls, `--cases=delta --mutate=ulp` and `--cases=stall --mutate=armijo` (each must exit 1 with differences).

## Results (08:19 to 08:55 UTC 10 Dec 2026; versions.txt, build_1239.log, exit_codes.txt)
Build: 15:34 wall, peak RSS 7.9 GiB (largest process), rc 0, inside the stop rule (45 min, 16 GB).
| run | log | exit | result |
|---|---|---|---|
| `loop_check.py --threads=6` | loop_check.log | 0 | PASS: every case bit for bit (delta 244 s, far 440 s, stall 319 s, calls 314 s, refuse 257 s) |
| `--cases=delta --mutate=ulp` (control, must exit 1) | loop_mutate_ulp.log | 1 | fires: zl 5102 of 5121 words differ, lu_solve lo 5121 of 5121 |
| `--cases=stall --mutate=armijo` (control, must exit 1) | loop_mutate_armijo.log | 1 | fires: record 3 lam 0.125 against 0.0009765625 |
Case steps and lam at M 80, D 3.7: delta 3 steps all lam 1 (converged); far 6 steps all lam 1 (converged); stall 5 steps lam [1, 1, 1, 0.125, 0.5] (stall);
calls the same lam as stall (stall); refuse 3 steps lam 1 (line search ends).
