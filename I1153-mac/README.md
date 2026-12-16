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

## replan_h22: the 22-node walk's plan replanned (t5's m404, 2026-12-16)

The walk of `I1153-mm5/frontier/h22` kept one plan from W2 on. At W48 (D 3.00940625) its fresh-plan check (`rii.py --plan
own`, tol 1e-32) read 1.1e-22, 90 times under the 1e-20 gate and rising. `plan_steps_W48.txt` (`plan_steps.py`) gives the
reason: of the 21 segments only the tilted valley (segment 7) has fewer steps than a fresh plan needs (2,431 against 3,026),
while the other 20 hold 3,260 against 1,524. Replanning every segment at the check's tolerance (`pilot.py --replan
--replan_all --tol_step 1e-32 --hmax 0.05`) makes the walk's plan the check's own and cuts the steps from 5,691 to 4,550.

- `lane_a5.sh`, `lane_b5.sh`: mm5's `lane_a4.sh` and `lane_b4.sh` (raw 938ed9d624) with one change: `FIRST_SRC=<state.npz>`
  replaces the first point's source state and skips its build, so the first point after the replan starts from the
  replanned state as a copy start. `bash -n` passes on both.
- `replan_delta_check.py NEW.json STORED.json NEIGHBOUR.json`: the walk's bar on a replan, |Delta(new) - Delta(stored)| at
  most 1e-20, with its control (against the next point) always run. Tested on W47/W48: the same file passes, W47 as the
  stored one fails (5.1e-4).
- `plan_diag.py`, `plan_diag_W49r.log`, `plan_diag_W49.log` (the Mac, venv-fft, worktree d1d5147d9): why mm5's R3 (every segment
  replanned) failed its own-plan check at 1e-17. Each log gives the state's stored plan against a fresh plan at tol 1e-32,
  then the stored plan with one segment taken from the fresh one. On W49 (solved on the walk's plan) only the valley carries
  the fresh plan's |F| (5.536e-22); every other segment's fresh plan, even at a fifth of the steps (segment 18: 386 -> 68),
  leaves |F| at 1.504e-27. On W49r (re-solved on the replanned coarse outer segments) the valley's fresh plan is its own to
  1.7e-8 in step size, and the 1.082e-17 comes from segments 16-19, where the fresh plan asks 2-3 times the steps used
  (segment 18: 68 -> 180). So the coarse outer plan holds at a state solved on the fine one, but a state solved on the coarse
  one is rough there. The fix ordered in m408: replan the valley only (pilot.py --replan without --replan_all).
