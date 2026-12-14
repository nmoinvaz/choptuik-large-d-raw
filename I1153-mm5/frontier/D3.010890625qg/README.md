# D3.010890625qg: q's quarter step (D 3.010890625, M 320) continued from its gate-stopped state, no max-norm cut

Machine mm5 (macmini-m5-pro, 8 threads; the gamma job `I1274-mm5/d31090625_m320/` runs on the other 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, hc 01:27 UTC on 2026-12-14). Written 2026-12-14 01:28 UTC, before the run.
Code: main 449a59248 (worktree choptuik-1153m, venv-1274 kernel), the same pilot.py as q's run.
Start: `../D3.010890625q/nh310890625q_D3.010891_M320_fail.npz` (sha256 f2bc5dd8a95cc51f8b7762856f7ef49d092d6d1bba6257ddde3b9a8e704e3cce, the state after q's call 3: max |F| 5.60e-3, Delta Delta0 + 1.975e-5, 2431 tilted steps).
Same way as `../D3.01090625cg/`: no --D, no --Delta0, `--tag nh310890625qg --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`.
Why: q's call 3 cut max |F| 11.6 times at lam 1 (6.49e-2 -> 5.60e-3, |F1|/|F0|^2 1000, 7.1, 1.33), so the gate stopped a run that was entering Newton's quadratic regime.

Rule (t5, 01:27 UTC), the Delta bar |Delta - Delta0| <= 1e-6 with Delta0 = 2.0786082394041329322782584732424669790307063468962 (q's start):
- converged with |Delta - Delta0| <= 1e-6: the frontier point. Replan (`--replan --replan_all`) and report at once.
- converged with |Delta - Delta0| > 1e-6: a different solution of the M 320 system at this D. No replan, keep the state, report at once with its Delta (t5 compares it with cg's spectrum).
- not converged by the gate: report the per-call triple.

Queue: starts when the fblocks chain ends (about 01:56). The nleq control and planted truth start after this chain (and its replan) ends; nleq run 3 stays held.
Files: `forecast_D3.010890625qg.md` (written before the run), `chain.sh`, `chain.out`, `run.log`, `probe_stop.txt`, `nh310890625qg_*`.

## Not run (t5, hc 05:58 UTC on 2026-12-14; written 06:02 UTC)

t5 dropped this run: "qg: no longer wanted. The 22-node walk replaces it." Nothing here was started; `chain.out` and `probe_stop.txt` hold only the stop at 02:06.
