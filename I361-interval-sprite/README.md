# I361-interval-sprite: route 3's tail bound on an interval of omega (#361)

Machine: Fly sprite, x86-64 Linux, python-flint 0.9.0 (FLINT 3.6.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
Code: solver/proof/route3_super_interval.py; note proof/route3_interval.md; table solver/proof/data/route3_interval.csv.

- `p/`: the pieces (P1 r = 3e-5, P2 r = 7.8e-4, Q2a to Q2c its halves, P3 to P6 wider ones): one json per step and piece, and their logs.
- `r0/`: the run at omega_0 alone, against the stored numbers. `fd/`: point runs for the finite differences. `base/`: the tables at omega_0.
- `encl.log`, `encl_mid.log`: the enclosure test and its control. `ctl_*.out`: the other controls. `gate_room.out`: the least gate for which (F) closes.
- `forecast.md`: written before the piece runs.

The pickled tables are not kept: `route3_super.py --crude_cache` and `--exact_fast` rebuild them (10 min).
