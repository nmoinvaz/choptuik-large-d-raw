# forecast.md (#361 P2, second solution, every harmonic)

## F1. Written 2026-12-24 20:47 UTC, before any run of mode_second.py

Read first: A_all_modes_second.md, mode_second.py, A_all_second.md 12, SECOND_SOLUTION.md, GAMMA.md's second-zero
section, and the centre files' own decay (`decay.py`, `decay.log`; no run of the program).

**Spectrum, Re λ ≥ −0.1, |Im λ| ≤ ω = 4.1999:** five eigenvalues, each simple.

| eigenvalue | forecast |
|---|---|
| 0, 1 | the shifts of θ and t, exact |
| 2 | the shift of r², exact (the inner problem's "real rate" near 2 is this one, moved by truncation) |
| pair | 2.210 ± 1.183 i, each part within 0.005 |

So `--claim=5`. The inner problem counted a box of |Im λ| < ω/2 in both parity classes at M = 3 only, so this rests
partly on a truncated count. The next eigenvalue to the left: Re λ between −1.5 and −0.3, margin over 0.5 (less
sure; with a margin under 0.5 the command exits 1 by its own rule).

**Size of the block, from the centre's decay.** The share of the l1 norm of Y beyond harmonic m and power n:

| | below 1e-8 | below 1e-10 |
|---|---|---|
| second solution, harmonic | m = 45 | m = 57 |
| second solution, power | n = 45 | n = 57 |
| first solution, harmonic | m = 33 | m = 43 |
| first solution, power | n = 34 | n = 43 |

So the fields' tail is below 1e-8 at M = 45, J = 45. The eigenvalues converge faster than the fields (first solution:
1e-10 at M = 21, where its share beyond 21 is 4e-6), so (40, 21) should give the count, and (60, 45), (80, 45) should be
converged to float64's limit.

Sizes: (40, 21), (60, 31), (60, 45), (80, 45): n = 1804, 3904, 5612, 7452. (60,31)→(60,45) moves M, (60,45)→(80,45) J.

| quantity | (40,21) | (60,31) | (60,45), (80,45) |
|---|---|---|---|
| count | 5 | 5 | 5 |
| largest error of 0, 1, 2 | 1e-8 to 1e-5 | 1e-10 to 1e-7 | under 1e-7 |
| pair against the next size | 1e-4 | 1e-7 | under 1e-7 |
| condition numbers | 1e4 to 1e8 | same | same |
| wall time, one thread | 1 min | 3 min | 8 min, 20 min |
| peak memory | 0.3 GB | 0.8 GB | 1.6 GB, 3 GB |

**`check`:** closed forms 0, 1, 2 below 1e-9 and Schur identity below 1e-9 on both centres. Centre residual below
1e-11 on centre_36_big; centre_36 (65 harmonics, checked to |μ| ≤ 150) may be near the 1e-11 bar.

**`tail` (J = 80):** abscissa positive at J0 = 0 (+10 to +25); at J0 = 20 between −5 and +5, so the command may exit 1
(its rule is the first solution's: below −1.1 at J0 = 20); negative at J0 = 40.

**`floquet --ld=0`:** a second discretization with no cut in μ. Its printed multipliers give the same five λ to 1e-6
at J = 40 or 52; its certificate part may fail in float64 and is not claimed.

**Control (first solution, inf130.json):** 0, 1, 2, count 3, next −1.2701 ± 3.4158 i, exit 0 at (40,21) and (60,31).

**Mutations on the second solution:** omega, scale, drop, line, claim 4, claim 6 all exit 1.

## F2. Written 2026-12-24 21:02 UTC, after the pilot, before the large runs

**Score of F1 so far.** `check`: centre_36_big passes (centre residual 6.0e-15, closed forms 7e-13 to 2.4e-12);
centre_36 fails (centre residual 2.0e-10, closed forms 8e-10 to 7e-9): its 65 harmonics are cut, and F1 only said it
might be near the bar. So the runs use centre_36_big.
(40, 21): count 5 as forecast, next one -1.145 +- 3.55 i; errors of 0, 1, 2 are 1.1e-5, 1.4e-5, 1.5e-7, above F1's
range for the first two, and the condition numbers 5e9, above F1's 1e4 to 1e8. **The 1e-6 bar fails there.**

**Cause (diagnostics in the scratchpad, at (40, 21) and (60, 31)).** The condition numbers come from the scaling:
with (h_j, k_j) at the radius rho/0.7 they are 2e7 or less (the value of t that minimizes them at (40, 21); rho/0.7 =
1/25, the radius of convergence estimated by the #361 certificate's forecast). At (40, 21) the errors barely move with
t, so there they are the cut; at (60, 31) they are 1.3e-5 unscaled and 3.1e-7 at t = 0.7, so unscaled they are
float64's. The pair is 2.206976 +- 1.187382 i at both sizes. New option `--tj`; the output without it is unchanged.

**Forecast with `--tj=0.7`, centre_36_big, --claim=5.**

| quantity | (40,21) | (60,31) | (60,45) | (80,45) |
|---|---|---|---|---|
| exit | 1 | 0 | 0 | 0 |
| largest error of 0, 1, 2 | 1.3e-5 (the cut) | 3.1e-7 (seen) | 1e-7 to 6e-7 | under 1e-7 |
| count | 5 | 5 | 5 | 5 |
| wall time, one thread | 0.5 min | 2 min | 5 min | 10 min |
| peak memory | 0.3 GB | 0.8 GB | 1.6 GB | 3 GB |

**Unscaled (no `--tj`), the program as it was:** exit 1 at all four sizes (errors 1e-5 to 1e-4), count 5.

**Control (inf130):** passes at (40,21) and (60,31), both with and without `--tj=0.7`.

## F3. Written 2026-12-24 21:42 UTC, before rounding.py

**Score of F2.** As forecast: exit codes at all four sizes with and without `--tj`, count 5, control. Errors with
`--tj=0.7`: 1.3e-5 at (40,21), then 3.1e-7, 2.8e-7, 2.9e-7. The last two forecasts (1e-7 to 6e-7, under 1e-7) were half
right: (80,45) stays at 2.9e-7, a float64 floor. Wall time (80,45) 9.5 min, peak 2.69 GB.

`rounding.py` (about 8 min): at (60,31), t in 0.65 to 0.8 and fields moved by 1 ulp, every variant has count 5 and errors
under 1e-6, the pair unchanged to 1e-7. `--mutate=unscaled` exits 1.

**Score of F3 (2026-12-24 22:03 UTC).** As forecast. The variants, run through the program (`--tj`, `--ulp`; laneC.txt), all exit 0
with count 5; mode 0 is 2.0e-7 to 4.2e-7 and the pair agrees to 1e-8. The unscaled control fails.
