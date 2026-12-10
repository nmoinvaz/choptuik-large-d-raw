# I1238-dh170/md720: native x86 bit checks of hp on multidouble 7.2.0, multisolver 0.5.0, multishoot 7.0.0

Machine: dh170-fedora (Linux x86-64, i7-7700, AVX2).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1238
Task (t5, 10 Dec 2026): build the commit of branch wip/multi-crates-md7 that t5 names, in worktree ~/Source/choptuik-md720 and venv
~/Source/venv-md720 (low-memory recipe, 6 jobs, as the baseline `../build_main_1210.sh`), then run the baseline's six checks
(`run_ref_scaled.sh`, `run_jets_lu.sh`: the baseline's scripts with the venv and worktree paths changed) against the same stored references,
and compare each with the baseline in `..` (I1238-dh170, main 435c8639). Part 1 (scripts, no build) is done; part 2 waits for the commit.

The lu check hashes the octo-double step's pivot range (`newton_o_piv`, M 32) beside the solution parts. t5 expects the new kernel to
report a pivot range where the 7.1 branch gave NaN; the stored reference holds only hashes, so a DIFFERS on `newton_o_piv` alone is listed
apart from the solution bits, and the new range is printed from the build.

## Results (build of 261e7da9 of wip/multi-crates-md7; checks 07:03 to 08:00 UTC 10 Dec 2026; versions.txt, build_md720.log)
Baseline: main 435c8639 (`..`, 172c32bb5). Same references, same scripts, same threads.
| check | baseline exit, result | md720 exit, result | log |
|---|---|---|---|
| ref --Ms=8,16,32,48,64,80,96,128 | 0, 192 bit-identical | 0, 192 bit-identical | ref_compare.log |
| scaled | 0, PASS (22 lines bit-identical, control fires) | 0, PASS (22 lines bit-identical, control fires) | scaled_compare.log |
| jets | 0, 28 bit-identical | 0, 28 bit-identical | jets_compare.log |
| jets --mutate=kappa (must fail) | 1, 28 of 28 differ | 1, 28 of 28 differ | jets_mutate_kappa.log |
| lu | 0, 31 bit-identical | **1, 5 of 31 differ** | lu_compare.log |
| lu --mutate=norefine --Ms=32 (must fail) | 1, 16 of 20 differ | 1, 16 of 20 differ | lu_mutate_norefine.log |

The five lu outputs that differ are all the octo-double solves at M 32: `newton_o_dz`, `olu_delta`, `olu_delta_t`, `olu_dir`, `olu_dir_t`.
Every pivot hash is bit-identical, `newton_o_piv` included (8d327ff02506d09c, equal to `newton_q_piv`'s), so no pivot-range difference shows in this check.
The other 26 outputs (the quad-double ones at M 32 and 48, `jacobian_o`, `residual_o`, the octo-double `F` and the quad LU solves) are bit-identical.
Not sized here: how far the five octo-double solutions are from the baseline's (the check compares hashes; `--arrays` plus `I1169-dh170/lu/lu_size.py` would size them).
