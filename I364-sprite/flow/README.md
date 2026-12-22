# I364-sprite/flow: the exact-flow form of B5(1) at M = 1, 3 and 5, the flow bound's f, the closing ln n and the thresholds (#364)

Machine: Fly sprite (x86-64 Linux, 8 cores), Python 3.14 environment `~/venv` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy, scipy), run under
`nice -n 10`, 2026-12-22 15:29 to 17:30 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch: `wip/i364-flow` of the main repository; the script is `solver/proof/n0_flow.py` (with `n0_levers.py` unchanged), the write-up is
`proof/B3_scope.md` section 13, and the numbers are `solver/proof/data/n0_flow.csv`, `n0_flow_threshold_M3.csv` and `n0_flow_threshold_M5.csv`.

Nothing here is a bound or a certificate.

| File | What it holds |
|---|---|
| `forecast.md` | the forecast written 15:40 UTC before any M = 3 run, and its score |
| `flow_M1.json`, `flow_M1_cert.json` | `n0_flow.py run --M=1 --ustar=0.0081,0.02,0.04`; and `--cert` (B5(1)'s certified forcing and data) |
| `flow_M3_u<u*>.json`, `_b`, `_c` | `run --M=3`, one row each (every end point: x, x_data, theta, the actual); `_c` also holds the P and Phi data part `x_dataPF`; `_b` is a rerun |
| `flow_M3_u0.0125_half.json`, `flow_M3_u0.0275_half.json` | the same with the tolerance halved (`--rtol=5e-9 --frtol=5e-12`) |
| `flow_M5_u0.004.json`, `flow_M5_u0.0165.json` | `run --M=5` |
| `levers/lev_{r,inv}_f1.*`, `lev5_{r,inv}_f1.*` | `n0_levers.py levers --terms` at f = 1 (the a1 of each row), `lev_*_fflow`, `_fcert`: the same with --f1 set to the best row's flow f and to f x 1.89 |
| `threshold_M3.log`, `threshold_M5.log` | `n0_flow.py threshold` |
| `check_M1_{none,fastsign,noforce,transpose,qscale}.log`, `check_exit_codes_*.txt` | `check --M=1` and its four controls (exit 1 when caught) |
| `trial_M1_tenth.json`, `trial_M1_full.json` (`logs/`) | the arb trial: validated_int's Lohner steps with the 9 x 9 variational matrix over a tenth of the ray, and over the ray and the arc |
| `logs/` | the stdout of every run |

Inputs not made here: `inner_M{1,3,5}_u*.json` and `margin/margin_M*.json` of `I364-sprite/` (sections 10 and 11), `held/dref_M3.json` (section 12).

`review/`: the coordinator's reruns on choptuik-sprite3, 2026-12-22 (`run.sh`, `rc.txt`: exit codes and times; `M*.json`, the rows; `check.log`, `mut_*.log`).
`forward_M*.log`: `solver/proof/n0_flow_forward.py`, the second route to x (Mac, arm64); `fwd_check.py` and `fwd_M3_*.log`: its first version, on the sprite.
