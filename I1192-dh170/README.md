# I1192-dh170: c13 of the double-double rows at D 10, 25, 40, 55, 60.3 by the 13 -> 17 -> 21 chain, with a plant, a route check and the cut table

Machine dh170 (Linux x86-64, i7-7700, 8 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1192

Code: branch wip/i1192 = main e413fbed + 3d74c8d6 (hp/qd_window.py with --kfreeze and --plant, the commit 8ca00723 of wip/i1176-pilot,
which main does not have; every #1176 record was made with it).

- `PLAN.md`: the bars and predictions, written before the first run.
- `inputs/`: the five stored double-double states (hp/data/states of main for D 10, 25.08, 40.02, 55.04; D 60.3063 is the copy of
  I1176-dh170/inputs/up14_D60.3063.npz).
- `run_kf.sh`, `chain.sh`, `extras.sh`, `sched.sh`: the runs. `rec_<tag>.jsonl`, `run_<tag>.log`, `states_kf/<tag>/`: their output.
