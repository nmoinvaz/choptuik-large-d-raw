# AC30-sprite2: a scan of the sonic point for other self-similar collapse solutions analytic through it (Euler-Poisson, gamma = 1 and 1.25)

Machine: Fly sprite (Linux x86-64, python-flint, mpmath, scipy), 2026-12-11 10:39 to 12:55 UTC, code at main 50035c70 with
`solver/harmony/larson_penston/sonic_scan.py` and its three control scripts (new), merged into main afterwards.

- `raw/`: every scan, refinement, depth and resonance run as jsonl with its log, by stage (`s1d` the gamma = 1 grid,
  `s1e`, `s1g`, `c1` its refinements, `r1d` the resonances, `g125`/`rg125` gamma = 1.25, `p1`, `p2`, `rp1`, `rp2` the
  planted pressure coefficients, `m1`-`m3` the mutations), and the drivers (`stage.sh`, `run_controls.sh`, `deepJ.sh`,
  `deepK.sh`, `build_csv.py`, `make_summary.py`, `make_solutions_csv.py`). `s1`, `s1b`, `s1c`, `s1e`/`s1f` (partly),
  `r1`, `r1b`, `r1c` are superseded versions (a flawed defect, signs of capped points, unanchored labels), kept, not
  results; the CSVs' `file` columns name the runs used.
- `sonic_scan_*.csv`: points, roots, depth minima, resonances, solutions, controls, the offline grid and breakdown-sign
  controls, and the float64 cross-check. `controls_final.log` is the last run of every control (`raw/run_controls.sh`).
- `work/`: pilots.

Main's `solver/harmony/larson_penston/data/sonic_solutions.csv` is `sonic_scan.py solutions raw --csv ...` on this
folder, the same rows as `sonic_scan_solutions.csv`.
