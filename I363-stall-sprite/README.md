# I363-stall-sprite: what stops the tuning on |x| = 12 (#363): exact-Jacobian walks, branch-point loops, logs

Machine: Fly sprite (x86-64 Linux, 8 cores), agent t5/e, 2026-12-22. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Written by solver/inner_stokes/complex_amp_jac.py of branch wip/i363-stall; the start records are in `I363-r12-sprite/`.

- `walk_*.jsonl`: exact-Jacobian walks from the last converged records of the three stalled paths (`walk_old_r1_*`: the old r1 rule and
  the full arc; `walk_fixr1_*`: r1 fixed; `walk_arc08_*`: the arc at 0.8 r1, `path0c` the ray's continuation). `loop_*.jsonl`,
  `RESULT_loop_*.json`, `log_loop_*.log`: the branch-point loops and their verdicts. `r1scan_path0.jsonl` is empty (the run died).
- `*.log` (copied from the agent's folder): rho, noise, margin, contour, fraction, mp, check and mutation logs; `forecast.md` is the
  forecast written before the walks. `margin_*.log` come from a scratch script that is not in the repository.
- `review/`: the coordinator's rerun of every command on choptuik-sprite3, 2026-12-22 (`run.sh`; `rerun/rc.txt` has the exit
  codes and times). All tables repeat apart from timings. `rerun/loop1.log` used 24 steps where the first run used 16 and closes to
  1.6e-11 (first run 4.0e-12). `fscan.py`, `rerun/fscan_*.log`, `rerun/arcs*.log`: the root against the arc's radius (the `arcs`
  command of main's script).
- Empty files are walks that found no first point.
