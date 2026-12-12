# I1231-mm5i: D 3.04335 at M 512 on the tilted chart, a second machine's check of I1231-dh170d (#1231 order from t5)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, arm64), host nathans-mini.lan. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Code: main 5ac6ba91d (pilot.py 65137b397, stores h_x and hp_x) in worktree `~/Source/choptuik-i1231r6`; kernel and venv of
`~/Source/choptuik-i1231r5` (hp 8e42ee38a). 6 threads.

- `inputs/`: dh170's tilted M 384 state (I1231-dh170d/out/s384, sha256 4711f887...), its json and tails
- `tools/`: build_seed_tilt.py (mm5e's), replan_seed.py (dh170's, paths changed), run_pilot.sh, tails_pilot.py, memguard.sh
- `desk/`: predictions (written before the solve), selftest_chart (plain exit 0, noh exit 1), seed_selftest, replan_seed_control
- `states/`: seed1 (resampled), seed2 (replanned, solve input)
- `out/`: the solve

## Result (2026-12-12 10:57 UTC)
D 3.04335 M 512 converged on the tilted chart: 4 calls, 16629 s (6 threads), |F| 1.48e-29, Delta
2.4332179889879445378584803710848136939003831714057, change from M 384 -8.5776e-13. Against I1231-dh170d's final row
(Delta 2.4332179889879445332614682581104150884938476273952, |F| 8.9e-29, other machine, x86-64, its h):
mm5 minus dh170 = +4.597e-18, 5.4e-6 of the M 384 -> 512 change. Predictions: `desk/pred_D3.04335_M512.md`.
- `out/`: the pilot's log, json, jsonl, converged state `pilot_D3.043350_M512.npz` (stores h_x and hp_x), checkpoint, mem.log,
  `tails_D3.043350_M512.json` (tail_c 8.3e-43, tail_h 3.1e-58 at kc 100, ks 250; control ks 40 tail_h 3.1e-9 fires; |F| recomputed on the stored h_x
  equals the recorded F bit for bit), `lift_D3.04335_M512_points.jsonl` (the row)
- `desk/`: selftest_chart (exit 0, noh exit 1), seed_selftest, replan_seed_control, tails_run.log
