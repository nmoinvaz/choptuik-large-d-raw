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

## Result (2026-12-21 19:39 UTC; controls, grid, loops and fits by 19:55 UTC)

`zmax_M7.out` (grid 6 × 9): every check passes at every κ (K2 ≤ 4.6×10⁻⁸, K3 ≤ 8.3×10⁻¹⁴, K4). The 12 × 25 grid
(`zmax_M7_fine.out`) leaves the bisection's bracket (relative width 10⁻⁵) the same at every κ and changes the root at
its lower end by at most 1.6×10⁻⁸. Z_max is the bracket's lower end. Not a bound (`../zmax3/README.md`).

| κ | Z_max(1) | Z_max(3) | Z_max(5) | Z_max(7) | Z_max(5)/Z_max(7) | Z_max(1)/Z_max(7) | forecast Z_max(7), its error |
|---|---|---|---|---|---|---|---|
| 0.2 | 0.0065166 | 0.0018749 | 0.0008478 | 0.0004672 | 1.8148 | 13.949 | 0.00046626, −0.20 % |
| 0.25 | 0.0079943 | 0.0023286 | 0.0010549 | 0.0005817 | 1.8133 | 13.742 | |
| 0.3 | 0.0094060 | 0.0027738 | 0.0012589 | 0.0006948 | 1.8120 | 13.539 | 0.00069265, −0.30 % |
| 0.35 | 0.0107501 | 0.0032095 | 0.0014594 | 0.0008058 | 1.8111 | 13.340 | |
| 0.4 | 0.0120263 | 0.0036348 | 0.0016560 | 0.0009148 | 1.8102 | 13.146 | 0.00091153, −0.36 % |
| 0.5 | 0.0143761 | 0.0044497 | 0.0020352 | 0.0011253 | 1.8085 | 12.775 | |
| 0.6 | 0.0164649 | 0.0052114 | 0.0023930 | 0.0013244 | 1.8069 | 12.432 | 0.00131826, −0.46 % |

**Score.** At κ = 0.3 the factor is 1.8120, inside [1.8083, 1.8503], 0.20 % above its lower end: OK. The central
forecast 1.8175 is 0.30 % above it (`summary7.log`). The calibration r7 is 0.9980, above r5 = 0.9949, and my own
expectation (the factor at or below 1.8175, within 0.5 %) held. The forecast ln n₀(7), 869.7, is 2.5 above the
estimate below, and the forecast exponents (1.858 least squares, 1.991 through M = 3, 5, 7) are 0.009 and 0.017 above
the measured ones.

