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

## stage1b/: stage 1b, rule R and tuning to the floating-point limit

Terms posted on #1152 before the runs (comment 7359403732), code committed first (18209d6d). Same machine, venv and
`ell_collapse.py` (sha256 4f4b876b).

| file | what it is |
|---|---|
| code/s1b_evolve.py | `s1_evolve.py` with `--tol=0` (bisect to the floating-point limit) and rule R, fixed on #358's runs (raw `I358-macm3/p358_summary.py`) |
| code/s1b_verdict.py | the 15 jobs (`jobs`, the first 4 are phase 1), the pilot's term (`pilot`), the criteria in the posted order; `selftest` (planted DSS at Δ 2.2033, 2.4849, 3.4454, planted CSS, 8 planted verdicts; exit 0, `code/selftest.log`), `--mutate=rule` (rule R's 0.01 bound set to 0.1; exit 1, `code/selftest_mutate_rule.log`) |
| code/stage1b.sh | phase 1 (D 3.02, 3.03, 3.05, 3.1 at dx 2e-4, width 0.75), the pilot gate, phase 2 only if the gate passes, the verdict |
| code/phase1_table.py | every valid triple of phase 1 with T* − t_c and rule R's action on it; the must-fail control (`phase1_table.log`, exit 0) |
| runs/ | per job: `.log`, `_bisect.jsonl`, `_result.json`, `_central_sub.npy`; `jobs.txt` |
| stage1b.log, pilot_gate.log | the driver's log; the gate (exit 1) |
| stage1b_readings.csv, stage1b_verdict.csv, stage1b_verdict.log | the verdict script's output: "incomplete: jobs missing", since phase 2 did not run |
| stage1b_phase1.csv, stage1b_phase1_triples.csv | phase 1's readings, the must-fail control and every triple |

Launched with `hc run --on macmini-m5-pro --bg --no-parent -- bash -lc 'caffeinate -i bash
$HOME/Source/raw-i1152/I1152-mm5/stage1b/code/stage1b.sh > $HOME/Source/raw-i1152/I1152-mm5/stage1b/stage1b.log 2>&1'`.

Ran 2026-12-02 21:31:42–21:46:11 UTC; the four jobs exit 0, none capped, brackets 1.45–2.04e-16. **Not decisive: the
pilot misses the triple term.** At D 3.02 the last subcritical run has 4 extrema and 2 valid triples, both at the first
implosion (t_c 3.651 and 3.653); the first has Δ 9.02 and T* − t_c 0.56 dx, so rule R stops at once (0 valid triples
before the stop). D 3.03 stops the same way (Δ 9.51, 0.33 dx); its later triples, at t_c 3.780–3.799, come after the
stop and are not read. The control at D 3.05 reads 2.5521, +0.0672 off the table (outside the band 0.04); D 3.1 reads
2.7567, −0.0166 (inside). The must-fail control fails, as it must (0.2718 against 0.04). Phase 2 was not run.
