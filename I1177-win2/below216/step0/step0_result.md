# I1177-win2/below216/step0: the degree-3 test, result (run 2026-12-05 15:43 to 15:45 UTC, win2, 4 threads, guess and jump only)

Rule and controls: `../../step3/plan_below216.md` section 8, pushed (f3c275f8d) before the run. `grade_step0.py` prints the comparison; `step0_result.json` holds the numbers. Tools: `../tools/ladder_new_deg.sh` (blob ce3beb8a, the pinned ladder_new.sh less two edits), `../run_point_deg.sh`; shifted state `D250_h31_shift1e-7.npz` (blob d7479ae1, D250_h31.npz's zh times 1 + 1e-7; `make_shifted_state.py`).

## The guess's max |F| per block (double-double), the jump, and the guess's Delta distance

P3, D 216.13125:

| case | blocks 1 to 7 | start max \|F\| | iterations | end qd \|F\| | guess − converged Delta |
|---|---|---|---|---|---|
| mm5, degree 2 | 4.5e-10 4.7e-10 7.2e-10 1.4e-09 3.0e-09 2.5e-08 6.6e-17 | 2.47e-8 | 3 | 5.3e-29 | −2.977e-8 |
| win2, degree 2 | 4.5e-10 4.7e-10 7.2e-10 1.4e-09 3.0e-09 2.5e-08 2.1e-16 | 2.47e-8 | 3 | 6.2e-29 | −2.977e-8 |
| win2, degree 3 | 2.8e-09 1.9e-09 1.6e-09 1.2e-09 6.9e-10 2.0e-07 1.8e-15 | 2.04e-7 | 3 | 2.6e-29 | +2.078e-10 |
| win2, degree 3, D 250 shifted | 4.2e-08 3.2e-08 4.1e-08 5.0e-08 5.9e-08 8.1e-06 3.5e-15 | 8.14e-6 | 4 | 5.8e-29 | |

P2, D 228.13125:

| case | blocks 1 to 7 | start max \|F\| | iterations | end qd \|F\| | guess − converged Delta |
|---|---|---|---|---|---|
| mm5, degree 2 | 1.1e-09 7.9e-10 8.4e-10 1.2e-09 1.9e-09 1.2e-07 2.9e-16 | 1.15e-7 | 3 | 2.4e-29 | −1.825e-8 |
| win2, degree 2 | 1.1e-09 7.9e-10 8.4e-10 1.2e-09 1.9e-09 1.2e-07 4.5e-16 | 1.15e-7 | 3 | 5.2e-29 | −1.825e-8 |
| win2, degree 3 | 5.7e-09 3.8e-09 3.3e-09 2.3e-09 1.4e-09 6.6e-07 2.7e-15 | 6.56e-7 | 3 | 2.0e-29 | +8.74e-11 |
| win2, degree 3, D 250 shifted | 1.3e-07 9.8e-08 1.3e-07 1.5e-07 1.8e-07 2.5e-05 1.1e-14 | 2.55e-5 | 4 | 4.1e-29 | |

## Against the rule

- **R1 fails at both D.** The degree-3 guess's |F| is above mm5's degree-2 guess's in five of the seven blocks at P3 (2.8e-9 against 4.5e-10, 1.9e-9 against 4.7e-10, 1.6e-9 against 7.2e-10, 2.0e-7 against 2.5e-8, 1.8e-15 against 6.6e-17; blocks 4 and 5 are below) and at P2 in six (blocks 1 to 4, 6 and 7 above; block 5 below); its max |F| is 8 times (P3) and 5.7 times (P2) the degree-2 guess's.
  The Delta distance is what the model said (+2.078e-10 and +8.74e-11 against +2.08e-10 and +8.73e-11): the Delta component is nearer, the state is not. The cubic extrapolation of the h13 states carries more of their noise into the other components.
- **R2 passes at both:** the degree-3 jumps converge in three iterations (the degree-2's three), end state |F| 2.6e-29 and 2.0e-29.
- **The control fires at both:** the shifted guess is far above mm5's in every block (start |F| 8.1e-6 and 2.5e-5), and its jump needs four iterations.
- **Setup check, as written, fails at both, and so the test is void by my own rule**: (i) the degree-2 reproduction matches mm5's blocks 1 to 6 to every printed digit, and block 7 (the horizon block, a 1e-16 rounding floor) is 2.1e-16 against 6.6e-17 (P3) and 4.5e-16 against 2.9e-16 (P2): win2's kernel against mm5's, a difference I did not allow for; my tolerance on it (5%) was wrong for a block at the rounding floor;
  (ii) P2's converged Delta differs from mm5's by 1.9e-18 (1.688846839838170554605296 against ...556543138) against my 1e-18 (P3: 4.9e-19), a tolerance I took to be set by the first-order bound (3e-20) and which the two machines do not keep. The degree-2 guess distances (−2.977e-8, −1.825e-8) and the iteration counts (3, 3) reproduce mm5's.
  Neither bears on R1: the failures are factors of 2 to 8, in blocks 1 to 6.

Verdict: the degree-3 guess is not shown to be as good as the degree-2 one by the rule's measure (R1 fails), and by the letter the test is void on two setup tolerances. Either reading leaves the degree-2 chain of the plan, D 206 first (t5's order for a fail).
