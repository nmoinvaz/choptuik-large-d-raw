# I1153-dh610/nh/D3.0109375f: D 3.0109375 at M 320 from the three replanned seeds, h = 6.25e-5 (the frontier, 13 Dec 2026)

Machine dh610. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (t5's hc of 08:16 UTC 13 Dec).

D 3.010875 at h = 1.25e-4 stopped at call 1 (`../D3.010875f/`). This folder halves the step from Z1 = 3.0110, with the same three seeds as there, on the accepted main kernel (venv-main, b9064340b), 16 threads, alone. Scripts `../frontier/build_point_main.sh` and `../frontier/pilot_point_main.sh`; tag `nh3109375f`.

The D argument is the decimal string `3.0109375`. The driver stores `float(D)`, the double 3.01093749999999982, so the state files are named `D3.010937` (`lowD_dd.dname` prints 6 decimals of the double). The solve is at that double, as at every point of this walk.

| seed | D | file |
|---|---|---|
| Z1 | 3.0110 | `../D3.0110f/nh3110f_D3.0110_M320.npz` |
| Z2 | 3.01125 | `~/Source/scratch1153/seeds/nh31125f/nh31125f_D3.011250_M320.npz` (sha256 9bc2cb0d..., mm5 raw afff82a26) |
| Z3 | 3.0115 | `~/Source/scratch1153/seeds/nh3115f/nh3115f_D3.0115_M320.npz` (sha256 fac27e73..., mm5 raw 4ba79293d) |
