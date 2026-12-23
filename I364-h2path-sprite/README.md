# I364-h2path-sprite: H2 at three harmonics along the spiral paths in ball arithmetic (logs and JSON of j1_h2_path_M3.py)

Machine: Fly sprite (x86-64 Linux, 8 cores), headless run for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

Code `solver/proof/j1_h2_path_M3.py` of branch `wip/i364-h2path` (python-flint 0.9.0, FLINT 3.6.0, arb at 192 bits); note
`proof/J1_h2_M3_cert.md`; table `solver/proof/data/j1_h2_path_M3.csv` (made by its `csv` command from the files here).

- `path_M3_A.json` to `path_M3_F.json` (+ `.log`): `j1_h2_path_M3.py path --M=3 --targets=LIST --json=FILE`, LIST = A 0.0030,0.0045,0.0060,0.0072;
  B 0.0033,0.0050,0.0066,0.0081; C 0.0036,0.0040,0.0055,0.00855; D 0.0034,0.0048,0.0062; E 0.0038,0.0052,0.0069; F 0.0042,0.0058,0.0076
  (defaults: --dh=0.005 --cellw=0.02). Run with nohup: their exit codes were not recorded; every row of every JSON has ok = true.
- `sampled_path_M3.json`, `sampled_path_M3b.json`: `j1_h2_M3.py path --M=3 --targets=... --json=FILE` (doubles; the same 21 targets).
- `conv_*.json`: `path --targets=0.00855` with `--dh=0.04|0.02|0.01 --cellw=0.02` and `--dh=0.04 --cellw=0.04|0.01` (exit codes in
  `exit_codes_conv.txt`); `tube1e-7_0.00855.json`: `--box=1e-7 --tubefac=578000`.
- `check_M3`, `check_M1`, `mut_{loopsign,fastsign,cell}_{M3,M1}`, `refuse_c003`, `bridge_M3`, `csv`, `b5_formulas_M3`: logs, and the commands with their
  exit codes in `exit_codes.txt` (made by one script that runs them in this order).
- `forecast.md`: the forecasts and their scores. `superseded/`: logs and JSON of earlier runs of earlier versions of the script, not quoted.
