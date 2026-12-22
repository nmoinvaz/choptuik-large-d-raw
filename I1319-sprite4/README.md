# I1319-sprite4: the maker of every tracked CSV, and the reruns that checked 14 of them (#1319)

Machine: a Fly sprite (x86-64 Linux, 8 cores), 2026-12-22 03:07-03:33 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1319
Code: check_csv_makers.py, data/csv_makers.csv and hp/nec_angle.py of choptuik-large-d.

- `REPORT.md`: every command with its exit code and decisive line, and which tables were not rerun.
- `tables.csv`: the 45 tables that no script named, each with its maker. `mk_tables.py` wrote it.
- `rerun/`: the tables made again from their inputs; each equals the committed one byte for byte.
- `run_nec.sh`: hp/nec_angle.py at five D with its four controls.
