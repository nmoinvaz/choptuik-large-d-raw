# I361-modes: the all-harmonics certificates at D = infinity and at single D, and the count of growing modes

- Machines: macbook-air-m3 and macmini-m5-pro (count, `final/`), macmini-m5-pro (`infinity/`), dh170 (`single_D/`)
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
- Programs: `solver/inner_conv/` of the repository. Commits are named below; the hashes are in the logs.

| folder | holds | note |
|---|---|---|
| `center/` | `inf130.json`, the center of the count (130 powers, 71 harmonics, SHA-256 b8c874d4107d...), and the run that gives its ball | proof/A_all_modes.md |
| `final/` | the count with mode_cert.py at cb468e0f4: records (`.jsonl`) and logs of each stretch, and the hashes on both machines | proof/A_all_modes.md 5 |
| `infinity/` | the runs of nk_cert.py at D = infinity (e9c057fd1) with START.npz and CENTER.json, `rc` the exit codes | proof/A_all.md 5 |
| `single_D/` | the runs of nk_point.py at 1b21213ef, D = 200 to 100000 and infinity, `in/` their starts, `e.rc` the exit codes | proof/A_all.md 6 |

`final/`: right, top1 to top3 and left1 to left3 are the contour (42 pieces, 3.000000 +- 2.3e-03). midR and midT close the smaller contour at 1.5.
oke1 to oke3 are the loop about 1, halfe1 to halfe3 the same with `--mutate=half`, invL.log is `--mutate=inverse`, which ends in an assertion.

    python3 mode_cert.py join final/right.jsonl final/top1.jsonl final/top2.jsonl final/top3.jsonl final/left1.jsonl final/left2.jsonl final/left3.jsonl --corners=73,3.82213590495805,-0.1 --want=3

`single_D/in/v_inf.json` starts inf.log; inf130.log starts from `center/inf130.json`.
