# I1326-macm3/z9: the selection rule's second zero with nine harmonics

Machine: macbook-air-m3 (Apple M3). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

2026-12-23, `solver/proof/m7_wind.py tune --M=9` and `m7_zero_mp.py` on main's code (faf35ad5), python-flint 0.9.0, FLINT
3.6.0. Every run is nice 19, one thread.

- `forecast.md`: written before the runs.
- `m7_repro/`: one M = 7 evaluation of the stored second zero at radius 0.10 (|g| 1.044e-20, as stored).
- `p9_start.txt`: the M = 9 start: A, w/w_inf of the M = 7 second zero and the harmonics with F9 = F7^2/F5.
- `bin/`: the shell and Python helpers.
