# Forecast, written 2026-12-22 20:43 UTC, before any of stage 5's states was read for y, |F1| or beta

Basis: `hp/data/f1_beta_resolved_lowD.csv` in origin/main 978b84b3 (198 rows, lowest D 3.00696875). No stage-5 state was
opened. The only stage-5 numbers read were `hp/data/stretched_w150s5_mconv.csv`'s Delta differences (in main). Scripts:
`forecast.py` (predictions), `forecast2.py` (planted rows through the same `fit`, `score`, `rule`). Table of all 24 new D:
`forecast_table.csv` (columns central / lo / hi).

Each +- below is a spread over extrapolation choices, not an error bar. |F1|: lo = quadratic or cubic in ln e on the lowest
20-40 stretched rows, hi = the section's logarithm 66.6 ln(1/e) − 39.2 moved to meet the lowest row. y = beta/sqrt(e): central =
cubic in sqrt(e) on the lowest 30 stretched rows, lo and hi = the extremes of S1B, PW1 and three local polynomials.

| D | \|F1\| | beta | y |
|---|---|---|---|
| 3.0069375 (W127) | 289.40 (289.40 to 289.46) | 0.013742 (0.013736 to 0.013749) | 0.16498 (0.16492 to 0.16508) |
| 3.00659375 (W138) | 292.19 (292.19 to 292.84) | 0.013394 (0.013388 to 0.013403) | 0.16494 (0.16487 to 0.16506) |
| 3.00621875 (W150) | 295.35 (295.35 to 296.74) | 0.013002 (0.012997 to 0.013015) | 0.16488 (0.16481 to 0.16504) |

Other forecasts:

- y keeps falling with D toward D = 3 at the walk's lowest rows (0.16499 at D 3.00697 to about 0.1649 at D 3.00622). S1B
  predicts the lowest y (0.16481 at W150), PW1 the highest (0.16504, nearly flat). The walk's own local slope sits between.
  Probability that the W150 y lies below 0.16490: 0.55.
- Local exponent of |F1| at the lowest D (neighbours at least 0.0009 apart): 0.187 to 0.222, central 0.19; it falls below
  0.1962. The gap between 0.187 and 0.222 is whether |F1|'s slope in ln e keeps its fall.
- W150's M' pair: |y(320) − y(384)| about 2×10⁻⁶ (1×10⁻⁶ to 5×10⁻⁶), from W126's −5.9×10⁻⁷ scaled by the Delta
  differences, 5.6×10⁻¹¹ at W126 and 1.73×10⁻¹⁰ at W150. So every new row stays usable (bar σ = 1.713×10⁻⁵), and the
  stretched grid's y_err moves from 7.7×10⁻⁷ to about 2×10⁻⁶ on all stretched rows. Probability all 24 are usable: 0.93.
- |F1| M error at most 1×10⁻⁵ relative on the pair.

**Which verdict of the section's table changes.** Planted rows at the 24 new D, through the same code (`forecast2.py`):

| planted | reading of \|F1\| (coefficient on D ≤ 3.05, 3.1, 3.2) | rule for beta |
|---|---|---|
| \|F1\| on the ln fit, y cubic in sqrt(e) | undecided (59.2 on the logarithm with a term in e) | no pick: S1B unstable, S 3.9 |
| \|F1\| on the logarithm, y on S1B | L (65.4, 66.2, 66.6; spread 1.9%) | pick S1B, S 1.76 |
| \|F1\| on the ln fit, y on PW1 | undecided | no pick: S1B Q 1.87, PW1 Q 1.49 |
| \|F1\| on the ln fit, y quadratic in sqrt(e) | undecided | no pick: S1B unstable, S 4.2 |

- The change I expect is the **logarithm reading of |F1|** (row 2 of the table, L within 2%): the coefficient spread is 1.7%
  now, and every plant that follows the lowest rows' falling slope pushes it past 2%, to "undecided". Probability: 0.6.
- The second one at risk is the **rule's pick for beta**. S1B's S (range of y(3.005) over the three windows) is 2.96
  against a bar of 3 now. With the new rows it is 1.8 if y falls as S1B says and 3.9 to 4.2 if y falls as the local
  polynomials say, which is "unstable"; the rule then picks nothing. Probability that S1B is still picked: 0.35. Probability
  that PW1 or any other form is picked: 0.05.
- Unchanged, probability 0.9 each: the finite limit's best p at the scan's edge (0.20); the four-form reading excluding the
  power law and exp(s/sqrt(e)) (the local exponent still falls).
- The maximum of y between D 3.0097 and 3.0104 and the verdict "the peak was truncation" do not depend on the new rows: they
  are fixed by D ≥ 3.0069 rows; probability the `peak` reading stays TRUNCATION: 0.95.

## Added 2026-12-22 20:52 UTC, before the checks were run (the table and the scores were already read)

`planted` (20 seeds, 7 forms, two cases) and its four mutations `swap`, `design`, `sigma`, `truncated`: each run takes
about 3 to 8 minutes on one process. Expect `planted` to exit 0 (probability 0.7) and the four mutations to exit 1
(probability 0.9 each). A `planted` exit 1 stops the work until its cause is known; no threshold is loosened.
`peak --mutate=peak` reads REAL (exit 0 as the section's control reads it; probability 0.95). `table --mutate=unconverged`
and `--mutate=nomap` exit 1 (probability 0.97).

## Scored 2026-12-22 21:22 UTC

| forecast | outcome | hit |
|---|---|---|
| \|F1\| at W127, W138, W150: 289.40, 292.19, 295.35, the lo end of each range | 289.405, 292.189, 295.351 | yes, at the lo end (the logarithm-like end is not reached, the quadratic end is) |
| beta at the three: 0.013742, 0.013394, 0.013002 | 0.013742, 0.013394, 0.013005 | yes, W150 inside the range |
| y at the three: 0.16498, 0.16494, 0.16488 | 0.164982, 0.164950, 0.164913 | inside every range; W150 0.000031 above the central |
| y at W150 below 0.16490 (p 0.55) | 0.164913 | no |
| local exponent of \|F1\| at the lowest D, 0.187 to 0.222, below 0.1962 | 0.1871 at D 3.00667 | yes, at the low edge |
| W150's \|y(320) − y(384)\| about 2×10⁻⁶ (1 to 5×10⁻⁶) | 2.345×10⁻⁶ | yes |
| all 24 rows usable (p 0.93) | 24 of 24 | yes |
| the \|F1\| logarithm reading becomes undecided (p 0.6) | undecided; coefficients 65.23, 66.04, 66.55, spread 2.02% | yes, by 0.02 points |
| S1B no longer picked (p 0.65) | no pick, S 4.26 | yes |
| finite limit's best p at the scan's edge, 0.20 (p 0.9) | 0.20 in the three windows | yes |
| `peak` reads TRUNCATION (p 0.95) | TRUNCATION | yes |
| `planted` exit 0 (p 0.7) | exit 0 | yes |
| four mutations of `planted` exit 1 (p 0.9 each) | swap, design, sigma, truncated: exit 1 | yes |
| `peak --mutate=peak` reads REAL | REAL, exit 0 | yes |
| `table --mutate=unconverged`, `--mutate=nomap` exit 1 | both exit 1 | yes |

The "|F1| inside the range" statement holds for 14 of the 24 rows as the table's printed digits read; the other 10 lie
below the lo value by at most 0.0038, under the table's two-decimal rounding of 0.005.
