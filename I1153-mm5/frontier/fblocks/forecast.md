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

## Scored (02:05 UTC, read by me from `plant6.out`, `noplant6.out`, `qstop.out`, `qstep.out`, `probe_stop.txt`)

Chain: started 01:25:41 (q's stop), run 3 ended 02:03:25, `fblocks chain done` 02:03:25.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| run 1 plant:6 exit | 0 (P 0.95) | 0 | hit |
| run 1 plant:6 largest block, max abs | 6 or 7, 1.07e-8 (1e-9 to 1e-7) | block 6, 1.072e-08 | hit |
| run 1 unplanted max abs F | 6.27e-29 (1e-29 to 2e-28) | 6.269e-29 | hit |
| run 1 noplant:6 exit | 1 (P 0.97) | 1 | hit |
| run 2 (q's stopped state): max abs F | 5e-2 (5e-3 to 2e-1) | 5.602e-03 | hit at the low edge; the state is the 5.60e-3 one of call 3, not the 6.49e-2 one I had in mind |
| run 2: block of the largest \|F\| is 6 or 7 | P 0.5 | 21 (the horizon block), node 6 3.2e-6, node 7 2.0e-6 | no |
| run 2: the tilted segment's end or the block after it | P 0.55 | no | no |
| run 2: its field is f0 or f1 | P 0.65 | f2 | no |
| run 2: top-band share of that block's largest field above 0.5 | P 0.4 | 0.532 | yes |
| run 3 (copy step at q's start): max abs dz | 2.3 (1.5 to 4) | 2.256 | hit (it reproduces q's call 1, 2.26) |
| run 3: dDelta | +1e-5 (-3e-5 to +5e-5) | +9.038e-06 | hit (q's call 1: +9.04e-6) |
| run 3: the unknowns' block of the largest \|dz\| is node 6 or 7 | P 0.45 | the centre unknowns, 2.256 (f0); node 6 is the largest node, 2.0e-2 (f2); node 7 8.8e-3; horizon 5.8e-2 (f1) | no |
| run 3: the top-band share there above 0.5 | P 0.4 | centre f0 0.974 | yes |
| run 3: the residual block and the step's block coincide | P 0.4 | residual: block 7 (node 7, x 0.02, tilted) 9.803e-3 f2, with blocks 6 to 13 all f2 above 4e-4; step: the centre unknowns | no |
| times: runs 1 and 2, each | 2.5 min (1 to 6) | 45 s and 23 s | miss, below the range (no Jacobian, 8 threads) |
| time: run 3 | 25 min (15 to 40) | 35.8 min (2150 s) | in the range, above the point |
| start of run 1 | about 01:26 (01:21 to 01:35) | 01:25:41 | hit |
| end of the chain | about 01:56 (01:42 to 02:15) | 02:03:25 | in the range |

Residual at the copy start (run 3), by block, all f2 from node 6: 3.7e-3 (node 6), 9.8e-3 (node 7), 4.6e-3 (8), 1.9e-3 (9), 9.9e-4 (10), then falling to 3.3e-5 (node 20); the horizon block is 2.2e-4. At q's 5.6e-3 state (run 2) the horizon block is 5.6e-3 and every other block is at most 3.9e-6.
The Newton step's largest parts: the centre unknowns 2.256 (top-band share of f0 0.974), nodes 4 to 20 by 2e-3 to 2e-2 (f2), the horizon unknowns 5.8e-2 (f1).
