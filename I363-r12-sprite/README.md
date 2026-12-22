# I363-r12-sprite: sector runs of the complex-amplitude circles R = 5 and 12 (#363), M = 3, omega_inf

Machine: Fly sprite (x86-64 Linux, 8 cores), agent t5/d, 2026-12-22. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Written by solver/inner_stokes/complex_amp_rays.py of branch wip/i363-r12; read with its `join`, `wedge`, `compare`, `cover`, `sens`.

- `R5K4/`, `R5K4_half/`: the R = 5 control, K = 4 (dx 0.25) and sector 3 again at dx 0.125.
- `R12K16/`: K = 16 sectors 0, 1, 14, 15 (`sector_R12_K16_<j>.jsonl`, one record per accepted point; `*_part*.log` are the logs
  of earlier segments of a resumed run); `killed/` holds sectors 0, 1, 2 of the first pilot.
- `R12K16_halfarc/`: arcs of sectors 15 and 0 at half the step (the ray copied from `R12K16/`).
- `R12K16_half/`, `R12K16_half_r1/`, `R12K16_r235/`, `R12K16_r30/`, `R12K16_small/`, `R12K16_fresh/`: sector 14 (ray at arg -pi/4) at half
  step, at fixed r1 = 0.2354 (coarse and half), at r1 = 0.3, with steps of 0.03, and with a fresh Jacobian at every point; all stalled.
- `R12K4/`, `R12K4_fresh/`: K = 4 sectors 0 to 3 (stalled or stopped by hand; `sector_R12_K4_2_before_truncate.jsonl.bak` is
  the file before its bad tail was cut); `old/` the first K = 4 run with the logarithmic guard.
- `diag/`: the experiments of proof/P5_scope.md 7.9.3 and 7.9.4 (scripts `*.py` and logs `*.log`), `forecast.md`.
- `review/`: the reruns on arm64 macOS: `join`, `wedge`, `compare`, `cover` with their controls, and `complex_amp.py check` before and after its fix.
