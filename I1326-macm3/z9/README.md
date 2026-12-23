# I1326-macm3/z9: the selection rule's second zero with nine harmonics

Machine: macbook-air-m3 (Apple M3). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

2026-12-23, `solver/proof/m7_wind.py tune`, `m7_zero_mp.py` and `bin/jac.py` on main's code (faf35ad5),
python-flint 0.9.0, FLINT 3.6.0. Every run is nice 19, one thread. A gamma run used about six cores beside them.

- `forecast.md`: written before the runs, with what was added during them and how each forecast scored.
- `m7_repro/`: one M = 7 evaluation of the stored second zero at radius 0.10 (|g| 1.044e-20, as stored).
- `p9_start.txt`: the M = 9 start: A, w/w_inf of the M = 7 second zero and the harmonics with F9 = F7^2/F5.
- `tune/`: the `m7_wind.py` tunes. `tune_p1_r10` is at the M = 7 second zero, radius 0.10; `tune_p1_r11` (radius
  0.11) was stopped after its first evaluation passed 45 minutes and has no json; `tune_p2_r10` at another point was
  stopped after two evaluations.
- `d5/`: the M = 7 tune at the M = 5 second zero, radius 0.10, its r1 in hier.py's units, and the M = 9 r1 at
  the M = 7 zero (`r1_d7_r10.txt`, from `jac9_z7d`).
- `jac/`: one evaluation per file, with the step, r1, the outer Jacobian S and C. `jac7_*` is M = 7 at its zero.
  `jac9_z7*` is M = 9 at the M = 7 zero (`z7_r09*` at radius 0.09, `z7c_h1` at num_rate 1.0, `z7c40` at num_tol
  1e-40), `z1*` at a chord step from it, `fd_A*`, `fd_w*` at offsets from it. `zs*` is at z*, the Newton point of
  `fdS.json`, `fd3_*` at offsets of 1e-8 from z*, `z2*` at a superseded point, `z3*` at the Newton point from z*, and
  `z4*` at the Newton point from `z3c`. `_r09` is radius 0.09, the rest 0.10.
- `zero9_r010.json`: the M = 9 zero (`bin/zero.py` on `jac9_z5b` and `jac9_z5`, both at the same point).
- `report_numbers.txt`: the distances to the ten-solve limit and |delta_7 / delta_5| (`bin/report_numbers.py`).
- `fdS.json`: S at M = 9 from differences of r1 at the M = 7 zero, and z* (`bin/fdS.py`). `fdS3.json`: the same
  from the differences at z*, which are tuned further; `fdS.json` differs from it by 2-6%.
- `control/`: the coupling-flip control. The harmonics reached 13 after its second iteration and no zero was found.
  `flip_r10_c` resumed it; the third evaluation ran 67 minutes without finishing and was stopped.
- `r09/`: a radius-0.09 `m7_wind.py` tune at the M = 7 zero, stopped before r1 converged.
- `bin/`: the shell and Python helpers.

## Reading a record

The harmonics of a record are tuned only after Newton has converged, one record per step (`bin/nextp.py`).

- **r1** is converged when the next step's record reproduces it. It does so to all 10 printed digits at `z7c`/`z7d`,
  `z7_r09`/`z7_r09_2` and `zs6`/`zs7`, where the inner residual g_max is 1e-21 or less. At g_max 1e-14 to 1e-19 it
  is off by up to 100% (`zs4`, `zs5`), and before that by orders of magnitude (`zs`).
- **S from one record is not reliable.** `z7c` and `z7d` share r1 and C (to 1e-7) and have different S; `zs7` is
  tuned and one of its entries is 34% off. Use differences of r1 (`fdS3.json`).
- num_rate 1.0 and num_tol 1e-40 give the same r1, S and step as the defaults, to every printed digit.
