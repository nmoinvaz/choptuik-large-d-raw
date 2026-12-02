# I1153-mac: probes for continuing the low-D family through the sonic closing (design stage)

Machine: the Mac (t5p), one process at nice 10, 2026-12-02 21:53–22:13 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. The design is notes/LOW_D_CONTINUE.md of the code
repository (branch wip/i1153-lowerD).

## What is here

- `probes/p1_valley_profile.py`, `probes/p1_run.sh`: each state's valley segment (the plan's densest) integrated along
  its stored plan with hpkernel's Taylor stepper; min and mean of c − x per step, the curvatures of the gap in x and θ.
  Outputs `p1_D3.043350/`, `p1_D3.043150/`, the control `p1_D3.043350_mutate_shift/` (equations at D + 1e-4, must fail
  its end check), logs `p1_*.log` (exits 0, 0, 1).
- `probes/p2_tilt_segment.py`, `probes/p2_run.sh`: the valley segment marched in the tilted variable ξ,
  x = ξ + h(θ)β(ξ), in f64 DOP853 on the converged states; variants (rtol 1e-13, half A, κ 2, M 384), the baseline
  march in x (A = 0), and the control `--mutate=nochart` (must fail). Outputs `p2/*.json`, `p2/*.log`, `p2_run.log`.
- `probes/p3_series_pilot.py`: Δ and dΔ/dD from the Δ(D) series at D0 3.0475 (raw I1067-dh610, I1014-dh170) at
  3.04315 (control against Newton, bar 1e-9), 3.0430, 3.0425, 3.03, 3.02. Output `p3/pilot_predictions.csv`; control
  `p3_mutate/` (Δ_3 × 1.001, exit 1). Logs `p3_series_pilot*.log`.
- `probes/p5_mdiff.py` (2026-12-02 22:21–22:23 UTC): the x chart's own τ truncation per node, the stored D 3.04315 states
  at M 320 and M 384 compared on the M 384 grid. Output `xchart_mdiff.csv`, `p5_mdiff.log` (exit 0); control
  `p5_mutate/` (the M 320 grid shifted by one point, exit 1).
- `probes/p4_summary.py`: `valley_shape.csv`, `tilt_runs.csv`, `oval.csv` (*estimate*), `cost.csv` (*estimate*), with
  checks (exit 0, `p4_summary.log`) and their control (`--mutate`, exit 1, `p4_summary_mutate.log`).
- `superseded/`: first runs replaced after faults, kept for the record (notes/LOW_D_CONTINUE.md §7): probe 1 on the
  wrong segment, probe 2 with a margin taken over rejected stages (two runs), probe 3's control without its flag.

## Inputs (read with git show from this repository, not copied)

`I343-win2/states/lowD343_D3.043350_M320.npz`, `I945-win2/leg/states/lowD343_D3.043150_M{320,384}.npz`,
`I945-win2/leg/leg_points.jsonl`, `I926-mac/tangency_M320.log`, the series npz of `I1067-dh610/` (M 512) and
`I1014-dh170/` (M 384p, M 320), and the code repository's `hp/data/delta_all.csv` at 42681fc2.

## Software

~/venv-314 (Python 3.14, numpy, scipy 1.18.1), hpkernel built 2026-11-08 (load, make_solver, integrate only).
