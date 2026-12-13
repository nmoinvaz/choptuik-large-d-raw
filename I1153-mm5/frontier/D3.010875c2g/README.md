# I1153-mm5/frontier/D3.010875c2g: lane B's D 3.010875 run continued past call 1 without the max-norm cut

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 18:42 UTC 2026-12-13 (hc). `../D3.010875c2/` (the copy start from nh3109375cf at D 3.010875, h 6.25e-5) was stopped at call 1 by `--min_cut 2`: max |F| 3.92e-02 -> 7.25e-02 at lam 1. The pilot's
Armijo test is on the residual's 2-norm and the reported |F| and `--min_cut` are on the max norm, so a run whose 2-norm still falls can be stopped by the cut (t5's reading; the other
cause that fits is a Jacobian that does not match the residual at the start; the h-halving of `../D3.01090625c/` shows the error of call 1 is first order in the step, not quadratic).
This run takes the state kept after call 1 (`../D3.010875c2/nh310875c2_D3.010875_M320_fail.npz`, at D 3.010875, max |F| 7.25e-02 expected) and goes on with no cut rule:

`pilot.py <that state> . --tag nh310875c2g --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8` (no `--D`, no `--Delta0`).

Stop rule: the gate (max |F| not below 1e-3 after 3 calls) or a line-search failure (the pilot's own stall rule, 3 accepted steps that do not halve |F|, also stays on). Delta bar 1e-6 against
2.0783657248774486745200736926125732060933282014211 at convergence; then `--replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310875c2gr --tol 1e-26 --floor_cut 10`.
Report per call: max |F|, lam, max|dz|, dDelta. Tool: `hp/i1153/pilot.py` at worktree choptuik-1153m 2a6d787fc, venv-1274.

Files: `forecast_D3.010875c2g.md` (written before the run), `chain.sh`, `run.log`, `nh310875c2g_*`, `probe_stop.txt`.

Result (20:27:22 UTC): the gate. Max |F| 7.25e-2, 1.05e-2, 4.84e-3, 4.14e-3 after the start and each of 3 calls; not converged; Delta = Delta0 + 2.6e-7 (unconverged). No replan. Forecast scored in `forecast_D3.010875c2g.md`.
