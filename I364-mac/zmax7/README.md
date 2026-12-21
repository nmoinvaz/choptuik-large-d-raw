# I364-mac/zmax7: Z_max(7), the largest radius at which B5(1)'s sampled fixed point closes at M = 7, in double precision

Machine: Nathan's MacBook Air (Apple M5, 10 cores, macOS 27.0.1), Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, under
`nice -n 10`, one process at a time.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364 (`proof/B3_scope.md` §4's conjecture that ln n₀(M) grows
like M², tested with a fourth point, M = 7).

Code: `solver/proof/b5_numeric.py zmax`, `b5_system.py` and `n0_growth.py`, branch `wip/i364-zmax7` of the main
repository (each `.out` names its commit). Everything here is *numerical evidence* in double precision: the
coefficients are sampled at points, not enclosed, and nothing is a certificate. The parameter point at M = 7 is the
chart centre p of `solver/proof/data/A_M2_chart_M7.json` (the zero of `data/M7_zero_mp.json`, max|g| 3.1×10⁻⁶⁰,
rounded to 18 digits), which is **not a certified zero**: Theorem A(7) is being certified under #360. The M = 1, 3, 5
runs it compares with are in `../zmax3/` and `../zmax5/`.

## Forecast, written before the M = 7 run (2026-12-21 19:33 UTC)

**Basis** (`forecast_zmax7.py`, `forecast_zmax7.log`, `forecast_zmax7.json`). The block model of
`../zmax5/forecast_zmax5.py`, recalibrated by the measured Z_max(5). At M = 3 and 5 the P → Φ → P loop of the top
harmonic sets Z_max: the |μ| = M block alone gives a Z_max 1.9 % and 0.40 % above the full one. The model solves that
2 × 2 block of `b5_numeric.assemble` for the Z at which its Perron root is 1, with the t = 0 coefficients at each M's
parameter point:

- the Φ ← P coefficient g: 13.840, 79.911, 194.556, 370.228 at M = 1, 3, 5, 7 (ratio 7 over 5: 1.903, against
  (7/5)² = 1.96);
- the Φ ← Φ coefficient f = |3 + 2s_M|/2: 3.327, 11.742, 19.155, 26.798 (ratio 1.399);
- so f's share f/(f + g/2) of the block's 1/Z keeps falling: 0.3247, 0.2271, 0.1645, 0.1265.

The calibration r = measured over model at κ = 0.3 was 0.6773, 0.9773 and 0.9949 at M = 1, 3, 5. The forecast is r5
times the model at M = 7, the same rule as at M = 5 (which used r3). The range runs from r3 times the model to the
model alone (r = 1).

| κ | Z_max(7) forecast | range | factor Z_max(5)/Z_max(7) | range |
|---|---|---|---|---|
| 0.2 | 0.00046626 | 0.00045907 to 0.00046826 | 1.8183 | 1.8106 to 1.8468 |
| 0.3 | 0.00069265 | 0.00068037 to 0.00069618 | 1.8175 | 1.8083 to 1.8503 |
| 0.4 | 0.00091153 | 0.00089308 to 0.00091693 | 1.8167 | 1.8060 to 1.8543 |
| 0.6 | 0.00131826 | 0.00128456 to 0.00132827 | 1.8152 | 1.8016 to 1.8629 |

**ln n₀(7)**, by the estimate of `proof/B3_scope.md` §7 (x_Φ, ‖V⁻¹‖ and B7's margin at their M = 1 values, the working
Z at B(1)'s fraction 0.0085/0.009406 of Z_max, κ = 0.3, μ₊(7) = 2.21797 at t = 0): about 870 (range 865 to 885),
against 492.8 at M = 5. The two extrapolations of the three measured ln n₀ give 896 (a + bM²) and 832 (a + bM^1.728).

**The four-point exponent.** With ln n₀ = 89.57, 240.7, 492.8 and the forecast ln n₀(7) ≈ 870, the least-squares
a + bM^p has p ≈ 1.86 (range 1.84 to 1.91), and a + bM^p through M = 3, 5, 7 has p ≈ 1.99 (range 1.96 to 2.09). So
the forecast is that the exponent rises from the three-point 1.73 toward 2, as §8 argued from f's falling share.

**Lemma S(7).** No coverage is certified at M = 7, so the working Z is not capped and no κ-free estimate is made.

**Scoring rule.** At κ = 0.3, on the default 6 × 9 grid: the forecast is OK if the measured factor Z_max(5)/Z_max(7)
lies in [1.8083, 1.8503], and a MISS otherwise, milder below the range and worse above it. The central value 1.8175 is
scored by its signed relative error. My own expectation: r7 at or above r5, since the top block's share keeps growing,
so the factor at or slightly below 1.8175, within 0.5 % of it.

## Result

(Written after the run.)

## Files

- `run.sh NAME SCRIPT ARGS`: runs `SCRIPT ARGS` in `solver/proof/` under `nice -n 10` and appends a row to `runs.tsv`
  (name, start, end, wall seconds, exit status, command).
- `b5_system_M7.out`, `b5_system_M7_cvt.out`: `b5_system.py --M=7`, all four checks pass (q = 682.642 at ε = 10⁻³⁰
  and 10⁻⁴⁰, relative difference 3.0×10⁻²⁹), and its control `--mutate=cvt`, caught (exit 0).
- `zmax_M1.out`, `.json`: the planted M = 1 run with the M = 7 code, with `--ref` to `../zmax3/zmax_M1.json`; its Z_max
  equal to `../zmax3/zmax_M1.json` and `../zmax5/zmax_M1.json` at every κ, bit for bit, and K1 passes.
- `forecast_zmax7.py`, `.log`, `.json`: the forecast above.
