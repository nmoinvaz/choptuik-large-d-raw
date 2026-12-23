# Forecast, #1326f (written 2026-12-22 20:45 UTC, before any determinant)

Control (known state, D 1291, `release_ls_h13`): det M's zero near lambda 2.0023.
- Registered value: lambda = 2.0023321117366066 (the reading of D 1291 in hp/data/gamma_form_s.csv, a different state,
  M 48, harmonics above 31 frozen). The law 2 + 3.032452168/n - 34.3812995/n^2 + 525.8292/n^3, n = 1289, gives
  2.0023321147 with its truncated coefficients.
- Bar 1e-6 (task). The state here freezes the mode's harmonics above 13, not 31: expected miss 1e-9 to 1e-7.
- Exact rate 0: det M's zero off by at most 1e-9 (the state's harmonics 15+ are held at 0).

Time per determinant (3 threads, Idle priority, other jobs on the machine). #1323: 175 s at D 1000 and 460 s at D 2000,
quad-double, 10 threads. At D 1291, ks 2354: about 270 s at 10 threads, so 600-900 s at 3 threads in quad-double. A
double-double determinant is 4 to 6 times cheaper: 120-200 s. The second state has ks 1954, so about 17% cheaper.
A 40-point scan of one state is then 80-130 min in double-double: both states do not fit in the 4 h cap unless the
pilot shows less.

Second solution's real growth rates in (0.1, 12): the D = infinity count (#1324) for the critical solution is 0, the
gauge rate 1 and lambda* = 2; this state is another solution. Prediction, from nothing but that: the known solution shows
exactly one sign change besides the gauge one (lambda 2.0023). For the second: 55% two or more growing roots besides
the gauge one, 35% exactly one (not distinguishable from the known one in this scan), 10% none.

## Added 2026-12-22 22:50 UTC, before the quad-double scans (t5's order)
- Known state in quad-double (parts 4): exactly one sign change in (0.1, 1.2) (gauge rate 0.99431026) and one in
  (1.2, 2.3) (growing mode 2.00233211), none above 2.3. Any other change stops the work and is reported.
- Measured: double-double is rounding at high lam (second state, lam 11.1: dd sign -1, ln|det| 222.12, pivot ratio
  6e-31; qd sign +1, ln|det| 182.12, pivot ratio 1.7e-37). Control root of the known state (dd) 2.3e-13 from 2.0023321117366066.
- Time: one qd determinant 1032 s at 2 threads (second state, lam 11.1).

## Scored 2026-12-23 05:55 UTC
| item | forecast | result (file) | verdict |
|---|---|---|---|
| control root, known state | miss 1e-9 to 1e-7, bar 1e-6 | 2.3e-13 (run/control.log) | inside the bar, closer than forecast |
| exact rate 0, known | within 1e-9 | +1.5e-12 (control.log) | inside |
| time per determinant, dd, 3 threads | 120-200 s | 57-147 s on a freed machine; the control took 74 min for 6 determinants under load (about 12 min each) | faster than forecast once cores were free, 6x slower under load |
| time per determinant, qd, 3 threads | 600-900 s | 765-1660 s at 2 threads, by the load of the other jobs (qdA/B/C, roots/qd_*.log) | at or above the top of the range |
| known state, qd: one change in (0.1, 1.2), one in (1.2, 2.3), none above | as written | + - + + + + + + + + + + (qdB, qdA) | met |
| second solution, real growing roots besides the gauge one | 55% two or more, 35% exactly one, 10% none | exactly one (1.99956) | the 35% branch |
