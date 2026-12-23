# Forecast (written 2026-12-22 before the first full run of b5_flow_check.py)

- b5_flow_check.py at u* = 0.00850084, same 37 panels, GL10 collocation, no halving first.
- chain (panel recursion, |T| of exact panel transitions): 8500 to 9579 (the record is 9579.6 with interval inflation; I expect the record to be 0-12% above).
- fine (single abs at the end): 4800 to 5400 (n0_flow double: 5003.5).
- run time: 3 to 12 minutes without halving; twice that with it.
- The C-row forcing differs from the record's by my reconstruction of the Csum pad: expect +-3% on chain.

## Score of the first b5_flow_check run (2026-12-22 ~22:00 UTC)
- forecast chain 8500-9579, got 8338 (the record is 1.149x); fine forecast 4800-5400, got 5525 (n0_flow 5003.5). Run time 70 s, not 3-12 min (forecast too slow).
- next: rerun b5_flow.py (read-only, no --json/--csv) at its recorded command and with --node=0.1 --nodearc=0.002 to see whether the quadrature's interval envelope explains 1.149. Forecast: 9579.66 reproduced; finer nodes give 8400-8900. Time 5-8 min each.

## Score of the later runs (2026-12-22 22:30 UTC)
- b5_flow.py rerun at the recorded command: forecast 9579.66, got 9579.66 (110 s, forecast 5-8 min: too slow; this machine is faster than the record's 293 s).
- b5_flow.py with --node=0.1 --nodearc=0.002: forecast 8400-8900, got 8568.5 (468 s, inside the forecast time).
- b5_flow_check.py final: chain 8338.4, fine 5525.6 (u* 0.00850084), 166 s with halving; forecast time 3-12 min for one run: too slow by 2x, the bound on the sum was inside the forecast for 'fine' (4800-5400 missed by 2.3%) and below the forecast for chain (8500-9579 missed by 2%).
