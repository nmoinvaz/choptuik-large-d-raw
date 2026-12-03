# I1135-mac/breakfix: four MustFail breaks made to fail in their proofs (#1135)

Machine: Nathan's Mac (Apple M5). Lean v4.34.1, Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Branch: wip/i1135-breakfix (326a0674), two commits on main 338b16b7.

| run | exit | result |
|---|---|---|
| per break, main's files (`perbreak_before.log`) | 1 each | d: wrong_wrV_continuousAt only statement errors and a timeout; zc: wrong_sum4_comm only statement errors; o: lemmaB81, lemmaB81_log only name errors |
| fixed files (`run_after.log`, `*_after.out`) | 1 each, as a MustFail file must | d 34, zc 45, o 78 errors |
| per break, fixed files (`perbreak_after.log`) | 0 each | no defect |
| true scripts (`run_true.log`, `TrueScripts.lean`, `.out`) | 0 | the modified scripts prove the true lemmaB81 and lemmaB81_log |

Not done: the full ci_review and check_numbers run on the branch was stopped at 15:23 UTC when the Lean work paused.
