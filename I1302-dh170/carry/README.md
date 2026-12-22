# I1302-dh170/carry: one Jacobian of the low-D walk used at the points below it

Machine dh170 (Fedora 45, i7-7700, 4 cores). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written before the run. Code: branch `wip/i1302-carry` at e5c06e1e, `hp/i1302/lu_carry.py` (selftest passes, its controls
sign, wrongD and jvp each exit 1); kernel `~/Source/venv-m937`. States: stage 5's walk (raw f8121ea36), k 199 to 208.

    python3 i1302/lu_carry.py --walk WALK --base 205 --targets 204,203,201,199 --out carry.csv --threads 4

The f64 LU is formed once, at W144 (k 205). W145, W146, W148 and W150 are then solved from the walk's own parabola starts
with that LU alone, by three methods. Pass, per point and method: max |F| < 1e-26 and |Δ − the walk's Δ| ≤ 1e-20.

## Forecasts (2026-12-22 14:00 UTC, before the run)

| quantity | forecast | range |
|---|---|---|
| Jacobian at 4 threads | 8700 s | 8000 to 14000 s |
| residual, product | 25 s, 60 s | 10 to 60 s, 30 to 180 s |
| chord at distance 1 | mean cut 0.1 a step | 0.01 to 1 (above 0.7 it fails) |
| broyden at distance 1 | passes in 20 steps | 10 to 35 |
| broyden at distance 6 | fails | |
| nk at distance 6 | passes, 60 products in all | 30 to 150 |

Rule for the next stage, set now: the walk changes to reused factors only if one method passes at distance 4 or more.

## Result (stopped by the coordinator, 2026-12-22 19:04 UTC)

Reused factors do not save time, even at the nearest point, so the walk keeps forming a new Jacobian. Only W145 (k 204, distance 1) was
tried. The run was stopped there because the answer no longer depended on the rest: the distances 2, 4 and 6 were not run.

| quantity | forecast | measured |
|---|---|---|
| Jacobian and LU at 4 threads | 8700 s | 9628 s |
| residual, product | 25 s, 60 s | 14.4 s; 34.6 s alone, about 63 s inside nk (GCR's own work included) |
| chord at distance 1 | mean cut 0.1 a step | 0.42, stalls at max F 1.3e-6 after 3 steps: fails |
| broyden at distance 1 | passes in 20 steps | mean cut 1.03, stalls at 1.2e-6 after 12: fails |
| nk | passes at distance 6 with 60 products in all | at distance 1: 3 steps, 120 products, 7538 s, max F 1.93e-5 to 3.07e-17 |

nk cuts max F by about 10^4 a step (40 products, GCR at its cap each time). It would need at least 3 more steps to reach 1e-26, about 15,000 s in all
against 9628 s for a new Jacobian. The steps between the products' residual histories are in `run.log`.
