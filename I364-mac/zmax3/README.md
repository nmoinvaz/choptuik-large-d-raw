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

## Result (2026-12-21 16:34 UTC)

`zmax_M3.out` (grid 6 × 9) and `zmax_M3_fine.out` (12 × 25); every check passes. Z_max is the lower end of the
bisection's bracket (relative width 10⁻⁵). At κ = 0.3 the 12 × 25 grid moves it by a relative 5.4×10⁻⁶ at M = 3 and
6.0×10⁻⁵ at M = 1, and by at most 1.1×10⁻⁵ and 1.7×10⁻⁴ over the scan (`summary.log`). Not a bound: at M = 1 the
certified scan's last closing and first failing radii, 0.009 and 0.0091, lie 4.3 % and 3.3 % below the sampled
Z_max.

| κ | Z_max(1) | Z_max(3) | factor Z_max(1)/Z_max(3) |
|---|---|---|---|
| 0.2 | 0.0065166 | 0.0018749 | 3.476 |
| 0.25 | 0.0079943 | 0.0023286 | 3.433 |
| 0.3 | 0.0094060 | 0.0027738 | 3.391 |
| 0.35 | 0.0107501 | 0.0032096 | 3.349 |
| 0.4 | 0.0120263 | 0.0036348 | 3.309 |
| 0.5 | 0.0143761 | 0.0044497 | 3.231 |
| 0.6 | 0.0164649 | 0.0052114 | 3.159 |

**Score.** At κ = 0.3 the factor is 3.391, below the forecast's [3.529, 5.774]: a miss on the mild side, by 3.9 % of the
lower end (`summary.log`). Z_max(3) = 0.0027738 against the forecast's [0.001629, 0.002665]. My own expectation
(5 to 6) missed too.

**Why** (`loops.py`, `loops_compare.out`). Without Φ ← Φ and the C rows the factor is 4.035, near the Perron-root
scaling 4.306. The Φ ← Φ coefficient grows only from 3.521 to 11.92 (`zmax_M*.out`), which brings the factor to 3.491,
and the C loops, which matter more at M = 1 (Z_max 0.009742 without them, against 0.009406), bring it to 3.391. At
M = 3 the μ = ±3 block alone gives 0.0028259, 1.9 % above the full Z_max: the top harmonic sets it.

**ln n₀(3) in B(1)'s architecture** (an estimate: B7's competition of `forecast_n0.py`, with x_Φ, ‖V⁻¹‖ and B7's
margin at their M = 1 values and μ₊ = 2.23701). At κ = 0.3 the working Z is 0.0025066 (the same fraction of Z_max as
B(1)'s 0.0085) or 0.0024756 (the same sampled root, 0.9371), so ln n₀(3) ≈ 240.7 or 243.4, against 249 to 388
forecast and 89.75 at M = 1. With κ free and lemma S(3)'s certified real-box coverage as the cap, the smallest value
on the scan is 192.9 at κ = 0.42 (`zmax_M3_kappa.out`).

**Controls at M = 3**: `ctl_M3_jac.out`, `ctl_M3_drop.out`, `ctl_M3_trunc.out`, each exit 0 (caught, by K2, K2 and K3).

## Files

- `zmax_M1.out`, `.json`: the planted check at M = 1 (K1 against `b5_numeric_lip.log` and `b5_bounds_scan.log`), with
  Z_max(1, κ) for κ = 0.2 to 0.6, grid 6 radii × 9 angles. `zmax_M1_fine.*`: the same on 12 × 25.
  `zmax_M1_jsonbug.out`: the first attempt, whose checks all passed but whose JSON write failed (numpy booleans).
- `ctl_M1_jac.out`, `ctl_M1_drop.out`, `ctl_M1_trunc.out`: the controls at M = 1 (exit 0 when a check catches the
  mutation, 3 when none does); `ctl_M1_bogus.out`: an unknown mutation name, exit 2.
- `forecast_zmax3.py`, `.log`: the forecast above.
- `zmax_M3.out`, `.json`: the M = 3 measurement with `--ref=zmax_M1.json`; `zmax_M3_fine.*` on 12 × 25 with the fine
  M = 1 run as reference; `zmax_M3_kappa.*`: κ = 0.40 to 0.50 in steps of 0.02. `zmax_M3_v1.*`: the first M = 3 run,
  the same Z_max values, with an earlier comparison block (code commit 1e06ad53).
- `ctl_M3_*.out`: the controls at M = 3.
- `loops.py`, `loops_M{1,3}.{out,json}`, `loops_compare.out`: Z_max of parts of L, κ = 0.3.
- `summary.py`, `.log`: the derived numbers quoted here and in `proof/B3_scope.md` §7.
- `b5_system_M{1,3}.out`: `b5_system.py` and `b5_system.py --M=3`. `limit_scaling.py`, `limit_scaling_M{1,3}.out`: the fourth check, |f_ε − f₀||z|²/ε at ε = 10⁻³⁰
  and 10⁻⁴⁰ (`b5_system_M3.out` exits 1 because its bound of 100 was set at M = 1).
