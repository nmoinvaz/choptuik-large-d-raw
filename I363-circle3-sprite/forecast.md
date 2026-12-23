# Forecast (written 2026-12-23 02:23 UTC, before the new choice rule was run and before any sector run)

Basis: 7.12 and ~/out363g/forecast.md (scored there), the 22-term forecast (`data/complex_amp_forecast.csv`). Two things were already seen when this was
written: `twocont` on sector 10's record -8 does not exit 0 (a contour B with a Newton step of 8e-2; the record in the old checks was -1, the detour's end),
and `r1test` at 0.95 r1 moves F_+-3 by 5e-7 on sector 15 but by 5e-4 (x = -10.5) and 3e-3 (arg -2.75) on sectors 8 and 9: the matching radius is not free on the left.

| item | forecast | probability / range |
|---|---|---|
| the new rule finds a contour at -2.0104 and passes -2.0043 | yes, by a small move of (0.6, -0.6, 1.04, 0) or by 7.11's | 80 % |
| `--mutate=oldrule` stops there | yes, "no contour" at -2.0043 | 90 % |
| r1 -> 0.9 r1 gives the same root (F_+-3 to 1e-6) at three solved points | not on the left half; only where Re x > 7 | 85 % that it fails at two of three points taken at random from sectors 8, 9, 15 |
| sector 10 reaches its end (-1.9635) | yes, 10 to 20 min | 70 % |
| sector 11 from 10 reaches -1.571 | yes with 1 to 3 contour switches, 30 to 60 min over 2 or 3 resumes | 55 % |
| sector 14 passes -0.54 | Newton stops at the residual's noise (weak singular value 1e-3 to 1e-2, F noise 1e-9 relative at \|S_1\| 5e5) | 60 % that the cause is noise or the condition, 25 % the band |
| sector 14 reaches -0.785 (its far end) | only if the step floor is lifted; else stops at -0.54 | 35 % |
| sector 13 from 14, sector 12 from 11 and from 13 | not reached in the 3 h cap | 70 % that at most one of the three runs |
| max \|S_1\| on the circle | 7.2e5 at arg -0.78 if 14 passes -0.54, else 4.8e5 at -0.538 | 7.2e5: 35 % |
| sup \|G\| over the points resolved to 10 % | under 5 (not a bound); the forecast's 17.6 lies at arg -2.0 to -2.6 where \|S_1\| is not resolved | 85 % |
| resolved points, share of the lower half | 40 % (about 60 of 150) | 30 % to 55 % |
| the winding of the whole circle closes | not decided (sector 12 reached from one side only) | 70 % |
| the lower half closed at the cap | no | 75 % |
| wall time to the cap | 3 h; the lower half would need 4 to 5 h on 4 processes | |
