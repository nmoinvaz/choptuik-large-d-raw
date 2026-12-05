# I1178-dh170: update_delta.py runs and checks for wip/i1178-s6 (err_terms of the pinned, chain_fit and direct rows)

Machine: dh170 (Linux, Intel i7-7700, one BLAS thread), python 3.14 venv `choptuik-1169-bump-venv`, raw tree `raw-pinned` (a4f16c63 with the overlays of `hp/pinned_raw.sh` refreshed from raw origin/main 74e4260c5).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1178 (comments 7429406737 by t2b, 7429910043 mine). Date: 5 Dec 2026 (UTC).

| file | what |
|---|---|
| `s6/run1_75dc5ad4_stops_one-step_keyerror.log` | `update_delta.py` on wip/i1178-s6 75dc5ad4: stops at step 4, `KeyError: "'one-step' matches 0 registry lines"` |
| `s6/run2_probe_registry_line_only.log` | the same with the registry line added: `--verify` 2539 of 2539, `--mutate=frontier` dies on `KeyError: 'err_terms'`, `err_classes.py check` exit 1 (C11, three pinned rows) |
| `s6/run3_855f14b2_c11_fails.log` | on 855f14b2 (the two fixes, `s6/fixes_855f14b2.diff`): everything ok except `err_classes.py check` exit 1, C11 at pinned D 67.85, 68.05, 68.3 (err 1.1e-15, terms 1.0e-15; cut 1.040e-15 + pins 3.3e-17 = 1.073e-15) |
| `s6/run4_e4e10e81_update_delta.log` | on t2b's e4e10e81: 54 ok lines, no FAIL; `delta_all.csv` 2539 rows, 1210 changed (837 pinned, 343 chain_fit, 30 direct), the other tables unchanged |
| `s6/checks_b2c9a197.txt`, `s6/head_b2c9a197.txt` | `err_classes.py check`, `controls`, `selftest` and `check_numbers.py` with `--selftest` on the tables commit b2c9a197 (all exit 0), and that commit's stat |
| `s6split/update.log`, `s6split/start.txt` | `update_delta.py` on wip/i1178-s6-split 0d6bf025 (= main 0d6bf025 after the fast-forward): 55 ok, 0 FAIL, 4 skip, exit 0; no table rewritten (every table 0 new, 0 changed, 0 gone; `delta_all.csv` 462821 bytes, `delta_err_terms.csv` 233891 bytes); start and end time |
| `s6split/err_check.txt`, `err_controls.txt`, `err_selftest.txt`, `check_numbers.txt`, `check_numbers_selftest.txt` | `err_classes.py check`, `controls`, `selftest`, `check_numbers.py` (2463 of 2463) and `--selftest` (12 of 12 mutations) on 0d6bf025, all exit 0 |
