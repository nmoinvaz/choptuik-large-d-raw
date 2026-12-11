# AC24-sprite4: eps_n of two embedded-soliton systems (BGP and the chi(2) normal form), the inner Stokes constants, and the accumulation fits

Machine: Fly sprite (headless agent for t5), 2026-12-11. Repository code at main 50035c70 plus `solver/harmony/stokes/embedded_eps_n.py` and `fit_eps_laws.py` (new), merged into main afterwards; main's `solver/harmony/stokes/data/embedded_eps_n.csv` is `embedded_eps_n.py csv` on `bgp/bgp_g-1_18_n1-39.json`, `bgp/bgp_g-1_12_n1-24.json`, `normal/normal_k2-90.json` and `normal/normal_k91-145.json`.

| path | holds |
|---|---|
| eps_n.csv | every eps_n (60 printed digits; the digits_agree column says how many agree between the two runs) and the prefactor rows |
| prefactors.csv, make_csv.py | the prefactor rows and the script that merges the root files into eps_n.csv |
| check_inner.py, c1_*.log, run_inner/ | the Lambda and mu check against notes/HARMONY.md and its mutations |
| inner_constants.json | kdv5_inner.py's output (N = 1000 values) |
| bgp/ | BGP's equation: scans, two-run roots (gamma = -1/18, n = 1..39; gamma = -1/12, n = 1..24), the first two passes that lost digits, the controls, fits, the scipy cross-check |
| normal/ | the chi(2) normal form: scan (scan_normal*.json), two-run roots k = 2..145, controls, scipy cross-check, exploratory fit scripts |
| final/ | the final rerun of the BGP production with the final code, with its exit code |
| crosscheck_scipy.py | independent float64 integrator check |
| check_numbers_full.log, check_numbers_selftest.log | check_numbers.py after the notes/HARMONY.md edit |
| t*.py, explore_fit.py | scratch scripts from the pilots |
| code_snapshot/ | copies of embedded_eps_n.py and fit_eps_laws.py as left in the worktree, and the patch of notes/HARMONY.md (the worktree is uncommitted) |
| embedded_eps_n.py.before_cleanup | the module before the dead code was removed (same results) |
| quick_checks.log, run_quick_checks.sh | the quick checks rerun with exit codes |
| fit_audit_*.log | solver/proof/fit_audit.py on the two fit scripts: empty, no raw numpy fits |

A third-party PDF fetched while reading the literature was moved to ~/outac24_aside (not part of the results).