**Controls at M = 7** (exit 0 when caught, 3 when not; `ctl_M7_*.out`): `jac` 0 (K2), `trunc` 0 (K3), `drop` **3, not
caught**, `drop2` 0 (K2). `drop` moves K2 from 4.1×10⁻⁸ to 5.39×10⁻⁶, below K2's bar of 10⁻⁵, and leaves the bracket of
Z_max unchanged. `drop_desk.out` gives the cause: dropping F_{±M} changes K2's closed form by 7.4×10⁻³, 1.8×10⁻⁴ and
5.39×10⁻⁶ of the largest entry at M = 3, 5, 7, since |F_M| = 7.2×10⁻², 4.3×10⁻³, 2.4×10⁻⁴. The control's K2 equals the
predicted change, so the code uses F_{±7}, and dropping it moves Z_max(7) by less than the bisection's 10⁻⁵. K2's bar was
kept (t5's decision). The new control `drop2` drops F_{±(M−2)}: caught at M = 3, 5, 7 with K2 = 0.136, 3.14×10⁻³ and
9.43×10⁻⁵ (K4 also fails at M = 3), and exit 2 at M = 1, where it is not defined (`ctl_M{1,3,5,7}_drop2.out`).

**Why** (`loops_M7.out`, `loops_compare57.out`). The μ = ±7 block of P and Φ alone gives a Z_max 0.16 % above the full
one (0.40 % at M = 5), and the t = 0 block of the forecast is 0.04 % above the sampled block. Without the C rows the
Z_max is 0.07 % above the full one, without Φ ← Φ 14.6 % above (20.1 % at M = 5). Shares of the Perron root: P ← Φ
0.466, Φ ← P (|μ| = 7) 0.465, Φ ← Φ (|μ| = 7) 0.068 (0.090 at M = 5). The Φ ← Φ term's share of the block model's 1/Z,
f/(f + g/2), is 12.6 % (16.5 % at M = 5).

**ln n₀(7) in B(1)'s architecture** (μ₊ = 2.21797): 867.1 with the working Z at B(1)'s fraction of Z_max, 884.5 at
B(1)'s sampled root (spread 17.3), against 492.8 and 501.0 at M = 5. Of the 867.1, 1/(2u*) is 833.6. No lemma S(7)
coverage is certified, so the working Z is not capped and no κ-free estimate is made.

**Growth with M** (`growth.out`, after the planted check `growth_planted.out` and its four caught mutations, `col`,
`pow`, `ratio`, `pcol`; `bogus` exits 2), ln n₀ = 89.57, 240.7, 492.8, 867.1:

- a + bM²: a = 85.52, b = 16.05, residuals −12.0, +10.8, +6.1, −4.8 (1.4 % of the largest value; two degrees of
  freedom). Exact a + bM^1.85 data give the same signs, −10.0, +5.9, +10.3, −6.1 (`summary7.log`).
- a·M^p: p = 1.140, residuals up to 0.18 in the logarithm. No fit.
- a + bM^p by least squares: p = 1.850 (a = 69.76, b = 21.77), residuals −2.0, +4.9, −4.2, +1.3 (one degree of freedom).
- a + bM^p through M = 3, 5, 7: p = 1.975. Local exponents 0.900, 1.403, 1.679.

The column of the sampled root gives p = 1.856 and 1.980; 1/Z_max gives 1.870 and 1.978.

**b5_system.py** (`b5_system_M7.out`, `b5_system_M7_cvt.out`): all four checks pass at M = 7 (q = 682.642 at both ε,
relative difference 3.0×10⁻²⁹), and `--mutate=cvt` is caught (relative difference 1.0×10¹⁰).

## Files

- `run.sh NAME SCRIPT ARGS`: runs `SCRIPT ARGS` in `solver/proof/` under `nice -n 10` and appends a row to `runs.tsv`
  (name, start, end, wall seconds, exit status, command). `chain1.sh`, `chain2.sh`, `chain3.sh`: the runs after the
  forecast, in order. Each `.out` names its commit. `b5_system_M7*.out` ran at 1d16efc8 (main), whose `b5_system.py` is
  the branch's. Two fixups later rewrote the branch: one touched only `n0_growth.py` (aaf63659 became 7016f81c), and one
  added a missing space in `b5_numeric.py`. So the commits the `.out` files name map to the branch's final ones as
  aaf63659 and 7016f81c → f4614b3b, 18c52659 → 810706bc, with the same code apart from that space.
- `b5_system_M7.out`, `b5_system_M7_cvt.out`: `b5_system.py --M=7` and its control `--mutate=cvt`.
- `zmax_M1.out`, `.json`: the planted M = 1 run with the M = 7 code (rerun at 18c52659, its JSON the same as the first
  run's apart from the timing), with `--ref` to `../zmax3/zmax_M1.json`. Its brackets equal those of
  `../zmax3/zmax_M1.json` and `../zmax5/zmax_M1.json` at every κ, bit for bit, and K1 passes.
- `forecast_zmax7.py`, `.log`, `.json`: the forecast above.
- `zmax_M7.out`, `.json`: the M = 7 measurement with `--ref=zmax_M1.json`; `zmax_M7_fine.*` on 12 × 25.
- `ctl_M7_jac.out`, `ctl_M7_drop.out`, `ctl_M7_trunc.out`, `ctl_M{1,3,5,7}_drop2.out`: the controls.
- `drop_desk.py`, `.out`: the drop control's effect on K2's closed form at M = 3, 5, 7.
- `loops.py` (`../zmax5/loops.py` with its usage lines for M = 7), `loops_M7.{out,json}`, `loops_compare57.out`.
- `growth_planted*.out`: `n0_growth.py planted` and its mutations. `growth.out`, `.json`: the four-point fits.
- `summary7.py`, `.log`: the derived numbers quoted here and in `proof/B3_scope.md` §9.
