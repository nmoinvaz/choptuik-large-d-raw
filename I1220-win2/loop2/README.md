# I1220-win2/loop2: full solves at the 25 chain_fit D below 216 that the loop left (criteria sections 28 to 30)

Machine win2 (terminal t3b). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1220 (t5's order of 8 Dec 2026).
Registered in `I1220-win2/criteria.md` sections 28 to 30 before the first run.

| File | What |
|---|---|
| `d_list.txt` | the 25 D in run order (the pilot 215.13125 first) |
| `states.tsv` | D, folder of the pinned raw tree (raw-pinned-i1177, a4f16c636) holding its `anm_pin3_D<D4>.npz`, the state's git blob |
| `loop2_1220.sh` | `loop/loop_1220.sh` (git blob 6c8d514f) with the D list and state folder from the two files above, its own folder, HOURS 16; `loop_vs_loop2.diff` is the whole difference |
| `push_far.sh` | `loop/push_far.sh`, byte for byte |
| `tools/` | the grade, record and push scripts of the loop with loop2's paths (`mk_loop2_tools.py` makes them from the loop's) |
| `predict_loop2.py`, `prediction.csv`, `delta_all_*.csv` | the prediction of direct minus chain row per D (section 30) and its two input tables (main 191bf113 and ba27c49e) |
| `grade/` | the graders' output and `summary.tsv`, one line per D (written during the runs) |
| `run.log`, `claim/`, `push.log` | the runner's log, claims and pushes |
