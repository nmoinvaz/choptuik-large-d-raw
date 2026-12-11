# AC78-sprite2: relativistic Hunter A and B self-similar fluid collapse (p = k rho), k = 1e-4 to 0.1, Evans-Coleman at k = 1/3, and their modes

Machine: Fly sprite (Linux x86-64, 8 cores, python-flint 0.9.0, mpmath, sympy, scipy), 2026-12-11 13:35 to 15:05 UTC,
code at main dc8bc520 with the new `solver/matter/fluid_css*.py`, merged into main afterwards. Numerical evidence.

- `ec/`: the Evans-Coleman solution at k = 1/3 (`ec_k13_za05_d20.json`, and `ec_k13_za03_d26.json` with another
  z_a), its modes (`kappa_EC_*.json`), and the branch continued in k (`cont/` up, `down/` to 0.05; `EC_branch_table.md`).
- `hA/`, `hB/`: Hunter A and B, one JSON per k in `A/` and `B/`; `hunterA_table.csv` and `hunterB_table.csv` are
  `fluid_css_tables.py` of them with the kappa tables (main's `solver/matter/data/fluid_css_hunter{A,B}.csv`); the
  mode tables `kappa_*.json` and counts `count_*.json`.
- `limit/`: the k -> 0 fits (`fluid_css_limit.py`), their planted controls and the local slopes.
- `newtonian/`: the Newtonian modes from `larson_penston/pert.py` for the comparison.
- `scan_ec/`, `scan_hA/`: the scans in the sonic parameter (`scan_ec/k0.8_wide.jsonl` is where the branch was lost).
- `controls_final/`: every control of `fluid_css_controls.sh`, the run quoted; `controls/`, `controls_run2_*`,
  `controls_run3_*` are earlier runs (run 2's script was edited while it ran and is not quoted).
- `fluid_css_check.log`, `fluid_css_mutations.log`: the symbolic check and its five mutations. `work/`: scratch scripts.
