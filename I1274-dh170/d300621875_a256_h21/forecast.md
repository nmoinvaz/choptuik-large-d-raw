# Forecast: gamma at D 3.00621875 (W150) on #1302's stretched grid at M' 256, 21 nodes, 4 threads (written 2026-12-22 19:06 UTC, before any check line was read)

Machine dh170, 4 threads, nice 10. Two jobs of another project share the cores when this is written (an `anneal` of `voynich-t845-gate` and a `t821_wrap.py` process, each about 99% CPU at nice 10). I leave them alone. If the zlib-ng session freezes `i1274s256`, I subtract the journal's interval.
Basis for the cost (measured runs, not step counts; the seed json's `steps_tilted` is 596 here against 470 at W114 and 708 at W66, and it predicted W114's cost wrongly):
- W66 M' 256, 22 nodes, free cores (`../d300884375_a256_h22`): checks 13, 12, 12 s; Newton 4,467 s (net) and 4,446 s; factor 24,689 s; iterations 142.3, 119.4, 96.7, 95.5 s; peak 2.002 GB.
- 21 nodes against 22 at M' 320: W114 Newton step 1 alone 8,682 s against W56's 9,412 s, 0.92. I apply 0.92 to W66's M' 256 numbers: Newton 4,110 s, factor 22,700 s, iterations 131, 110, 89, 88 s, peak 1.85 GB, all on free cores.
- Shared cores: W114's factor ran 1.7 times its free cost beside four voynich processes. Two processes now: I use 1.3 (range 1.0 to 1.7).
Start residual: the walk's own |F| is 6.500e-28 (seed json, match null). `rii.py` checks use `--match valley` and read 13 to 19 times that at W66 and W56 (22 nodes) and 1.0 times at W114 (21 nodes). Here 21 nodes, so I give 3 times (range 1 to 30).
lam: t5's sigma 9.6702, his prediction for M' 320 9.6702466 (9.6702365 to 9.6702566). I take it for M' 320 and shift it by my own forecast of the M' 256 minus M' 320 difference.
gamma(M' 256) minus gamma(M' 320), my own: t5's rows +1.5e-9 at D 3.00771875 (W102) and +3.2e-9 at D 3.00696875 (W126), W150 is 24 W on. A straight line through them gives +4.9e-9, a constant ratio +6.8e-9. I take +5.5e-9 (range 3e-9 to 1.2e-8); t5's forecast is +6e-9 (3e-9 to 1.5e-8).

