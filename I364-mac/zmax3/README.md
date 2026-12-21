# I364-mac/zmax3: Z_max(3), the largest radius at which B5(1)'s sampled fixed point closes at M = 3, in double precision

Machine: a fanless MacBook Air (Apple M5, 10 cores, macOS 27.0.1), Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0,
under `nice -n 10`, one process at a time.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364 (the first step named in `proof/B3_scope.md` §3).

Code: `solver/proof/b5_numeric.py zmax` and `b5_system.set_M`, branch `wip/i364-zmax3` of the main repository (each
`.out` names its commit). `run.sh NAME ARGS` runs one command and appends a row to `runs.tsv` (name, start, end, wall
seconds, exit status, command; `$P` the Python, `$S` the scripts' folder, `$OUT` this folder). Everything here is
*numerical evidence* in double precision: the coefficients are sampled at points, not enclosed, and nothing is a
certificate.

## Forecast, written before the M = 3 run (2026-12-21 16:25 UTC)

The planted check ran first (`zmax_M1.out`, all checks pass): Z_max(1, κ = 0.3) = 0.009406 in double precision on the
default grid, against the certified scan's 0.009 (closes) and 0.0091 (fails). `forecast_zmax3.py` applies the factors
of `proof/B3_scope.md` §4 (B5(1)'s fast-row coefficients at M = 3 over M = 1, a *conjecture*) to it
(`forecast_zmax3.log`):

| factor (B3_scope.md §4) | Z_max(3) | Z_max(3)/Z_max(1) | ln n₀(3) in B(1)'s architecture |
|---|---|---|---|
| 3.529, max \|3 + 2s_μ\| | 0.002665 | 0.2834 | ~249 |
| 4.306, Perron root of \|∂(tG⁰)/∂P\| | 0.002184 | 0.2322 | ~297 |
| 5.774, largest entry of \|∂(tG⁰)/∂P\| | 0.001629 | 0.1732 | ~388 |

**Scoring rule.** The forecast is a hit if the measured factor Z_max(1)/Z_max(3) at κ = 0.3, on the same grid, lies in
[3.529, 5.774], that is Z_max(3) in [0.001629, 0.002665]. Below 3.529 the M = 3 limit is milder than forecast, above
5.774 it is worse.

**My own expectation**, from the M = 1 run's shares of the Perron root (P ← Φ 0.39, Φ ← P 0.37, Φ ← Φ 0.20, the C
loops 0.04 at κ = 0.3): the loop P → Φ → P through the Φ ← P coefficient sets Z_max, so at M = 3 the μ = 3 diagonal
(79.9 against 13.8) should set it, and the factor should be near the upper end, 5 to 6.

## Files

- `zmax_M1.out`, `.json`: the planted check at M = 1 (K1 against `b5_numeric_lip.log` and `b5_bounds_scan.log`), with
  Z_max(1, κ) for κ = 0.2 to 0.6, grid 6 radii × 9 angles. `zmax_M1_fine.*`: the same on 12 × 25.
  `zmax_M1_jsonbug.out`: the first attempt, whose checks all passed but whose JSON write failed (numpy booleans).
- `ctl_M1_jac.out`, `ctl_M1_drop.out`, `ctl_M1_trunc.out`: the controls at M = 1 (exit 0 when a check catches the
  mutation, 3 when none does); `ctl_M1_bogus.out`: an unknown mutation name, exit 2.
- `forecast_zmax3.py`, `.log`: the forecast above.
- `b5_system_M{1,3}.out`: `b5_system.py` and `b5_system.py --M=3`. `limit_scaling.py`, `limit_scaling_M{1,3}.out`: the fourth check, |f_ε − f₀||z|²/ε at ε = 10⁻³⁰
  and 10⁻⁴⁰ (`b5_system_M3.out` exits 1 because its bound of 100 was set at M = 1).
