# I1153-dh610/nh/D3.0109375f: D 3.0109375 at M 320 from the three replanned seeds, h = 6.25e-5 (the frontier, 13 Dec 2026)

Machine dh610. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (t5's hc of 08:16 UTC 13 Dec).

D 3.010875 at h = 1.25e-4 stopped at call 1 (`../D3.010875f/`). This folder halves the step from Z1 = 3.0110, with the same three seeds as there, on the accepted main kernel (venv-main, b9064340b), 16 threads, alone. Scripts `../frontier/build_point_main.sh` and `../frontier/pilot_point_main.sh`; tag `nh3109375f`.

The D argument is the decimal string `3.0109375`. The driver stores `float(D)`, the double 3.01093749999999982, so the state files are named `D3.010937` (`lowD_dd.dname` prints 6 decimals of the double). The solve is at that double, as at every point of this walk.

| seed | D | file |
|---|---|---|
| Z1 | 3.0110 | `../D3.0110f/nh3110f_D3.0110_M320.npz` |
| Z2 | 3.01125 | `~/Source/scratch1153/seeds/nh31125f/nh31125f_D3.011250_M320.npz` (sha256 9bc2cb0d..., mm5 raw afff82a26) |
| Z3 | 3.0115 | `~/Source/scratch1153/seeds/nh3115f/nh3115f_D3.0115_M320.npz` (sha256 fac27e73..., mm5 raw 4ba79293d) |

## Result (13 Dec 2026, stopped by the gate at call 3)
Three Newton calls on venv-main (call 1 at 16 threads, calls 2 and 3 at 10 threads, alone): max|F| 1.880e-03 (start), 1.645e-03, 1.678e-03, 2.021e-03; line-search factors 0.125, 0.125, 0.25; max|dz| 0.615, 0.227, 0.362. The gate (|F| above 1e-3 after 3 calls, no cut of 3x) ended the run at 10:58:20 UTC, converged False, Delta 2.0793327372522064 at the last state. Step times t: 3451 s (16 threads), 2956 s and 2950 s (10 threads), against about 1880 s expected on venv-1153 at 10 threads. The residual-only A/B in `ab/` finds no kernel difference in the residual (`ab/README.md`). t5 holds the next point until mm5's weak-direction scan reports.
