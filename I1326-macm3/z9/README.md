# I1326-macm3/z9: the selection rule's second zero with nine harmonics

Machine: macbook-air-m3 (Apple M3). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

2026-12-23, `solver/proof/m7_wind.py tune` and `m7_zero_mp.py` on main's code (faf35ad5), python-flint 0.9.0, FLINT
3.6.0. Every run is nice 19, one thread.

- `forecast.md`: written before the runs, with what was added during them.
- `m7_repro/`: one M = 7 evaluation of the stored second zero at radius 0.10 (|g| 1.044e-20, as stored).
- `p9_start.txt`: the M = 9 start: A, w/w_inf of the M = 7 second zero and the harmonics with F9 = F7^2/F5.
- `tune/`: the M = 9 tunes. `tune_p1_r10` is at the M = 7 second zero, radius 0.10; `tune_p1_r11` (radius 0.11) was
  stopped after its first evaluation passed 45 minutes and has no json.
- `d5/`: the M = 7 tune at the M = 5 second zero, radius 0.10, and its r1 in hier.py's units.
- `jac/`: one M = 7 evaluation at the M = 7 second zero, with the outer Jacobian S = Dg_oo + Dg_oH C at full precision.
- `control/`: the coupling-flip control, stopped after its second iteration, where the harmonics had reached 13.
- `bin/`: the shell and Python helpers.

The (A, w) full step of a tune record is noise unless its inner step is about 1e-20: the raw outer Schur complement
is about 4e-26. r1 is accurate much earlier.
