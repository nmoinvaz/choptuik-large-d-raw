F11 (08:31): RT walk of solution 4. The six seeds (D 11 to 16, M 48, 3 threads): all solve, Delta within 1e-7 of the series value,
about 15 min together. The walk: D 10.5 and 10 within 1e-7 of the series. About 3 min a point on 48 points; D 6 by 10:00 to 10:30.
Harmonics rise as D falls: M 64 by about D 8. Below D 5 the walk is the risk: no solution has been followed there with this setting.

F16 (12:21): 106-bit map at g320: D 9 done about 17:00, D 8.5 about 18:00, +-1.5 h (matrix-vector 14 ms, field step ~3 s, 2900 field + 9000 ray steps). Float64 harmonic filter (src-filt, HCUT 48..94 at D 9 g192): floor 2.1e-4..3.2e-3, ray FAIL: no shortcut.
 F18 (13:27): D 9 and D 8.5 g320 dd maps with 8 t-points per grid angle: each ends within 60 min; D 9 floor 1e-8..1e-6 (was 3.0e-5), D 8.5 passes its checks (was FAIL, floor 6.3e-2).
 F19 (13:59): D 10 and D 12 g320 dd starts with the settled converter: each within 60 min; floors D 10 1e-8..5e-7, D 12 below 1e-7; both exit 0 with |C/factor| below 3e-5.
 F20 (14:09): D 11 g320 dd start: ends within 45 min, floor 1e-8..3e-7, exit 0, |C/factor| below 1e-5. F18 scored: D 9 floor 7.6e-7 (in range), 36 min; D 8.5 FAIL, floor 2.8e-3 (wrong).
 F21 (14:25): D 8.5 line at K 32: within 45 min; K 16 to 32 moves 1e-8..1e-4 (K alone does not fix it).
 F22 (14:27): D 9 f64 maps at g256, g320, g384: within 40 min; constraint falls with angles, g384 below 1e-5.
 Scored 14:27: F16 not scored (mpfr runs stopped for the double-double port). F19: D 10 1618 s, floor 1.8e-8, constraint 2.4e-7 (all in range); D 12 cancelled by t5.
 F22 scored (14:35): wrong. f64 constraint g256 4.7e-5, g320 4.0e-3, g384 fails (rounding grows with angles). F25: D 9 g384 dd: within 60 min; floor below 3e-7, constraint 3e-6..3e-5.
 F21 scored (14:40): wrong, K 16 to 32 moves 2.7e-9. F26: D 8.5 g320 dd over=16 map: within 90 min; floor 1e-4..3e-3, constraint above 1e-4 (the data's noise, not the sampling).
 F27 (15:16): D 8 g320 dd over=16: within 100 min; harmonics 0..10 move more than 1e-8 from K 16 to 32 (refused), or floor above 1e-3.
 F25 scored (15:34): time ok (73 min, slightly over 60); floor 6.8e-6 and constraint 1.5e-4, both above the ranges.
 F26 scored (15:42): floor 2.8e-3 and constraint 6.7e-2 in range; time 72 min, within.
 F27 not scored: D 8 map stopped on t5's order 15:43.
