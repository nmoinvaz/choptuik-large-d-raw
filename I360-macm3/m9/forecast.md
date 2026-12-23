
# M = 9 in multiprecision (t5's new plan), forecast written 2026-12-23 00:10 UTC, before any M = 9 run

| quantity | forecast | basis |
|---|---|---|
| seconds per evaluation, M = 9, rho = 0.12 | 600 (400 to 900) | M = 7 about 200 to 290 s; columns 11/9, modes (9/7)^2, steps x1.4 from r0 0.049 and mu = 9 |
| evaluations: tune of harmonics 3..9 at the M = 7 zero | 5 (4 to 7) | M = 7 tunes |
| evaluations: Newton on the full system after the tune | 4 (3 to 6) | quadratic from about 5e-5, inner steps between |
| abs F9 / abs F7 | 0.057 (0.052 to 0.063) | F5/F3 = F7/F5 = 0.0572 |
| dA, M = 7 to 9 | -5e-5 (-7e-5 to -3e-5) | dA(5to7) = +6.6e-4, ratio about -0.08 |
| dw/w_inf, M = 7 to 9 | -4e-5 (-8e-5 to -2e-5) | dw(5to7) = +8.0e-4, ratio about -0.05 |
| abs r1 of M = 9 at the M = 7 zero (hier units) | 0.34 (0.2 to 0.6) | B_tail_M7 3.1: 0.0485 x 6.9 |

## Scored 2026-12-23 06:25 UTC

| quantity | forecast | got | score |
|---|---|---|---|
| seconds per evaluation | 600 (400 to 900) | 1225 to 1245 | miss |
| tune evaluations at the M = 7 zero | 5 (4 to 7) | 8 (tune_r11) | miss |
| Newton evaluations after the tune | 4 (3 to 6) | more than 6 (p1, p2, p3, each with tune steps) | miss |
| F9/F7 | 0.057 (0.052 to 0.063) | 0.0573 | hit |
| dA | -5e-5 (-7e-5 to -3e-5) | -3.36e-5 | hit |
| dw/w_inf | -4e-5 (-8e-5 to -2e-5) | -2.61e-5 | hit |
| abs r1 | 0.34 (0.2 to 0.6) | 0.270 to 0.296 by radius | hit |

The 320-bit repeat and the radius 0.09 evaluation had no forecast of their own.
