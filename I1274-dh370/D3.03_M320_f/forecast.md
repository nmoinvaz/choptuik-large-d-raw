# Forecast, written 2026-12-13 14:2x UTC before the pilot starts (dh370, 6 threads, nice 10)

Basis: mm5's forecast (I1274-mm5/desk/forecast_D3.03_M320_f.md: call 1 cut 1e3, 35% converge within 4 calls, call 1 80 min at 8 threads on a Mac),
dh610's p5yr call 1 at 10 threads (5807 s, Jacobian 5445 s), my D 3.024 M 320 Newton step 3298 s at 6 threads on a tilted state (one Jacobian, same machine).

| quantity | forecast | range |
|---|---|---|
| start check: steps 3226 -> 6344, 2103 -> 4922, state 0 |F| 1.12e-8 | reproduces | any difference stops the job |
| call 1 wall time | 110 min | 70 - 220 min |
| call 1 cut of max|F| | 1e3 | 1e1 - 1e6 |
| max|F| after call 2 | 1e-14 | 1e-18 - 1e-11 |
| converged (|F| < 1e-26 or the floor rule below 1e-20) within 4 calls | 35% | |
| Delta move from p5y's | 1e-14 | 1e-15 - 1e-13 |
| peak RSS | 3 GB | 2 - 5 GB |
| if it converges: rii (factor + Newton step + steps) | 6 h | 3.5 - 10 h |
| if it converges: lam within 0.5 of 7.01982603124736 | yes | |
