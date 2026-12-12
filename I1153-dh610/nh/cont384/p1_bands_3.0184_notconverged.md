# p1 bands at D 3.0184, M 384 (the step did not converge; read 2026-12-12 20:49 UTC)

`python3 p1_bands.py . <states>` from ~/Source/choptuik-1153-nh/hp. The first row is the last Newton iterate (|F| 6.60e-06, `D3.0184/run/nh_D3.0184_M384_fail.npz`),
the second the build's start state (|F| 4.68e-03, `D3.0184/c30184qs_D3.0184_M384.npz`), then the two converged states before it.

| state | M | max p1, k/M 0-0.5 | max p1, k/M 0.5-0.8 | max p1, k/M 0.8-0.9 | max p1, k/M 0.9-0.95 | max p1, k/M 0.95-1 | k of the largest at .8-.9 | k of the largest in .9-1 |
|---|---|---|---|---|---|---|---|---|
| nh_D3.0184_M384_fail.npz | 384 | 2.27e+02 | 1.51e+00 | 9.98e-01 | 1.48e+00 | 1.58e+00 | 345 | 373 |
| c30184qs_D3.0184_M384.npz (start) | 384 | 2.27e+02 | 1.51e+00 | 1.22e-01 | 3.25e-02 | 1.47e-02 | 309 | 347 |
| nh_D3.0193_M384.npz | 384 | 2.24e+02 | 1.34e+00 | 1.03e-01 | 2.71e-02 | 1.23e-02 | 309 | 347 |
| nh_D3.0202_M384.npz | 384 | 2.21e+02 | 1.20e+00 | 8.64e-02 | 2.27e-02 | 1.04e-02 | 309 | 347 |
