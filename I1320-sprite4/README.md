# I1320-sprite4: one exact-D reader for the Delta tables, with a source check (#1320)

Machine: a Fly sprite (x86-64 Linux, python-flint 0.9.0, mpmath 1.3.0), 2026-12-22 02:16-02:52 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1320
Code: hp/dd_parts.py (D_exact, D_mp, check) and the seven readers, main ad96b298.

- `REPORT.md`, `forecast.md`: every command with its exit code, and the scored forecast (a miss: the selftest needed two data files).
- `sites.csv`: every site that reads a row's D, what it does with it and whether it had to change.
- `controls.txt`: the check's eight controls. `selftest*.log`, `check_numbers_data.log`: check_numbers with and without the data files.
- `eeg/`, `algfit/`, `qf/`, `sing_*`, `dpc_old.csv`, `dpc_new.csv`: the outputs of the changed readers before and after.
