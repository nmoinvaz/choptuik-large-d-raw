# I1153-dh170/m384: M 384 half-step solves at D 3.021 and 3.020 (#1153)

Machine: dh170 (Fedora, i7-7700, 4 cores / 8 threads, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5's hc of 2026-12-09 (dh610's recipe at M 384, half steps, cap 10 h for the solves). Code: branch wip/i1153-renode a449041d in worktree
~/Source/choptuik-1153-m384, venv .venv there, low-memory native build (log in build.log here).
- `PREDICTION.md`: the desk, the leave-one-out and the predictions, written before the first solver call.
- `loo384.py`, `loo384.out`, `loo384.csv`, `loo320.*`, `*_mutate.out`: the leave-one-out and its controls.
- `run_m384.sh`: the run (two build controls, then `march_rn.py` D 3.021 3.020 at 8 threads, 3.021 to the feeder tolerance 1e-12, 3.020 only if 3.021 converged), with a watcher for stop rule 1 (call 1 must cut |F| by 10x). `inputs/`: the three states of the parabola (sha256 in `SHA256SUMS`).
- Kernels: the four converged M 384 states were made by two kernels (dh610's 4692a7b8 build for 3.022 and 3.026, macm3's main cb6c9ab9 build for 3.024 and 3.028), with no bit check between them. They serve here as predictor inputs only; differences between converged states are at roundoff (t5, 2026-12-09), so this is not a defect for the parabola.
- Result (2026-12-10 03:57 UTC): call 1 of D 3.021 ended after 38184 s with no step (the f64-Jacobian step and the dd4 retry both gave no decrease of |F| 1.653e-2; reason `line search`, rc 1). `m384_D3.0210_M384_fail.npz` is the start state (zh, zl bit-identical to `m384s_D3.0210_M384.npz`). 3.020 was not started. The predictions are scored at the end of `PREDICTION.md`. `stop_watch.sh` and `stop_after_call1.sh` were the stop watchers of the t5 orders of 20:55 and 21:25 UTC (the run's limit was raised by a systemd drop-in, see `run.log`).
