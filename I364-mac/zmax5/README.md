# I364-mac/zmax5: Z_max(5), the largest radius at which B5(1)'s sampled fixed point closes at M = 5, in double precision

Machine: Nathan's MacBook Air (Apple M5, 10 cores, macOS 27.0.1), Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, under
`nice -n 10`, one process at a time.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364 (`proof/B3_scope.md` §4's conjecture that ln n₀(M) grows
like M², tested with M = 1, 3, 5).

Code: `solver/proof/b5_numeric.py zmax` and `b5_system.set_M`, branch `wip/i364-zmax5` of the main repository (each
`.out` names its commit; 347b5413 and d43e607d were later rewritten by fixups that touched only stored logs and
SOFTWARE.md, so their code is that of b3f5b5b7 and b5c15b32). Everything here is *numerical evidence* in double
precision: the coefficients are sampled at points, not enclosed, and nothing is a certificate. The M = 1 and M = 3 runs it compares with are in `../zmax3/`.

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

## Result (2026-12-21 18:50 UTC; checks and fits by 19:02 UTC)

`zmax_M5.out` (grid 6 × 9): every check passes at every κ (K2 ≤ 6.9×10⁻⁸, K3 ≤ 5.7×10⁻¹⁴, K4). The 12 × 25 grid
(`zmax_M5_fine.out`) changes the root at the bracket's lower end by at most 1.0×10⁻⁷ and leaves the bisection's bracket
(relative width 10⁻⁵) the same at every κ. Z_max is the bracket's lower end. Not a bound (`../zmax3/README.md`).

| κ | Z_max(1) | Z_max(3) | Z_max(5) | Z_max(3)/Z_max(5) | forecast Z_max(5), its error |
|---|---|---|---|---|---|
| 0.2 | 0.0065166 | 0.0018749 | 0.0008478 | 2.211 | 0.00083475, −1.54 % |
| 0.25 | 0.0079943 | 0.0023286 | 0.0010549 | 2.207 | |
| 0.3 | 0.0094060 | 0.0027738 | 0.0012589 | 2.203 | 0.00123658, −1.77 % |
| 0.35 | 0.0107501 | 0.0032096 | 0.0014594 | 2.199 | |
| 0.4 | 0.0120263 | 0.0036348 | 0.0016560 | 2.195 | 0.00162247, −2.02 % |
| 0.5 | 0.0143761 | 0.0044497 | 0.0020352 | 2.186 | |
| 0.6 | 0.0164649 | 0.0052114 | 0.0023930 | 2.178 | 0.00233178, −2.56 % |

**Score.** At κ = 0.3 the factor is 2.2033, inside [2.192, 3.236], 0.5 % above its lower end: OK. The central forecast
2.243 is 1.8 % above it (`summary5.log`). My own expectation (within 2 % of 2.243, and below it) held.

**Why** (`loops_M5.out`, `loops_compare35.out`). The μ = ±5 block alone gives a Z_max 0.40 % above the full one (1.9 % at
M = 3), and the t = 0 block of the forecast is 0.11 % above the sampled block. Without the C rows the Z_max is 0.17 %
above the full one, without Φ ← Φ 20.1 % above. Shares of the Perron root: P ← Φ 0.454, Φ ← P (|μ| = 5) 0.452,
Φ ← Φ (|μ| = 5) 0.090.

**ln n₀(5) in B(1)'s architecture** (the estimate of `proof/B3_scope.md` §7, μ₊ = 2.21623): 492.8 with the working Z at
B(1)'s fraction of Z_max, 501.0 at B(1)'s sampled root, against 240.7 and 243.4 at M = 3. Lemma S(5)'s certified
coverage is 2.67 times the working Z at κ = 0.3. With κ free and that coverage as the cap, the smallest value is 348.5
at κ = 0.50 (`zmax_M5_kappa.out`; 192.9 at κ = 0.42 for M = 3).

**Growth with M** (`growth.out`, after the planted check `growth_planted.out` and its three caught mutations):
a + bM² fits ln n₀ = 89.57, 240.7, 492.8 to 2.2 % (a = 80.09, b = 16.65), a·M^p does not (p = 1.034, residuals 0.11 in
the logarithm), and a + bM^p through the three points has p = 1.728. Three points, two parameters: one degree of
freedom.

**b5_system.py** (`b5_system_M{1,3,5}.out`, `b5_system_M{1,3,5}_cvt.out`): the limit check compares two ε. It passes at
M = 1, 3, 5 (q = 14.8772, 127.702, 287.654; relative differences ≤ 1.5×10⁻²⁸), and `--mutate=cvt` is caught at all
three (relative difference 1.0×10¹⁰).

## Files

- `forecast_zmax5.py`, `.log`, `.json`: the forecast above, from `../zmax3/zmax_M{1,3}.json`.
- `run.sh NAME ARGS`: runs `b5_numeric.py ARGS` under `nice -n 10` and appends a row to `runs.tsv` (name, start, end,
  wall seconds, exit status, command). `chain1.sh`, `chain2.sh`: the runs after `zmax_M5`, in order.
- `zmax_M1.out`, `.json`: the planted M = 1 run with the M = 5 code, with `--ref` to itself (ln n₀(1) by the same
  estimate); its Z_max equal to `../zmax3/zmax_M1.json` at every κ.
- `zmax_M5.out`, `.json`: the M = 5 measurement with `--ref=zmax_M1.json`; `zmax_M5_fine.*` on 12 × 25;
  `zmax_M5_kappa.*`: κ = 0.44 to 0.54 in steps of 0.02.
- `ctl_M5_jac.out`, `ctl_M5_drop.out`, `ctl_M5_trunc.out`: the controls at M = 5, each exit 0 (caught by K2, K2, K3).
- `loops.py` (`../zmax3/loops.py` with the comparison's labels taken from each file's M), `loops_M5.{out,json}`,
  `loops_compare35.out`.
- `growth_planted*.out`: `n0_growth.py planted` and its mutations (`col`, `pow`, `ratio`: exit 0, caught; `bogus`:
  exit 2). `growth.out`, `.json`: the fits.
- `b5_system_M{1,3,5}.out`, `b5_system_M{1,3,5}_cvt.out`: `b5_system.py` with the new limit check, and its control.
- `summary5.py`, `.log`: the derived numbers quoted here and in `proof/B3_scope.md` §8.
