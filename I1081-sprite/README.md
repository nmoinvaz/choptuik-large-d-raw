# I1081-sprite: c1check runs at the fundamental and excited zeros of M = 3, h 1e-9 to 1e-13 (#1081)

Machine: Fly sprite choptuik-sprite2 (x86-64 Linux, Python 3.14.4), a Sonnet agent run by t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1081

- `logs/`: the c1check and scale_scan runs the proof notes cite (nov controls, centre radii r_c, margins).
- `scripts/`: the run and scan scripts. `REPORT.md`, `summary_table.md`: the first run's report.
- `b/`: the second run, which corrected the notes' claims (its REPORT.md lists every sentence changed and its evidence; `b/scripts/check_quoted.py` re-reads the 124 quoted numbers from `logs/`).
