# Forecast (written 2026-12-22 20:41 UTC (read from date -u))

Honest timing note: the task asked for this before any M = 3 number. I had already printed, before writing it, (a) the M = 3
and 5 atoms (descriptor tables, `b8_gain.py atoms`), and (b) three bound-mode points at M = 3, full mode, L0 = 200, 150, 120
(closes at 200, "c lower bound" at 150 and 120; gamma_F = 0.446 at 200, s_* 0.199, 0.163, 0.124). Everything below that
is marked "seen" is not a forecast. Everything else was written before it was computed.

Forecast, by reasoning from the M = 1 structure (s_* = sin(kappa) - sup||H'||, ||H'|| ~ rho ||eta~||_0/(1 - ||Gamma||),
the j = 0 coefficient of det C * eta~ is 11.3 at M = 1 and 27.9 at M = 3, 42.4 at M = 5: ratios 2.5 and 3.8):

| quantity | M = 1 (certified) | M = 3 forecast (range) | M = 5 forecast |
|---|---|---|---|
| closing rho_max, full mode | 0.0101 (closes), 0.0108 fails | 0.0040 (0.0030 to 0.0042) | 0.0027 (0.0015 to 0.0035) |
| closing ln n, full mode | 58 to 62 | 165 (155 to 199) [seen: fails 150, closes 200] | 240 (190 to 400) |
| closing ln n, arc mode | 14 (fails 13) | 18 (15 to 30) | 25 (17 to 50) |
| gamma_F at the closing point (bound mode) | 0.55 | 0.6 (0.45 to 1.0) | 0.7 |
| s_* at the closing point | 0.164 | 0.15 (0.1 to 0.2) | 0.12 |
| sampled gamma_F / bound-mode gamma_F | not known | 0.5 (0.2 to 0.95) | same |
| sampled closing ln n minus bound-mode ln n, full | not known | -10 (-40 to 0) | |

The term I expect to bind at M = 3 is the ray margin s_* (the transport eta has ||Omega|| = 3 |omega| in it), not the forcing,
so a per-harmonic weight should not repair it (Omega is diagonal; a diagonal scaling leaves its norm alone). It can repair
only the off-diagonal coupling in eta: forecast gain from the best weights, 5% in s_* at most.
Time: bound mode scans 10 to 60 s per L0 at M = 3 (seen 40 s); sampled mode 1 to 5 min per point; the whole task 2.5 h.

## Scored (2026-12-22, after the runs)

| quantity | forecast | measured | |
|---|---|---|---|
| closing rho_max, full, M = 3 | 0.0040 (0.0030 to 0.0042) | bound 0.00349 to 0.00353; sampled 0.0039 | in range |
| closing ln n, full, M = 3 | 165 (155 to 199) | bound 180 (178 fails); sampled 158.9 | in range |
| closing ln n, arc, M = 3 | 18 (15 to 30) | bound 15 (14.5 fails); sampled 13.9 | at the low edge |
| gamma_F at the closing | 0.6 (0.45 to 1.0) | 0.562 (bound, 180); sampled 0.55 | in range |
| s_* at the closing | 0.15 (0.1 to 0.2) | 0.187 | in range |
| sampled gamma_F / bound gamma_F | 0.5 (0.2 to 0.95) | 0.89 at M = 1 (73.89); 0.79 at M = 3 (200: 0.353 against 0.446) | in range, upper end |
| sampled closing minus bound closing, full | -10 (-40 to 0) | -21 (M = 3) | in range |
| M = 5: rho_max / ln n full / ln n arc | 0.0027 / 240 / 25 | 0.0019 to 0.0020 / 330 / 16 | rho, full in range; arc below the range (17 to 50) |
| binding term | s_*, not the forcing; weights repair at most 5 % | gamma_F times the F integrand, then eta; s_* = 0.19 is not binding; weights repair nothing | mechanism wrong, weights right |
| time | bound 10 to 60 s per ln n; sampled 1 to 5 min per point; 2.5 h | bound 40 s to 630 s per ln n at M = 3, up to 230 s at M = 5; sampled 1 to 3 s per ln n; the task about 1 h of clock | bound slower near the threshold, sampled much faster |
