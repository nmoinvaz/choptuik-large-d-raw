# Forecast: D 3.2 M 320 -> 384 (tag lift1231u), written 2026-12-11 20:07 UTC, before the run (point 2, after D 3.425)
Reference: D 3.175 M 384 (macm3h, from M 320): row |F| 1.8e-27, Delta shift -1.10e-19. The M 384 Jacobian is ~1.7x the M 320 one.
- Start |F| 1e-11 (1e-13 .. 1e-8); |F| after call 1 1e-21 (1e-25 .. 1e-16); P(below 1e-20) 0.85.
- Row |F| 1e-27 (1e-29 .. 1e-25); wall 100 min (60 .. 200) at 10 threads; peak RSS 4.5 GB (3.5 .. 6).
- Delta(384) - Delta(320): size 1e-19 (1e-22 .. 1e-17), P(negative) 0.70. err of the table row 8.4e-17 would drop below 1e-18 (P 0.9).
