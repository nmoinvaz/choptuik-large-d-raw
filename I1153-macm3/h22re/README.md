# I1153-macm3/h22re: 22-node re-solves of D 3.01125 and 3.0115 at M 320

Machine macm3 (MacBook Air M3, 8 cores, 24 GB; terminal t42). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153.
Order: t5, hc 08:14 UTC 2026-12-14; this file written 2026-12-14 08:16 UTC, before any run. Recipe: mm5's R1 and R2 of `I1153-mm5/frontier/h22/` (a 22nd node at x 0.9875 on the horizon side, then `pilot.py` with no --D and no --Delta0).

Code: main d96ad9d5 (worktree `choptuik-1153h22`, detached, unchanged), `hp/i1153/node_half.py`, `pilot.py`, `nleq.py`; venv-1274 (kernel hpkernel built at 65bdff00, no rebuild). Both tools print `--help` (exit 0, read before any run).

Inputs (read by `git show` from the raw-data repository at origin/main 118586084, unchanged, kept in `scratch-1274/h22in/`, not in this folder):

| point | D | state | sha256 | Delta21 |
|---|---|---|---|---|
| a | 3.01125 | `I1153-mm5/seeds/nh31125f/nh31125f_D3.011250_M320.npz` (blob 91d58412, 21 nodes, 4639 stored steps) | 9bc2cb0dbb25987c0c4c844a762e2705c3332e08d1b95139ec3df67e6c6fde4a | 2.0841496735370306 |
| b | 3.0115 | `I1153-mm5/seeds/nh3115f/nh3115f_D3.0115_M320.npz` (blob c4b5a098, 21 nodes, 4178 stored steps) | fac27e73832a8f1ff787b6ded19b5af9eb27cea9012e0b5a720f608b6d83bd0d | 2.0879698649902436 |

Per point, a then b, `nice 10`, 6 threads (`run_h22re.sh`): `node_half.py <in> <point>/start.npz --side horizon --threads 6` (N1 to N3 must pass, exit 0, else stop and report), then `pilot.py <point>/start.npz <point> --tag <re311250h22|re31150h22> --threads 6 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`.
Report per point: max|F| per call, the Delta string, Delta22 - Delta21 against the Delta above, the wall.

Files: `forecast.md` (written before the runs, scored as they end), `run_h22re.sh`, `a/`, `b/` (the node_half and pilot outputs: the states, the pilot's json, jsonl and logs, `run_nh.out`, `run_pilot.out`).
