# I1231-macm3: low-D states lifted to higher M (highm_check.py lift), 19 points

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Started unattended on 2026-12-06 with one command:

    PY=~/Source/venv-macm3-i1153/bin/python HP=~/Source/choptuik-i1153m3/hp LANES=2 THREADS=4 bash tools/lowd_lift.sh <raw clone> I1231-macm3

- `inputs/list.txt`: one point per line, "D start_state M1,M2,...", taken in order by the lanes. The start states are each
  point's best stored state (from this repository's T35-win, T45-win, T82-win, T100-win2, T105-win2, I343-win2, I945-win2,
  or the coordinator Mac's hp/data/lowD_states, copied here unchanged).
- `out/lift_D<D>.jsonl`: one record per lifted M (Delta hi and lo, |F|, steps, tails, timings); `_points.jsonl` and `.log`
  beside it: the solves of both passes.
- `states/`: the converged states (`lift1231_D<D>_M<M>.npz`, pass 1 as `lift1231_p1_*`).
- `run.log`: the script's log; `push.log`: the pushes.

Stop rules and the meaning of the error bar are in the issue.

- 2026-12-08 21:32 UTC: `states/lift1231_D3.118750_M320.npz` and `lift1231_p1_D3.118750_M320.npz` (D 3.11875, M 320, converged, |F| 2.5e-29, Delta 2.8521465028722472) were missing: the lift died at its reload (FileNotFoundError for `D3.1187` against the stored `D3.118750`; fixed in main 191bf1139) after the states were written. Copied unchanged from `hp/data/lowD_states` of the checkout the lifts used (sha256 a36b2689, f3af1ac8) at t5's request.
