# Forecast: D 3.475 M 256 -> 320 (tag lift1231x), written 2026-12-11 21:55 UTC, before the run (queued after D 3.15 M 512, unit i1231v)
Recipe of D 3.425 M 320 (desk/result_D3.425_M320.md): 16 nodes [0.000313, 0.005 .. 0.9, 0.95], kc 100, ks 600, 10 threads, nice 10, cap 3 h. Input
inputs/lift1231_D3.475000_M256.npz (I1231-macm3/states, cmp equal to origin/main). Table: M 256 row err 4.0e-18, |F| 1.0e-29.
Reference D 3.425: start |F| 6.6e-12, call 1 to 2.65e-23, wall 2811 s (beside kf_step's 8 threads), peak RSS 2.46 GB, shift +2.0e-23.
- Start |F| 1e-11 (1e-13 .. 1e-8); |F| after call 1 1e-22 (1e-25 .. 1e-17); P(fall >= 1e4x) 0.9.
- Row |F| 1e-28 (1e-29 .. 1e-25); wall 45 min (30 .. 90); peak RSS 2.6 GB (2.2 .. 3.5).
- Delta(320) - Delta(256): size 2e-23 (1e-26 .. 1e-19); P(negative) 0.5 (D 3.425: +2.0e-23, D 3.4: -1.35e-21).
