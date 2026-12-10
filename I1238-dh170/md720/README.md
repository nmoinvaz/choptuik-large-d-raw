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
