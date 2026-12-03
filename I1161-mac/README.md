# I1161-mac: harmonic tables, moved/held flags and extrapolation tests for #1161

Machine: the Mac (helper t5d). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1161

- `harmonics_vs_D_k23.csv`, `harmonics_vs_D_k23.log`, `harmonics_vs_D_k23_limit.csv`: `hp/harmonics_vs_D.py --kmax=23` on the 22 ladder records' final states
  (`I1098-mac-a/ladder_records`). The k <= 17 value strings equal `hp/data/harmonics_vs_D.csv` in all 396 cases. k = 23 is zero in every state but D 300.
- `moved_flags.csv`: which far-point harmonics were moved by a Newton step and which are the patch's own values (`hp/moved_flags.py`).
