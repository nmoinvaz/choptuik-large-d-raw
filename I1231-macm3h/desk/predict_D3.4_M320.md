# Forecast: D 3.4, M 256 -> 320, tag lift1231s, written 2026-12-11 19:06 UTC (before the run)
Order: t5, 2026-12-11 (recipe of r4A). Start inputs/lift1231_D3.4000_M256.npz (raw I1231-macm3/states, table err 1.6e-16), resampled to M 320, 16 nodes [0.000313, 0.005 ... 0.9, 0.95], ks 600, two passes. Cap 3 h.
Probe of the resampled start (desk/block_content_D3.4_M320_r4_start_kc{100,200}.txt): |F| 1.28e-11, largest block 1 (1.3e-11), block 0 3.5e-13; tail_c 8.1e-102 at kc 100 and 7.9e-203 at kc 200. Rule tail_c <= 1e-30: kc 100.
Forecasts (precedent r4A: start 5.6e-11, call 1 666 s -> 8.5e-22, row at 2079 s wall, 2.7 GB):
- Pilot (call 1: lam >= 1/2, |F| down 100x) passes: 92%. lam 1 in call 1: 85%.
- |F| after call 1: 1e-21 (1e-23 .. 1e-17).
- Pass 1 ends in 2 calls; pass 2 one call (no step): 65%.
- Row |F| 5e-29 (1e-29 .. 1e-25); at most 1e-25: 92%.
- Call 1 time 650 s (550..900). Row at about 35 min after launch (30..60 min). Peak RSS 2.7 GB (2.4..3.2).
- Pivot min 5e-7 (1e-7..1e-5); above 1e-9: 97%.
- Delta(320) - Delta(256) = -1e-21 in size (1e-24 .. 1e-18), sign not forecast. D 3.35 went from 7.9e-16 to 5.2e-21 with table err 7.9e-16; the 1.6e-16 here is smaller, so the M 256 state should already be converged to 1e-21 or better.
## Pilot result (call 1, 19:06 start, call 1 done by 19:16 UTC; reported late at 19:36 UTC, my watcher's pattern missed the log line)
Call 1: lam 1, |F| 1.28e-11 -> 5.71e-23 (2.2e11 x), |dz| 5.79e-09, dDelta -6.2e-17, piv 1.8e-4..7.3, 593 s. PASS. Forecast 1e-21 (1e-23..1e-17): better; call 1 time 650: hit (593). Pass 1 ended after call 2 (converged, last step to 1.92e-28), 1305 s. Pass 2 (444 steps): call 1 lam 0.5 (|dz| 2.7e-16, |F| stays 1.92e-28), 313 s; a second call is running (forecast said one call: missed). RSS 2.1 GB at 19:36.
