# I361-sprite/late: the rest part of route 3's tuned increments, in four units (#361)

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-22 06:34 to 07:18 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361.
The note is notes/P6_route3.md section 10.11, the script `solver/proof/route3_late.py`.

- `tables_K13_J800.json`, `tables_K11_J800.json`: the tables x, s, g and the exact increments (`--dump`), which `--check` and `--verdict` read.
- `forecast.md`: written before any table was read, scored at its end.
- `log_check*.log`, `log_verdict*.log`, `log_lemmas*.log`, `log_planted*.log`: the final runs, the suffix naming the control (each exits 1).
- `check_*.log`, `verdict_*.log`, `lemmas.log`: earlier runs of the same modes. `exit_codes.txt`: every command's exit code.
- `dump_tables.py`, `explore.py`, `run_all.sh`: the drivers.
