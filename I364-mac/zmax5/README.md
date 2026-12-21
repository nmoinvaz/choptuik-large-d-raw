# I364-mac/zmax5: Z_max(5), the largest radius at which B5(1)'s sampled fixed point closes at M = 5, in double precision

Machine: Nathan's MacBook Air (Apple M5, 10 cores, macOS 27.0.1), Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, under
`nice -n 10`, one process at a time.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364 (`proof/B3_scope.md` §4's conjecture that ln n₀(M) grows
like M², tested with M = 1, 3, 5).

Code: `solver/proof/b5_numeric.py zmax` and `b5_system.set_M`, branch `wip/i364-zmax5` of the main repository (each
`.out` names its commit). Everything here is *numerical evidence* in double precision: the coefficients are sampled at
points, not enclosed, and nothing is a certificate. The M = 1 and M = 3 runs it compares with are in `../zmax3/`.

## Forecast, written before the M = 5 run (2026-12-21 18:43 UTC)

**Basis** (`forecast_zmax5.py`, `forecast_zmax5.log`). At M = 3 the P → Φ → P loop of the top harmonic sets Z_max: the
|μ| = M block of P and Φ alone gives a Z_max 1.9 % above the full one (`../zmax3/loops_compare.out`). The forecast
solves that 2 × 2 block of `b5_numeric.assemble` for the Z at which its Perron root is 1, with closed-form inputs at
t = 0 and each M's parameter point (A(5)'s centre p̂ of `data/A_M2_chart_M5.json`):

- the Φ ← P coefficient g, the μ = M diagonal of |∂(tG⁰)/∂P|: 13.840, 79.911, 194.556 at M = 1, 3, 5 (ratio 5 over 3:
  2.435);
- the Φ ← Φ coefficient f = |3 + 2s_M|/2: 3.327, 11.742, 19.155 (sampled at M = 1 and 3: 3.521 and 11.92).

The block model is calibrated per κ by the measured Z_max(3): r3 = measured over model, 0.9773 at κ = 0.3. The
forecast is r3 times the model at M = 5. The range runs from M = 1's calibration r1 (0.6773 at κ = 0.3, where the C
loops and the coupling of μ = ±1 matter more) to 1, the block alone. For a nonnegative L a principal block's Perron root
is at most the full one's, so the block bounds Z_max from above if the sampled coefficients equal the t = 0 ones.

| κ | Z_max(5) forecast | range | factor Z_max(3)/Z_max(5) | range |
|---|---|---|---|---|
| 0.2 | 0.00083475 | 0.00058713 to 0.00085146 | 2.246 | 2.202 to 3.193 |
| 0.3 | 0.00123658 | 0.00085706 to 0.00126532 | 2.243 | 2.192 to 3.236 |
| 0.4 | 0.00162247 | 0.00110773 to 0.00166580 | 2.240 | 2.182 to 3.281 |
| 0.6 | 0.00233178 | 0.00154707 to 0.00241113 | 2.235 | 2.161 to 3.369 |

**ln n₀(5)**, by the estimate of `proof/B3_scope.md` §7 (B7's competition with x_Φ, ‖V⁻¹‖ and B7's margin at their
M = 1 values, the working Z at B(1)'s fraction 0.0085/0.009406 of Z_max, κ = 0.3, μ₊(5) = 2.21623 at t = 0): about
501 (range 490 to 709), against 240.7 at M = 3 and 89.75 at M = 1. Lemma S(5)'s certified coverage at κ = 0.3, R₊
sin(π/4 − κ) with R₊ = 0.0064 over the real box, is 0.00299, above the working Z: limit (b) should bind first.

**Scoring rule.** At κ = 0.3, on the default 6 × 9 grid: the forecast is OK if the measured factor Z_max(3)/Z_max(5)
lies in [2.192, 3.236], and a MISS otherwise, milder below the range and worse above it. The central value 2.243 is
scored by its signed relative error. My own expectation: the factor within 2 % of 2.243, since at M = 5 the top block
should dominate more than at M = 3, so r5 ≥ r3 and the factor slightly below 2.243.
