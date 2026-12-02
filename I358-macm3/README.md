# I358-macm3: premise probes for the plan of #358, a CSS competitor above D = 14 tested by evolution

Machine: macbook-air-m3 (Apple M3, 8 cores, macOS 26.3), at most 3 processes at nice 10, 2026-12-02 20:42–21:01 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/358. Code: `solver/matter/ell_collapse.py` of choptuik-large-d
(blob 308b7136, relayed by `hc file write`, since this machine's git over SSH is locked). Python 3.14.3 in
`~/venv-i358` (numpy 2.5.4, numba 0.68.1, llvmlite 0.50.0). Files were relayed back by `hc exec` (tar, base64).

| file | what it is |
|---|---|
| probes/p358_evolve.py, `_v2`, `_v3`, `_v4` | raw I1152-mm5's `code/s1_evolve.py` with `--r0` and a scale proxy (the largest \|dχ(0)/dt\| per evolution); v1 scans A both ways down to 1e-6, v2 to 1e-12, v3 adds `--floor` and `--single`, v4 `--cfl` |
| probes/probe_m3.sh | D 14 and D 4 controls (dx 4e-4) and D 14 at 2e-4, full bisections; scans at D 20.043653 and 30.068824 |
| probes/probe_m3b.sh | scans at D 40.020065 and 60.001952 |
| probes/probe_floor.sh, probe_cfl.sh | status-2 runs again at step floors 1e-5 and 1e-7, and at cfl 0.15, 0.1, 0.05 (`fl_*`, `cfl_*`); `failed_start/` is a first start that found no `timeout` command |
| probes/probe_vac.sh, probe_vac2.sh, probe_vac3.sh | near-vacuum data, A = 1e-10 and 1e-6, at D 14 to 60 and dx 4e-4 to 1e-4 (`vac_*`) |
| probes/rule_r.py | rule R of the plan, printed for given runs |
| p358_summary.py, summary.log, summary_mutate_rule.log | the CSVs below from the probes; exit 0 (controls pass, must-fail controls fail); `--mutate=rule` exit 1 |
| vacuum.csv, floor_cfl.csv, scans.csv, controls.csv, predictions.csv | the numbers the plan quotes |

`p358_summary.py probes DELTA_ALL GAMMA_DD .` with `hp/data/delta_all.csv` and `hp/data/gamma_dd.jsonl` of main at
8d1ab79c.