| quantity | forecast | range | basis |
|---|---|---|---|
| check lines print ` M 256 map [1.94, 0.42]` and `chart designed` | yes, P 0.95 | | the order; the chain's guard stops otherwise |
| `stored` check max abs F | 2e-27 | 6e-28 to 2e-26 | 3 times the walk's 6.500e-28 |
| `plain` check max abs F | equal to stored | 1e-27 to 1e-22 | information only |
| `control` (`--mutate=chart --plan stored`) max abs F | 1.5e-4 | 1e-6 to 1e-2; must be above 1e-10 | 1.912e-4 at W66 M' 256, 1.254e-4 (dh370) at W56 |
| check seconds, each | 14 | 10 to 40 | 12 to 13 s at W66 |
| stop rule | go, P 0.95 | | stored is far under the 1e-14 bar |
| Newton max abs F after the step | 4e-28 | 1e-28 to 3e-26; P(at most 1e-25) 0.97 | 3.467e-28 at W114, 8.946e-28 at W66 |
| Newton dDelta | magnitude 4e-31 | 1e-33 to 1e-29 | -4.1e-31 at W66, -5.3e-31 at W114 |
| Newton seconds | 5,300 | 4,000 to 7,500 | 4,110 s free, times 1.3 |
| factor seconds | 29,500 | 22,000 to 40,000 | 22,700 s free, times 1.3 |
| pivots smallest / largest | 4e-5 / 5e2 | 1e-6 to 1e-3 / 1e2 to 5e3 | 4.62e-5 / 4.45e3 at W66, largest pivot 437 at W114 |
| lam (M' 256) | 9.6702461 | 9.6702365 to 9.6702566 | t5's M' 320 value less 5.5e-9 x 9.67^2 = 5.1e-7 |
| gamma = 1/lam (M' 256) | 0.103409985 | 0.1034099 to 0.1034101 | 1/9.6702461 |
| gamma(M' 256) minus gamma(M' 320) | +5.5e-9 | +3e-9 to +1.2e-8 | rows above |
| iterations to tol 1e-15 | 4 | 3 to 5 (more than 6: stop and report) | sigma about 4.7e-5 off lam, as at W66 (3.7e-5, 4 iterations) |
| seconds per iteration | 170, 143, 116, 115 | 90 to 260 | W66's, times 0.92 times 1.3 |
| max abs M(lam)x / max abs x | 5e-24 | 1e-27 to 1e-22 | 1.9e-27 at W66, 1.8e-23 at W114 |
| lam(after Newton) minus lam(before), magnitude | 1e-21 | 1e-25 to 1e-18 | 9e-24 at W66, 9.8e-20 at W114 |
| max resident set | 1.9 GB | 1.6 to 2.4 | 2.002 GB x 0.92 |
| total wall | 36,000 s (10 h) | 27,000 to 50,000 | 45 + Newton 5,300 + factor 29,500 + iterations 540 + final 115 + residual 40 + compare 110 |
| exit code | 0 | P 0.9 | |
| Newton gate | start + 5,400 s | start + 4,200 to 7,600 s | |
| end of the run | start + 36,000 s | start + 27,000 to 50,000 s | |

Pass: the control fires (above 1e-10), the stored check is at most 1e-14, the step ends at most 1e-25, the iterations reach 1e-15 within the 16-step cap. Stop and report at once: any stop rule, lam needing more than 6 iterations, |lam - sigma| above 0.01, the gate.

## Scored: the checks (read 19:08 UTC 22 Dec; rule decided 19:07:38 UTC: go; started 19:06:52 UTC without GO, per the order)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check lines print ` M 256 map [1.94, 0.42]` and `chart designed` | yes | yes, all three (`match 5`); the guard passed | hit |
| `stored` max abs F | 2e-27 (6e-28 to 2e-26) | 6.500e-28, equal to the walk's own | in range, at the low edge; point missed 3.1 times high |
| `plain` max abs F | equal to stored | 6.500e-28, equal | hit |
| `control` max abs F | 1.5e-4 (1e-6 to 1e-2) | 3.962e-04 | in range; point missed 2.6 times low |
| check seconds | 14 (10 to 40) | 15, 16, 15 | hit |
| stop rule | go | go | hit |

Input sha256 at the start equals t5's (2a14c57e...8b52). The main run started 19:07:38 UTC (units `i1274s256`, `i1274s256g`, `i1274s256j`). The Newton step is due about 20:35 UTC.

## Scored: the Newton gate (log times; read 20:50 UTC 22 Dec; gate.sh passed at 20:50:18 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton max abs F after the step | 4e-28 (1e-28 to 3e-26) | 3.629e-28 (from 6.500e-28); passes the 1e-25 bar | hit |
| Newton dDelta | magnitude 4e-31 (1e-33 to 1e-29) | -6.538e-32 | in range; point 6 times high |
| Newton seconds | 5,300 (4,000 to 7,500) | 6,140 | in range; the cores were shared (voynich and t821 units) |
| Newton gate time | start + 5,400 s (4,200 to 7,600) | start + 6,155 s | in range |

No freeze of `i1274s256` by the zlib-ng session since 19:07 UTC (the follower's `freeze_journal.log` holds only the two old W66 lines of 20 Dec that `journalctl -f` replays at its start). The factor is running.
