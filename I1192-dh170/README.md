# I1192-dh170: c13 of the double-double rows at 9 nodes (D 10 to 60.3) by the 13 -> 17 -> 21 chain, with plants, a route check, the cut table and the err envelope's downstream runs

Machine dh170 (Linux x86-64, i7-7700, 8 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1192

Code: branch wip/i1192 on main 817c6fa4 (hp/qd_window.py with --kfreeze and --plant is main's 20669afa).

- `PLAN.md`, `PLAN2.md`, `PLAN3.md`: the bars and predictions, each written before its runs (plan 2: the nodes D 36.07, 47.01 and the crossing
  nodes D 38.02, 39.00; plan 3: the downstream runs of the step envelope).
- `PROPOSAL.md`: the measured table, the step envelope, its downstream effect and what does not hold. `err_envelope_code.diff`: the code diff.
- `inputs/`: the stored double-double states of the nine nodes (hp/data/states of main; D 60.3063 is the copy of I1176-dh170/inputs/up14_D60.3063.npz).
- `chain.sh`, `extras.sh`, `list*.txt`, `sched.sh`: the runs. `rec_<tag>.jsonl`, `run_<tag>.log`, `ok_*`: their output. `run_{checks,cover,verify,...}.log`:
  `hp/freezing_cut_dd.py`'s checks. `logs/`: update_delta, dinf_budget (main, branch, controls), check_numbers and err_classes runs.
