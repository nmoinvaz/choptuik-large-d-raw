# I1231-mm5: low-D states lifted to higher M (highm_check.py lift), 9 points

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Started unattended on 2026-12-06 with one command:

    PY=~/venv-i1157/bin/python PYTHONPATH=~/Source/site_i1129_port HP=~/Source/choptuik-1129-port/hp LANES=3 THREADS=5 bash tools/lowd_lift.sh <raw clone> I1231-mm5

- `inputs/list.txt`: one point per line, "D start_state M1,M2,...", taken in order by the lanes. The start states are each
  point's best stored state (from this repository's T35-win, T45-win, T82-win, T100-win2, T105-win2, I343-win2, I945-win2,
  I775-win, or the coordinator Mac's hp/data/lowD_states, copied here unchanged).
- `out/lift_D<D>.jsonl`: one record per lifted M (Delta hi and lo, |F|, steps, tails, timings); `_points.jsonl` and `.log`
  beside it: the solves of both passes.
- `states/`: the converged states (`lift1231_D<D>_M<M>.npz`, pass 1 as `lift1231_p1_*`).
- `run.log`: the script's log; `push.log`: the pushes.

Stop rules and the meaning of the error bar are in the issue.
