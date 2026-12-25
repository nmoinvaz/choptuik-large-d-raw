# forecast (written 2026-12-24 21:3x UTC, before the runs)

- Baseline `simple_zero_check.py` (M 1,3, J 200, prec 600), one process, nice 19: all criteria pass, exit 0, about 20 min.
  Every number within a factor 2 of data/simple_zero.csv except timing-free ones, which match digit for digit.
- Mutations leading (seconds), sign, moved, column, deep: each exit 1, each fails the rows its docstring names. 10-20 min each.
  Run as a second process in sequence. Two processes at most.
- My planted fault (not one of the five): see below, filled in before its run.

## Added 21:29 UTC, before the runs of simple_zero_review_check.py (written 21:28)

| run | forecast time | forecast result |
|---|---|---|
| `--mutate=cover` (R2 only) | seconds | exit 1 (199 missing from the list) |
| plain R2 (inside the default run) | seconds | note's list equals csv; gaps 39-43, 47-59, 63-99, 103-133 |
| R1 planted (smooth, noise, singular) | seconds | smooth ratio ~4, neumann < 0.5 pass; noise and singular fail |
| `--mutate=noise`, `--mutate=singular` | seconds | exit 1 each |
| R0 at M = 5, 7, 9 | M 9 under 5 min | all < 1e-30 (exit 0): the note's structural argument holds |
| `--mutate=dc0` | M 1-9 | exit 1 (the note's own control) |
| `--mutate=v0` | M 1-9 | exit 1 (V(0) != 0 spoils the leading matrix); if exit 0, K0 does not see V(0) |
| `--mutate=dv0` | M 1-9 | exit 1; if exit 0, the doubled matrix does not depend on dV(0) |
| `--real=1,3` | 3 calls of jump_jacobian per M; under 15 min at M 1, under 40 at M 3 under load | ratio near 4 at M 1; at M 3 the ratio may be erratic (equilibrated sv 7.5e-7) |
| `--plant=jumpsign --M=1` (simple_zero_check.py with D[nu] + conj(D[-nu])) | about 10 min | exit 1 (K5 Newton step at the zero is far above 1e-9) |
| `--plant=dupcol --M=1` (last Jacobian column copied from the first) | about 10 min | exit 1, by K5res or by an exception from the inverse of a singular matrix; if by the exception, the criterion itself did not fire |

## Scored 22:31 UTC
- Baseline: exit 0 as forecast. Time 386 s (M 1) + 1914 s (M 3) = 38 min against 20: 1.9x over, the machine was loaded (a 1700% job).
  "Timing-free numbers match digit for digit": WRONG for K5. The K5 jump numbers differ from data/simple_zero.csv at the 5th digit of
  the columns and by a factor 2.6 in the Newton step (8.7e-11 stored, 2.3e-10 here at M 1). K0-K4 match digit for digit.
- Mutations leading, sign: exit 1 as forecast. moved: fails K2 windows (8.9) and K4 as forecast. column, deep: running.
- cover, noise, singular: exit 1 as forecast. Plain R2: list equals csv; gaps as forecast.
- R1 planted: smooth ratio 4, neumann 8e-5 as forecast; noisy (1e-6) also passes (its E bounds the true error), noisy_large and singular fail.
- R0 M 5, 7, 9 (and 11, 15, 21): all below 5e-69, as forecast.
- v0, dv0: forecast exit 1, WRONG: both exit 0 (the leading matrix is diagonalizable without V(0) = 0 and dV(0) = 0); they became --vary, not mutations.
- dc0: exit 1 at M 1, 3, 5 as forecast (2e-3, 5.9e-3, 1.2e-2).
- --real=1,3: M 1 ratio 0.41, M 3 ratio 0.81: forecast "near 4 at M 1" WRONG; the differences are noise-dominated. Neumann 4.7e-5, 0.096. Time: M 1 + M 3 in 11 min.
- plant jumpsign: exit 1 as forecast, by K5 newton_step_of_jump_at_zero, 494 s. plant dupcol: exit 1 as forecast, by ZeroDivisionError (no criterion fired).
- (00:39 UTC) mutations column and deep: exit 1 as forecast; column fails K6 jump_vs_certified (1.06), deep fails both K5 rows at M 1 and M 3. Loop total 4 h 40 min under load.
