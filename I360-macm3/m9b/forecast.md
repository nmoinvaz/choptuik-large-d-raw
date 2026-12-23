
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

# Items 3 and 4 (wip/i360-m9b), forecast written 2026-12-23 06:34 UTC, before the M = 7 tune at p5

| quantity | forecast | basis |
|---|---|---|
| evaluations, M = 7 tune at p5, rho 0.11 | 5 (4 to 8) | tune_r11 took 8 at M = 9 |
| seconds per evaluation, M = 7 | 450 (300 to 700) | 200 to 290 s when the Mac was quieter |
| abs dF3 / abs F7 at p5 | 0.275 (0.26 to 0.29) | B_tail_M7 8.1, double precision |
| abs dF5 / abs F7 at p5 | 0.11 (0.10 to 0.12) | same |
| abs delta_5(p5), rho 0.11 | 6.5 (5 to 10) | 6.9 at xi1 0.15 |
| abs delta_7 / abs delta_5, rho 0.11 | 0.04 (0.03 to 0.06) | zero shifts fall by 0.041 |
| change of that ratio, rho 0.11 to 0.10 | 1% (0 to 5%) | radius factor common to both (t5: under 10%) |

## Scored 2026-12-23 08:10 UTC

| quantity | forecast | got | score |
|---|---|---|---|
| evaluations, M = 7 tune at p5 | 5 (4 to 8) | 8 | hit, at the edge |
| seconds per evaluation, M = 7 | 450 (300 to 700) | 525 to 529 | hit |
| abs dF3 / abs F7 | 0.275 (0.26 to 0.29) | 0.277 | hit |
| abs dF5 / abs F7 | 0.11 (0.10 to 0.12) | 0.114 | hit |
| abs delta_5(p5), rho 0.11 | 6.5 (5 to 10) | 7.69 | hit |
| delta_7 / delta_5, rho 0.11 | 0.04 (0.03 to 0.06) | 0.035 | hit |
| change of the ratio, 0.11 to 0.10 | 1% (0 to 5%) | -0.9% | hit (t5: under 10%, hit) |
