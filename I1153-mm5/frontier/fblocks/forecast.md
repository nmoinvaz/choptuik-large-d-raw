# Forecast, written before the runs (2026-12-14, 00:58 UTC)

Basis: t5's forecast (residual of run 2 in blocks 6 or 7, field f0 or f1; max|dz| of run 3 in node 6 or 7, top share above 0.5) and his
laptop result for run 1 (largest block 6, 1.07e-8; the control 1.73e-29, exit 1). The pilot's own logs: 2431 tilted steps, margin 5.6e-4,
smallest pivot 2e-5, steps of max|dz| 2 to 13 leaving |F| at 3e-2 to 1e-1. Nothing here is measured per block yet.

| quantity | forecast | range |
|---|---|---|
| run 1 plant:6: exit code | 0 | P 0.95 |
| run 1 plant:6: largest block, max abs | 6 or 7, 1.07e-8 | 1e-9 to 1e-7 |
| run 1 unplanted max abs F (first line) | 6.27e-29 | 1e-29 to 2e-28 |
| run 1 noplant:6: exit code | 1 | P 0.97 |
| run 1 noplant:6: max abs | 6.27e-29 | 1e-29 to 2e-28 |
| run 2 (q's stopped state): max abs F | 5e-2 | 5e-3 to 2e-1 |
| run 2: block of the largest |F| is 6 or 7 | P 0.5 | |
| run 2: block of the largest |F| is the tilted segment's end or the block after it | P 0.55 | |
| run 2: its field is f0 or f1 | P 0.65 | |
| run 2: the top-band share of that block's largest field above 0.5 | P 0.4 | |
| run 3 (copy step at q's start): max abs dz | 2.3 | 1.5 to 4 |
| run 3: dDelta | +1e-5 | -3e-5 to +5e-5 |
| run 3: the unknowns' block of the largest |dz| is node 6 or 7 | P 0.45 | |
| run 3: the top-band share there above 0.5 | P 0.4 | |
| run 3: the residual block and the step's block coincide (same node, or a node and the block after it) | P 0.4 | |
| times: runs 1 and 2, each | 2.5 min (1 to 6) | beside the gamma job on 10 threads |
| time: run 3 | 25 min (15 to 40) | one f64 Jacobian, 8 threads beside the gamma job |
| start of run 1 | about 01:26 (01:21 to 01:35) | q's gate stop, then my chain |
| end of the chain | about 01:56 (01:42 to 02:15) | |

Basis of run 3's max abs dz: the pilot's call 1 of q, max|dz| 2.26 at lam 1 from this start; the f64 Jacobian here is the pilot's own
(`--jac` unset), so the step should reproduce it to its rounding.
