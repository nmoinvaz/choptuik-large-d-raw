# I366-hj: probe of (H-J) below ln n0 = 73.89 by Lemma LC at a fixed outer radius (#366)

Machine: a Fly sprite (x86-64 Linux), one process at a time under nice -n 10, 2026-12-21 22:17-22:45 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366
Code: solver/proof/hj_probe.py of choptuik-large-d; the note is proof/HJ_scope.md. The runs were made before hj_probe.py
took exp and cos from la.py; `segment` and `check` print the same after that change.

- `REPORT.md`: every command with its exit code and decisive line, the scored forecast and what was not done.
- `forecast.md`: the forecast written before the runs. `patches/`: the commits as made.
- `route2_L*.log`, `route2_L*.out`, `*_lip.json`: Lemma LC in full mode and Lemma J at each ln n0.
- `inv/`: the control at 73.89, equal to the stored record apart from the time.
- `check*.out`: hj_probe.py's checks and their four mutations.
