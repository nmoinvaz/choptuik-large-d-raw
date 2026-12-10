# I1153-dh610/m317: the M 320 march below 3.018, one D at a time

Machine dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. t5's order of 2026-12-09 (after 3.018): continue in steps of 0.001
with the m318b recipe (`march_rn.py`, wip/i1153-renode a449041d, the kernel of 3.018), each D from the last three converged (replanned) states,
to |F| < 1e-20, 10 threads, nice 10, cap 14 h from the first call of 3.017 (`cap_start.txt`), down to D 3.012. Predictions of each D are in
`desk_m317.md`, written and pushed before its run. One subfolder per D (`D3.017/`, ...).

- `run_m317.sh D "Z1 Z2 Z3" K3`: waits for 6 GB of MemAvailable before the start (a gate, nothing is stopped mid-run), runs the sign and zero build
  controls (each must exit 1), then `drive_m317.py`.
- `drive_m317.py`: `march_rn.py` with `--tol 1e-20` appended to its pilot.py calls (solve and replan). Nothing else changes.
- D 3.017's `run.out` logs "control ... rc 0" for both controls: that script version read `$?` after `$(date)`. Both builds ended `B1: FAIL`
  (`m317_sign_build.out`, `m317_zero_build.out`), which is the exit 1. The script reads the exit code first from D 3.016 on.
- t5's order of 2026-12-09 (after 3.017): the cap moves to 15:00 UTC on 10 Dec, and the march takes up to 18 of 20 threads once D 32000's
  run has ended. From D 3.015 on, `run_m317b.sh` replaces `run_m317.sh` (cap 15:00 UTC 10 Dec; 10 threads while a #1235 unit `i1235*` is
  active, 18 once none is; the controls run once per D). `thr_watch.sh` (unit `i1153thr`) restarts the running D at a call boundary when
  the wanted thread count has changed and held for 3 min: it stops the D's unit within 5 min of a call's start and relaunches
  `run_m317b.sh`, which resumes from the checkpoint. D 3.016 runs under the first script (10 threads, its own timeout).
