# fblocks: where a tilted state's residual and its Newton step sit, per block (cg's planted check, q's stopped state, q's copy step)

Machine mm5 (macmini-m5-pro, 8 threads, the ones of D3.010890625q after its gate). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5, hc at 00:57 UTC on 2026-12-14. Written 2026-12-14 00:58 UTC, before the runs; `forecast.md` was written at the same time.

Tool: `hp/i1153/fblocks.py` from main 8b0eae05a (sha256 626cfd5df35949ed0e7cb1f38019cc3ff84a5d32c50b271830408d15eb2cf70c, 125 lines), taken alone into
the worktree `choptuik-1153m` (HEAD 449a5924) with `git checkout 8b0eae05a -- hp/i1153/fblocks.py`; no other file of that worktree changed,
so the gamma job running from it (I1274-mm5/d31090625_m320) is untouched. Venv-1274, `nice -n 10`, through `i1274-scratch/fb.sh`. It prints only.

Start rule: the chain waits for the pilot of D3.010890625q (`--tag nh310890625q`) to stop and its own chain check to finish; if q passed
its gate and the replan runs, nothing starts. The gate is kept as written (about 01:25).

Runs (each into its own .out, with start, end and `job rc`):

1. `plant6.out`: cg's converged state `../D3.01090625cg/nh31090625cgr_D3.010906_M320.npz`, `--threads 8 --mutate=plant:6` (must exit 0);
   `noplant6.out`: the same with `--mutate=noplant:6` (must exit 1). Stop and report if either differs.
2. `qstop.out`: q's `_fail.npz` (its last checkpoint state if there is none), `--threads 8`: the residual blocks of the stopped state.
3. `qstep.out`: cg's state with `--D 3.010890625 --Delta0 2.0786082394041329322782584732424669790307063468962 --threads 8 --step`: the residual
   and the f64 Newton step at q's copy start (one f64 Jacobian).

What it decides (t5): residual and step in one block, then nonlinear elimination of that block; spread out, then the Newton step's damping
(Deuflhard's natural test); the top-band share near 1 where the step is largest, then the top harmonics (dealiasing).

Files: `forecast.md`, `chain.sh`, `probe_stop.txt`, `plant6.out`, `noplant6.out`, `qstop.out`, `qstep.out`.
