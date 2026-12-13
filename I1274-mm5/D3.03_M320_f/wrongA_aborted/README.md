# wrongA_aborted: two plan-only checks of p5y that ran at the wrong A and were stopped

Machine mm5. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (#1153 states).

`p5y_D3.0300_M320.npz` was made at A 2.5e-3 (its meta A; dh610's `run_q030c.sh`). `pilot.py` takes A from `--A`, default
1.45e-3, not from the state, and I passed none. The planner on that chart did not finish: 14 min in `Solver.plan` with 2
threads (the D 3.015 check took 18 s), where dh610's replan of the same state at A 2.5e-3 took 30 s. I stopped both runs
(one at `--tol_step 1e-32`, one at 1e-30). Their logs hold the start line only. The check that counts is `../chk/`.
