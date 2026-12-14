# Forecast, written 2026-12-14 08:03 UTC before R2 starts

mm5's calls of these two states on 8 threads of an M5 Pro took 28 to 37 min each (R2: 2128 s, 2103 s; R1: 2218 s, 1653 s).
dh170 is an i7-7700, about 2.5x slower per core by my reading of earlier M 320 and M 384 calls, and R2 runs on 4 threads beside
task 1274 job 2 (8 threads on 8 hardware threads), about 2x again.

| Quantity | Forecast (range) |
|---|---|
| R2 call 1 | 10500 s (7000-16000) |
| R2 call 2 | 10500 s (7000-16000) |
| R2 result | converged true at call 2: |F| about 1e-23 after call 1, floor at call 2; Delta within 1e-10 of 2.0803002094870903 |
| R1 call 1 (after job 2 ends, 4 threads, beside R2) | 8000 s (5500-12000) |
| R1 result | converged true at call 2 or 3 (|F| 8.7e-14 -> about 1e-20 -> floor) |
| Peak memory per run | 5 GB (3-8) |

## R2 scored (2026-12-14 14:52 UTC)

| Quantity | Forecast (range) | Result |
|---|---|---|
| Calls to converged | 2 | 1 (state 1 \|F\| 1.22e-27, below tol 1e-26) |
| Call time | 10500 s (7000-16000) | 24493 s (state 1 at 14:49:37; c and a build shared the cores) |
| Peak RSS | 5 GB (3-8) | 1.44 GB |
| Delta | within 1e-10 of input | 2.0803002094870903129855... (input 2.0803002094870903...; moved by about 1e-16) |
