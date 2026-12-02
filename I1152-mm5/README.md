# I1152-mm5: stage 1 of #1152, bisections in D 3.02–3.1 that read the echo period below the sonic closing

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 18 cores, macOS), at most 4 processes at nice 10, beside D 50000's far
point. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1152. The plan, pass criteria and predictions are
notes/LOW_D_BELOW.md §4.2–4.3 of choptuik-large-d (branch `wip/i1152-below`, e3cfafaa). Code: main at 90ed6340
(`solver/matter/ell_collapse.py`, blob 308b7136, last changed in 84e6b2c9). Python 3.14.10 in `~/venv-i1152` (numpy
2.5.4, numba 0.68.1, llvmlite 0.50.0).

| file | what it is |
|---|---|
| code/s1_evolve.py | one bisection and its reading: `I1152-mac/probes/p2_evolve_l0.py` with `--dx`, `--width` and the stop rule `--cap` added |
| code/s1_verdict.py | the 14 jobs (`jobs`), the criteria of §4.2 in order and the predictions of §4.3; `selftest` (7 planted cases, exit 0, `code/selftest.log`), `--mutate=bar` (bar 0.4: the must-fail control passes, exit 1, `code/selftest_mutate_bar.log`) |
| code/pilot.sh, pilot/ | the pilot, 2026-12-02 20:23–20:25 UTC: one evolution at D 3.02, dx 1e-4 takes 56–64 s; brackets at D 3.02 exist at both widths |
| code/stage1.sh | the run: 14 jobs by `xargs -P 4`, longest first, then the verdict |
| runs/ | per job: `<job>.log`, `_bisect.jsonl` (every evolution), `_result.json`, `_central_sub.npy` (t, χ(0), max μ of the last subcritical run); `jobs.txt`, `stage1.log` |
| stage1_readings.csv, stage1_triples.csv, stage1_verdict.csv, stage1_verdict.log | the readings, every triple of central extrema, and the verdict |

Launched with `hc run --on macmini-m5-pro --bg --no-parent --name i1152-stage1 zsh -lc 'exec caffeinate -i bash
$HOME/Source/raw-i1152/I1152-mm5/code/stage1.sh > $HOME/Source/raw-i1152/I1152-mm5/runs/stage1.log 2>&1'`.

Ran 2026-12-02 20:26:48–21:19:49 UTC; every job exit 0, none capped (`runs/stage1.log`). The `host` field of the
results reads `mac.lan`, mm5's local host name. Verdict (`stage1_verdict.log`, `stage1_verdict.csv`): **not decisive**.
Criterion 1 fails at dx 4e-4, where three control readings miss the true Δ by more than 0.04 (D 3.1 width 1 +0.104,
D 3.05 width 0.5 +0.958, D 3.1 width 0.5 +0.051). The must-fail control fails at every dx, as it must. At dx 2e-4 and
1e-4 the controls pass (−0.014 to −0.024), and the D 3.02 runs have two valid triples, so no reading.
