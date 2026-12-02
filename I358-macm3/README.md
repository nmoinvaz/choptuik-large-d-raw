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

## Stage 2 (`stage2/`): the bisections of the approved plan, and the verdict

Machine: macbook-air-m3, at most 4 processes at nice 10, 2026-12-02 21:36–22:40 UTC (`stage2/stage2.log`). The plan is
#358 comment 7359183518 with t5's amendment (the planted bar of 1e-3 reported, the resolution bar 0.05 deciding), posted
before any reading. Files were relayed back by `hc file read` and `hc exec cat`, every one checked by its sha256.

| path | what it is |
|---|---|
| `stage2/code/stage2.sh` | the run: vacuum guards, then the 18 bisections with their caps |
| `stage2/code/p358_verdict.py` | the verdict (sha256 0bbc97c7, as amended); `selftest_amended.log` and `selftest_amended_mutate_rule.log` are its planted checks and their control, `selftest.log` and `selftest_mutate_rule.log` those of the first version (db6f0a1a) |
| `stage2/code/failed_runs.py` | the table of the bisections that stopped on a failed evolution |
| `stage2/runs/` | per job: `*_bisect.jsonl` (every run), `*.log`, `*_result.json` and `*_central_sub.npy` (χ(0, t) of the last run below A*) where the bisection ended; `g_*` the vacuum guards; `guard_jobs.txt`, `guards.txt`, `jobs.txt` |
| `stage2/verdict/` | `p358_verdict.py runs data/delta_all.csv data/gamma_dd.jsonl heldout verdict` (exit 0): `verdict.log`, `s2_guards.csv`, `s2_jobs.csv`, `s2_heldout.csv`, `s2_verdict.csv`; `failed_runs.py runs verdict/s2_failed_runs.csv` (exit 0, `failed_runs.log`) and its control (`failed_runs_control.log`, the failed run removed, exit 1) |

Inputs not copied: `data/delta_all.csv` and `data/gamma_dd.jsonl` are main's `hp/data/` files (sha256 82a07021 and
7f905cfd; delta_all last changed at 42681fc2); `heldout/` holds #1152 stage 1's χ(0) fields (raw `I1152-mm5/`).

**Verdict: stop by criterion 2.** The control D 14, dx 4e-4, width 0.5 misses rule G: its γ fit is 0.3976 against the
table's 0.465635, −0.0680 against the bar 0.06. Criteria 3 and 4 were not evaluated, so the tests at D 16.76,
18.175192 and 20.043653 are not judged. Four test bisections stopped on an evolution of status −1 inside their bracket
(exit 4; `s2_failed_runs.csv`), so D 16.76 would have read "incomplete" in any case.

Notes:
- `stage2.sh` started at 21:36:21 with the first version of `p358_verdict.py` (db6f0a1a, in `stage2.log`), which wrote
  `guard_jobs.txt` and `guards.txt`. The amended version reached the machine at 21:37:53. Run again with the amended
  version, both files are the same bytes (cmp), and the verdict ran with it.
- The planted checks as planned (bar 1e-3) fail: 27 of 90 pass, the largest DSS error 3.60e-2 over the 71 DSS signals
  with a reading, one window miss (D 4, dx 4e-4, phase 1.4). At the resolution bar 0.05, 90 of 90 pass
  (`selftest_amended.log`; its control fails, 15 of 90). The cause: χ(0) is stored every 0.3 dx, so rule R places an
  extremum to one sample.
