# REPORT, #1196: Taylor discs about real points in the sonic valley band (desk work, no solve)

Run on the t5 sprite, 2026-12-05 08:44 to 09:45 UTC (`date -u`). Checkout `~/w1196` at `43e6751f` (main), **unchanged**: `~/out1196/i1196.patch` is empty because all code lives in `~/out1196/scripts/`.
Python `~/venv/bin/python` 3.14.4 (numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, multidouble 6.8.0, python-flint 0.9.0), always `python -I`, every run under `nice -n 10`, at most 4 processes, every run under 11 min (the longest are the 50-digit runs at M 320 and 384, about 11 min).
Nothing committed, pushed or posted. GitHub API calls: 2 of 50 (issue 1196 and the comments of #1193). Raw outputs are in `~/out1196/results/` (JSON) and `~/out1196/logs/`; I have no credentials to push them to the raw-data repository (a folder `I1196-t5/` would follow the naming).

Paths: the brief's first paragraph names `~/w1185b` and `~/out1185b` (left over from the previous brief); I used `~/w1196`, where I was started, and `~/out1196`, as its last paragraph says.

## 0. Verdicts

| item | result | kind of number | status |
|---|---|---|---|
| Direction of the nearest singularity | A conjugate pair at x_a ± iR, perpendicular to the real axis. φ = 1.516 to 1.851 rad (median 1.565; \|φ − π/2\| median 0.024) in all 52 discs at D 3.04 to 3.1, sign flips 0.48 to 0.60 per order (0.50 for a pair at ±i). In 50-digit arithmetic φ = 1.46 to 1.55 at low D (1.32 to 1.46 at D 3.7). The largest departures (1.78 to 1.85) are at x_a = 0.02, D ≤ 3.045. | two-term recurrence fit (an estimator), cross-checked by the sign pattern | numerical evidence |
| Radius | R = 0.085 to 0.134 g/ω (median 0.110) in float64, where g = min over θ of c(x_a, θ) − x_a is the gap of the disc's own point. R runs from 7.8e-4 (D 3.04, x_a 0.02, g 1.6e-2) down to 4.6e-6 (D 3.045 valley, g 1.06e-4). | estimator on the sup norm and per field; the four estimators agree to 1.07 (median) and 1.25 (largest) as max/min | numerical evidence, floor-limited (next row) |
| Arithmetic and M | The float64 radius is a floor effect: R·M·ω/g = 33 to 43 at the 52 low-D discs, i.e. R falls as 1/M (D 3.05, x_a 0.01: R·M = 0.0491, 0.0479, 0.0486 at M 256, 320, 384). In 50 digits on the stored double-double nodes the radius is 1.26 to 1.72 times larger (eight clean cases). It levels off with M at D 3.7 (1.906e-2, 9.07e-3, 8.77e-3 at M 128, 192, 256) but not yet at D 3.0812 (8.90e-4, 5.85e-4, 5.01e-4 at M 192, 256, 320). So no radius here is the continuum solution's, and no low-D radius is M-converged. | same estimator at two arithmetic precisions; trend over M | numerical evidence |
| Float64 coefficients | Individual float64 Taylor coefficients are noise beyond order 5 to 10: relative difference to the 50-digit ones 5.5e-4 at order 5 and 7.4e4 at order 10 (D 3.045, M 384, x_a 0.01). The growth rate they carry is the same pair, but the radius it gives is 1.26 to 1.72 times too small. | measured | section 4.3 |
| What limits each disc | Neither the strip singularity of the center series nor the valley. At D ≤ 3.1: R / d_strip ≤ 0.14 and R / d_valley ≤ 0.41, with d_strip = √(x_a² + x_c²) and d_valley = \|x_v − x_a\|. At D 4 the discs at x_a 0.005 and 0.01 hit x = 0 (R = x_a, the equations' regular singular point, excited at the 1e-16 level; the solution's own R there is ≥ x_a); at x_a = 0.02 R / d_strip = 0.64, so the strip singularity is not excluded. | ratios of estimates | numerical evidence |
| z − c² for complex θ | **Does not vanish** inside the range where the data can be evaluated. Over \|Im θ\| ≤ 0.021 to 0.138 (limited by the 1e-13 floor of marched data and by the strip) the smallest \|x − c\| / g at x = x_a + 0.5 R e^{iφ} is 0.62 (D 3.045 valley) to 1.0; \|x + c\| / g ≥ 1.4. The local quadratic model of c about its minimum (1 − (range/η₀)², η₀ = √(2g/κ)) reproduces the measured values to 0.0033 (median) and 0.035 (largest). It puts the zero at η₀ = 0.065 (D 3.045 valley), 0.12 (D 3.05 valley), 0.31 (D 3.1) and ≥ 0.36 at the nodes: outside the evaluable range everywhere, and inside the fitted strip β_c only in 10 of 54 discs, all with g ≤ 3e-4 (D 3.045 valley, ladder points of D 3.045, 3.0425, 3.04). | grid and Newton on the harmonic sum (measured); zero position from the model (inferred) | numerical evidence; the zero itself is an extrapolation |
| The closing, in these discs | R at the valley shrinks with its gap: 1.319e-4 (D 3.1, g 2.83e-3), 1.534e-5 (3.05, g 3.81e-4), 4.638e-6 (3.045, g 1.06e-4); R·ω/g = 0.105, 0.102, 0.112. The same law holds at every x_a, far from the valley too (x_a 0.005: R 2.8e-4, g 6.8e-3, R·ω/g 0.105). So the pair reaches the real axis at the valley when g → 0, at D 3.0431, because R ∝ g; the discs show no second singular structure. | estimator | numerical evidence |
| **Does the closing come from a singularity approaching the real axis in the valley band?** | **Undetermined.** The discs show a singularity pair that approaches the real axis in proportion to the valley's gap, so they are consistent with the closing being the place where it arrives. They do not show it as the cause: the same pair sits at every x_a with the same law, its distance is the transport distance g/ω times a constant (0.11 in float64, 0.14 to 0.28 in 50 digits at the largest M of each state), and z − c² has no zero near it in the evaluable strip. Whether the pair is the solution's or the x-chart's (curves of constant x tangent to the characteristic: LOW_D_SONIC's "wall of the marching curves") is not decided by these discs; the radii depend on M and arithmetic and are not converged at low D. | | |
| Controls | Chain of my Taylor steps along hp's stored plans reproduces every stored node: 5.1e-15 (D 4), at most 1.43e-13 (D 3.1 to 3.04, band of the tilted states excluded); disc sums at stored nodes and against the DOP853 marcher pass bars written first; five distinct mutated recursions (16 mutant runs) fail by 4 to 8 orders over the bars; estimator controls pass; one precision control (the 50-digit run) is the finding of row "Arithmetic and M". Section 7. | | pass |
| Not done | Exact-arithmetic discs at the valley points (marched data carry a 1e-13 floor) and at M above 384; the M-converged low-D radius; a Padé analysis; valley discs below the closing in the tilted chart (section 9). | | |

## 1. What each number is

| name | meaning | kind |
|---|---|---|
| R | radius of the disc of hp's fields (p, m, a, c on the tau grid, order K = 300) about the real point x_a. Headline: the two-term recurrence y_{k+1} = a y_k − b y_{k−1}, least squares over orders K/2 to K and the eight tau columns with the largest terms, per field; R = b^{−1/2}; the smallest of the four fields. | **estimator**, not a bound |
| φ | the same fit: conjugate roots r e^{±iφ} put the singularities at R e^{∓iφ} from x_a; φ = π/2 is ±i | estimator |
| sign flips | fraction of order steps at which the largest columns change sign; a pair at angle φ gives φ/π | estimator, cross-check of φ |
| R DS sup, R DS Hankel, R LS3 | Domb-Sykes (#1193, `e1lib.est_radius`) on the sup norm over the tau grid and the four fields, on the phase-free envelope √(sup(y_k² − y_{k+1} y_{k−1})) (exact for one pair), and the log-linear fit LS3, on orders K/2 to K | estimators; the spread of the four is the error bar quoted, **a spread over estimator choices** |
| the ratio test | the last one-step ratio is in the JSON (`fields[..].last`); not used: it scatters by 48% over 20 orders on a synthetic pair (section 7.3) | estimator, rejected |
| g | min over θ of c(x_a, θ) − x_a at the disc's point | measured on the stored or marched node |
| d_strip | √(x_a² + x_c²): distance from x_a to the center series' imaginary-x singularity at ± i x_c (x_c: #1193 Domb-Sykes) | #1193's estimator |
| d_valley | \|x_v − x_a\|, x_v from #1193's marching (D 4 to 3.045). For D 3.0425 and 3.04 the valley is not an x (below the closing the band meets x = c); dh610's ξ of the tilted chart is used as an approximation | measured / approximate |
| κ, η₀ | κ = d²c/dθ² at the minimum (three-point difference); η₀ = √(2g/κ): where the quadratic model of c − x about θ* vanishes on the imaginary θ axis | inferred (a local model) |
| β_c | decay rate of the harmonics of c at the point, fitted between 10% and 60% of the usable range | fit; the half width of the θ-strip where c is analytic |
| exact | the same recursion in mpmath, 50 digits, on the stored double-double node (hi + lo), the collocation matrix D built in mpmath, omega from the stored Δ (hi + lo) | the same estimator on near-exact coefficients; K 200 to 260 |
| fits | the two-term fit's design matrix has condition number 1.06 to 1.15; Domb-Sykes 1.06e3; LS3 5.79e4 (`results/cond_check.txt`). AGENTS.md's rule on `la.py` concerns conditions of 1e14 and above | |

## 2. Inputs, and where hp's Taylor coefficients come from

hp's Taylor coefficients: the Python driver only calls the Rust kernel (`hp/src/model.rs`, `taylor_coeffs_fields` at line 761; `taylor_coeffs_cols` at 845 gives the same bits on the f64 lanes). I could not build hp, so I **reproduced the recursion in numpy** (`scripts/disc.py`, `coeffs`) in the scaled variable x = x_a + λ s, and tied it to hp by the planted control of section 7: chained along hp's own stored plans it returns hp's stored nodes. `hp/taylor_mp_check.py` holds an mpmath statement of the same recursion for form S; it needs hpkernel and was not run. `scripts/mp_disc.py` is my own mpmath statement (it shares my transcription of the recursion with the numpy code, not the arithmetic).

| D | file | M | tilted chart | x_c (#1193) | x_v | nodes used |
|---|---|---|---|---|---|---|
| 4 | `hp/data/lowD_states/d4hm_p1_D4.0000_M128.npz` | 128 | no | 1.454e-2 | 0.12544 | 0.01, 0.02 stored; 0.005 marched back from 0.01 (D 4 has no node there); x_v marched from 0.1 |
| 3.1 | `lowDhm_x0.000313-0.95_D3.1000_M320.npz` | 320 | no | 6.046e-4 | 0.020405 | 0.005, 0.01, 0.02 stored; x_v marched from 0.02 |
| 3.05 | `lowDhm_x0.000157-0.975_D3.0500_M384.npz` | 384 | no | 3.045e-4 | 0.015035 | stored 0.005, 0.01, 0.02; x_v marched from 0.01 |
| 3.045 | `~/out1193/data/raw_T82/lowDhm_x0.000157-0.975_D3.0450_M384.npz` | 384 | no | 2.671e-4 | 0.014458 | same |
| 3.0425 | `~/out1193/data/raw_I1153/pilot/pilot_D3.0425_M320.npz` | 320 | yes | 2.871e-4 | not an x (ξ 0.014023) | stored 0.005, 0.01, 0.02 (the band's ends are x-chart curves); ladder points marched in x |
| 3.04 | `.../p5s_D3.0400_M320.npz` | 320 | yes | 2.890e-4 | not an x (ξ 0.013703) | same |

Marching to a non-stored x_a: `scripts/states.py`, #1193's DOP853 marcher (rtol 1e-12), which reproduces the next stored node to 2.7e-10 at worst (#1193 section 6.4). For D below the closing the band meets x = c, so the "valley" disc is replaced by a ladder: marched points on the left (from node 0.01) and right (from node 0.02) where the gap is 1e-3, 5e-4, 3e-4, 2e-4, 1.5e-4 (those reachable), at all D from 3.05 down.
D 3.035 and 3.030 are not in the raw-data repository (as in #1193) and are skipped. Orders: K = 300 (200 to 260 in the 50-digit runs); the scale λ is chosen so that the scaled radius is about 1 (two passes of the same fit).

## 3. Steps 1 and 2: radii, direction, and what limits each disc

### 3.1 Per D and x_a (`tables/A1_radii.md`, from `results/discs_*.json`)

| D | M | x_a | how | g = min c − x_a | R (two-term, field) | R DS sup (K/2..K) | R DS Hankel | R LS3 | spread of the four (max/min) | φ (rad) | sign flips per order | R·ω/g | R·M·ω/g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.0000 | 128 | 0.005000 (x = 0, see text) | marched | 1.033e-01 | 5.000e-03 (m) | 5.000e-03 | 4.999e-03 | 5.000e-03 | 1.00 | 3.142 | 1.00 | 0.088 | 11.3 |
| 4.0000 | 128 | 0.010000 (x = 0, see text) | stored | 9.858e-02 | 1.000e-02 (c) | 1.000e-02 | 9.999e-03 | 1.000e-02 | 1.00 | 3.142 | 1.00 | 0.185 | 23.7 |
| 4.0000 | 128 | 0.020000 | stored | 8.963e-02 | 1.577e-02 (m) | 1.647e-02 | 1.629e-02 | 1.607e-02 | 1.04 | 1.432 | 0.45 | 0.321 | 41.1 |
| 4.0000 | 128 | 0.125443 | marched | 4.260e-02 | 5.870e-03 (c) | 5.874e-03 | 5.882e-03 | 5.928e-03 | 1.01 | 1.577 | 0.50 | 0.251 | 32.2 |
| 3.1000 | 320 | 0.005000 | stored | 1.289e-02 | 7.209e-04 (m) | 6.976e-04 | 6.977e-04 | 7.212e-04 | 1.03 | 1.516 | 0.48 | 0.127 | 40.6 |
| 3.1000 | 320 | 0.010000 | stored | 8.407e-03 | 4.712e-04 (p) | 4.512e-04 | 4.525e-04 | 4.701e-04 | 1.04 | 1.516 | 0.48 | 0.127 | 40.6 |
| 3.1000 | 320 | 0.020000 | stored | 2.847e-03 | 1.662e-04 (a) | 1.694e-04 | 1.683e-04 | 1.722e-04 | 1.04 | 1.570 | 0.50 | 0.132 | 42.3 |
| 3.1000 | 320 | 0.020405 | marched | 2.834e-03 | 1.319e-04 (c) | 1.429e-04 | 1.434e-04 | 1.450e-04 | 1.10 | 1.571 | 0.50 | 0.105 | 33.7 |
| 3.0500 | 384 | 0.005000 | stored | 7.456e-03 | 3.136e-04 (p) | 3.100e-04 | 3.110e-04 | 3.186e-04 | 1.03 | 1.538 | 0.49 | 0.106 | 40.8 |
| 3.0500 | 384 | 0.010000 | stored | 2.962e-03 | 1.265e-04 (p) | 1.270e-04 | 1.267e-04 | 1.286e-04 | 1.02 | 1.536 | 0.49 | 0.108 | 41.5 |
| 3.0500 | 384 | 0.020000 | stored | 7.455e-03 | 3.187e-04 (a) | 3.815e-04 | 3.796e-04 | 3.366e-04 | 1.20 | 1.720 | 0.56 | 0.108 | 41.5 |
| 3.0500 | 384 | 0.015035 | marched | 3.812e-04 | 1.534e-05 (p) | 1.577e-05 | 1.568e-05 | 1.648e-05 | 1.07 | 1.572 | 0.50 | 0.102 | 39.1 |
| 3.0450 | 384 | 0.005000 | stored | 6.849e-03 | 2.803e-04 (p) | 2.814e-04 | 2.809e-04 | 2.876e-04 | 1.03 | 1.530 | 0.49 | 0.105 | 40.4 |
| 3.0450 | 384 | 0.010000 | stored | 2.356e-03 | 1.004e-04 (a) | 9.959e-05 | 1.004e-04 | 1.008e-04 | 1.01 | 1.543 | 0.49 | 0.109 | 42.0 |
| 3.0450 | 384 | 0.020000 | stored | 1.081e-02 | 4.701e-04 (a) | 5.793e-04 | 5.807e-04 | 4.999e-04 | 1.24 | 1.777 | 0.57 | 0.112 | 42.9 |
| 3.0450 | 384 | 0.014458 | marched | 1.060e-04 | 4.638e-06 (p) | 4.509e-06 | 4.639e-06 | 4.758e-06 | 1.06 | 1.571 | 0.50 | 0.112 | 43.1 |
| 3.0425 | 320 | 0.005000 | stored | 6.537e-03 | 2.847e-04 (p) | 2.813e-04 | 2.830e-04 | 2.976e-04 | 1.06 | 1.534 | 0.49 | 0.113 | 36.1 |
| 3.0425 | 320 | 0.010000 | stored | 2.045e-03 | 9.031e-05 (p) | 8.937e-05 | 8.876e-05 | 9.408e-05 | 1.06 | 1.538 | 0.49 | 0.114 | 36.6 |
| 3.0425 | 320 | 0.020000 | stored | 1.300e-02 | 6.292e-04 (a) | 7.846e-04 | 7.770e-04 | 6.768e-04 | 1.25 | 1.814 | 0.59 | 0.125 | 40.1 |
| 3.0400 | 320 | 0.005000 | stored | 6.219e-03 | 2.745e-04 (p) | 2.723e-04 | 2.743e-04 | 2.868e-04 | 1.05 | 1.531 | 0.49 | 0.115 | 36.9 |
| 3.0400 | 320 | 0.010000 | stored | 1.729e-03 | 7.728e-05 (p) | 7.587e-05 | 7.625e-05 | 8.059e-05 | 1.06 | 1.537 | 0.49 | 0.117 | 37.4 |
| 3.0400 | 320 | 0.020000 | stored | 1.555e-02 | 7.797e-04 (a) | 9.319e-04 | 9.344e-04 | 8.019e-04 | 1.20 | 1.851 | 0.60 | 0.131 | 41.9 |

"x = 0": the disc about x_a = 0.005 and 0.01 at D 4 returns R = x_a, φ = π, sign flips 1.00: the equations' regular singular point x = 0. The solution is even in x and regular there; the mode is excited at the 1e-16 level (its constant amplitude in the sequence is 1.6e-16 in float64 and 6.5e-17 in longdouble arithmetic on the double-double data, which still use the float64 matrix D; `scratch/dbg2.py`). In the 50-digit runs (D built exactly) it still dominates at D 3.7, M 80 and 96. It says R ≥ x_a, nothing more.

### 3.2 What limits each disc (`tables/A2_limits.md`)

| D | x_a | R | d_strip = √(x_a² + x_c²) | R / d_strip | d_valley = \|x_v − x_a\| | R / d_valley | limited by | strip β_c of the node | η₀ = √(2g/κ) | η₀ / β_c |
|---|---|---|---|---|---|---|---|---|---|---|
| 4.0000 | 0.005000 | 5.000e-03 | 1.538e-02 | 3.3e-01 | 1.204e-01 | 4.2e-02 | x = 0 (equations' regular singular point): R >= x_a | 0.166 | 1.134 | 6.84 |
| 4.0000 | 0.010000 | 1.000e-02 | 1.765e-02 | 5.7e-01 | 1.154e-01 | 8.7e-02 | x = 0 (equations' regular singular point): R >= x_a | 0.171 | 1.106 | 6.48 |
| 4.0000 | 0.020000 | 1.577e-02 | 2.473e-02 | 6.4e-01 | 1.054e-01 | 1.5e-01 | strip singularity not excluded (R/d_strip >= 0.5) | 0.191 | 1.046 | 5.47 |
| 4.0000 | 0.125443 | 5.870e-03 | 1.263e-01 | 4.6e-02 | 0 (at the valley) | - | neither: local, R ∝ g | 0.425 | 0.618 | 1.45 |
| 3.1000 | 0.005000 | 7.209e-04 | 5.036e-03 | 1.4e-01 | 1.541e-02 | 4.7e-02 | neither: local, R ∝ g | 0.067 | 0.898 | 13.35 |
| 3.1000 | 0.010000 | 4.712e-04 | 1.002e-02 | 4.7e-02 | 1.041e-02 | 4.5e-02 | neither: local, R ∝ g | 0.075 | 0.705 | 9.37 |
| 3.1000 | 0.020000 | 1.662e-04 | 2.001e-02 | 8.3e-03 | 4.051e-04 | 4.1e-01 | neither: local, R ∝ g | 0.132 | 0.314 | 2.37 |
| 3.1000 | 0.020405 | 1.319e-04 | 2.041e-02 | 6.5e-03 | 0 (at the valley) | - | neither: local, R ∝ g | 0.138 | 0.307 | 2.22 |
| 3.0500 | 0.005000 | 3.136e-04 | 5.009e-03 | 6.3e-02 | 1.004e-02 | 3.1e-02 | neither: local, R ∝ g | 0.050 | 0.782 | 15.75 |
| 3.0500 | 0.010000 | 1.265e-04 | 1.000e-02 | 1.3e-02 | 5.035e-03 | 2.5e-02 | neither: local, R ∝ g | 0.062 | 0.465 | 7.45 |
| 3.0500 | 0.020000 | 3.187e-04 | 2.000e-02 | 1.6e-02 | 4.965e-03 | 6.4e-02 | neither: local, R ∝ g | 0.040 | 0.369 | 9.34 |
| 3.0500 | 0.015035 | 1.534e-05 | 1.504e-02 | 1.0e-03 | 0 (at the valley) | - | neither: local, R ∝ g | 0.103 | 0.122 | 1.19 |
| 3.0450 | 0.005000 | 2.803e-04 | 5.007e-03 | 5.6e-02 | 9.458e-03 | 3.0e-02 | neither: local, R ∝ g | 0.049 | 0.761 | 15.54 |
| 3.0450 | 0.010000 | 1.004e-04 | 1.000e-02 | 1.0e-02 | 4.458e-03 | 2.3e-02 | neither: local, R ∝ g | 0.061 | 0.418 | 6.81 |
| 3.0450 | 0.020000 | 4.701e-04 | 2.000e-02 | 2.4e-02 | 5.542e-03 | 8.5e-02 | neither: local, R ∝ g | 0.031 | 0.423 | 13.81 |
| 3.0450 | 0.014458 | 4.638e-06 | 1.446e-02 | 3.2e-04 | 0 (at the valley) | - | neither: local, R ∝ g | 0.099 | 0.065 | 0.66 |
| 3.0425 | 0.005000 | 2.847e-04 | 5.008e-03 | 5.7e-02 | 9.023e-03 (≈, dh610's ξ) | 3.2e-02 | neither: local, R ∝ g | 0.050 | 0.750 | 14.97 |
| 3.0425 | 0.010000 | 9.031e-05 | 1.000e-02 | 9.0e-03 | 4.023e-03 (≈, dh610's ξ) | 2.2e-02 | neither: local, R ∝ g | 0.064 | 0.391 | 6.13 |
| 3.0425 | 0.020000 | 6.292e-04 | 2.000e-02 | 3.1e-02 | 5.977e-03 (≈, dh610's ξ) | 1.1e-01 | neither: local, R ∝ g | 0.032 | 0.455 | 14.43 |
| 3.0400 | 0.005000 | 2.745e-04 | 5.008e-03 | 5.5e-02 | 8.703e-03 (≈, dh610's ξ) | 3.2e-02 | neither: local, R ∝ g | 0.049 | 0.737 | 15.03 |
| 3.0400 | 0.010000 | 7.728e-05 | 1.000e-02 | 7.7e-03 | 3.703e-03 (≈, dh610's ξ) | 2.1e-02 | neither: local, R ∝ g | 0.063 | 0.360 | 5.70 |
| 3.0400 | 0.020000 | 7.797e-04 | 2.000e-02 | 3.9e-02 | 6.297e-03 (≈, dh610's ξ) | 1.2e-01 | neither: local, R ∝ g | 0.031 | 0.492 | 15.85 |

At every low-D disc R is 10 to 1000 times smaller than d_strip, and R is not toward the valley (the pair sits at ±i, the valley is on the real axis). #1193 section 3.3's remark that a real-axis disc is "limited by [the strip singularity] only to √(x_a² + x_c²) ≥ x_a" is an upper limit on R and is true; but the discs are 10 to 1000 times below it, so it is not what hp's marching faces. Section 6 shows hp's own plan steps follow R.

### 3.3 The gap ladder at D 3.045 and 3.04 (`tables/B_ladder.md`; all D in `tables/B_ladder.md`)

| D | side | g | x_a | R | φ | sign flips | R·ω/g |
|---|---|---|---|---|---|---|---|
| 3.0450 | left | 1.0e-03 | 0.011896 | 3.378e-05 | 1.557 | 0.50 | 0.087 |
| 3.0450 | left | 5.0e-04 | 0.012839 | 1.730e-05 | 1.557 | 0.49 | 0.089 |
| 3.0450 | left | 3.0e-04 | 0.013353 | 1.068e-05 | 1.560 | 0.50 | 0.091 |
| 3.0450 | left | 2.0e-04 | 0.013704 | 8.135e-06 | 1.562 | 0.50 | 0.104 |
| 3.0450 | left | 1.5e-04 | 0.013951 | 5.872e-06 | 1.565 | 0.50 | 0.101 |
| 3.0450 | right | 1.0e-03 | 0.016439 | 3.432e-05 | 1.607 | 0.51 | 0.088 |
| 3.0450 | right | 5.0e-04 | 0.015827 | 1.928e-05 | 1.596 | 0.51 | 0.099 |
| 3.0450 | right | 3.0e-04 | 0.015443 | 1.084e-05 | 1.585 | 0.50 | 0.093 |
| 3.0450 | right | 2.0e-04 | 0.015156 | 7.455e-06 | 1.584 | 0.50 | 0.096 |
| 3.0450 | right | 1.5e-04 | 0.014944 | 5.808e-06 | 1.578 | 0.50 | 0.099 |
| 3.0400 | left | 1.0e-03 | 0.010985 | 3.953e-05 | 1.548 | 0.50 | 0.103 |
| 3.0400 | left | 5.0e-04 | 0.011776 | 2.248e-05 | 1.547 | 0.50 | 0.117 |
| 3.0400 | left | 3.0e-04 | 0.012148 | 1.350e-05 | 1.549 | 0.49 | 0.118 |
| 3.0400 | left | 2.0e-04 | 0.012358 | 9.043e-06 | 1.553 | 0.50 | 0.118 |
| 3.0400 | left | 1.5e-04 | 0.012470 | 7.035e-06 | 1.553 | 0.50 | 0.123 |
| 3.0400 | right | 1.0e-03 | 0.015979 | 4.057e-05 | 1.623 | 0.51 | 0.106 |
| 3.0400 | right | 5.0e-04 | 0.015526 | 2.129e-05 | 1.610 | 0.51 | 0.111 |
| 3.0400 | right | 3.0e-04 | 0.015287 | 1.302e-05 | 1.602 | 0.51 | 0.113 |
| 3.0400 | right | 2.0e-04 | 0.015144 | 9.885e-06 | 1.603 | 0.51 | 0.129 |
| 3.0400 | right | 1.5e-04 | 0.015064 | 7.714e-06 | 1.600 | 0.51 | 0.134 |

R follows the gap over a factor 10 in g (D 3.045 left side: g 1e-3 to 1.5e-4, R 3.38e-5 to 5.87e-6). Over all 52 low-D discs:

```
n 52  R*omega*M/g: median 37.6, min 32.8, max 43.1, std 3.0; R*omega/g: median 0.110 min 0.085 max 0.134
phi over 52 low-D discs (D <= 3.1, pairs): median 1.565 min 1.516 max 1.851; |phi - pi/2| median 0.024 max 0.280
```

## 4. What fixes R: M and arithmetic

### 4.1 Float64 radii fall as 1/M (`tables/C_mdep_f64.md`, from `scripts/mdep.py`)

| state | M | x_a | R | φ | R·M | R·M·ω/g | note |
|---|---|---|---|---|---|---|---|
| D4 M48 | 48 | 0.020 | 2.048e-02 | 1.405 | 0.9830 | 20.0 |  |
| D4 M96 | 96 | 0.020 | 2.107e-02 | 1.384 | 2.0231 | 41.2 |  |
| D4 M128 | 128 | 0.020 | 1.577e-02 | 1.432 | 2.0191 | 41.1 |  |
| D3.7 M80 | 80 | 0.010 | 1.001e-02 | 3.142 | 0.8006 | 21.6 | x = 0 |
| D3.7 M80 | 80 | 0.020 | 1.675e-02 | 1.353 | 1.3403 | 41.4 |  |
| D3.7 M96 | 96 | 0.010 | 1.001e-02 | 3.142 | 0.9607 | 25.9 | x = 0 |
| D3.7 M96 | 96 | 0.020 | 1.392e-02 | 1.390 | 1.3366 | 41.3 |  |
| D3.7 M128 | 128 | 0.010 | 1.001e-02 | 3.142 | 1.2807 | 34.5 | x = 0 |
| D3.7 M128 | 128 | 0.020 | 1.042e-02 | 1.435 | 1.3336 | 41.2 |  |
| D3.7 M160 | 160 | 0.010 | 9.450e-03 | 1.450 | 1.5119 | 40.7 |  |
| D3.7 M160 | 160 | 0.020 | 8.242e-03 | 1.467 | 1.3186 | 40.8 |  |
| D3.7 M192 | 192 | 0.010 | 7.846e-03 | 1.467 | 1.5064 | 40.6 |  |
| D3.7 M192 | 192 | 0.020 | 6.828e-03 | 1.479 | 1.3110 | 40.5 |  |
| D3.7 M256 | 256 | 0.010 | 5.846e-03 | 1.493 | 1.4966 | 40.3 |  |
| D3.7 M256 | 256 | 0.020 | 5.093e-03 | 1.499 | 1.3037 | 40.3 |  |
| D3.05 M256 | 256 | 0.005 | 4.711e-04 | 1.513 | 0.1206 | 40.9 |  |
| D3.05 M256 | 256 | 0.010 | 1.918e-04 | 1.523 | 0.0491 | 41.9 |  |
| D3.05 M256 | 256 | 0.020 | 4.758e-04 | 1.789 | 0.1218 | 41.3 |  |
| D3.05 M320 | 320 | 0.005 | 3.745e-04 | 1.522 | 0.1198 | 40.6 |  |
| D3.05 M320 | 320 | 0.010 | 1.497e-04 | 1.513 | 0.0479 | 40.9 |  |
| D3.05 M320 | 320 | 0.020 | 3.832e-04 | 1.748 | 0.1226 | 41.6 |  |
| D3.05 M384 | 384 | 0.005 | 3.136e-04 | 1.538 | 0.1204 | 40.8 |  |
| D3.05 M384 | 384 | 0.010 | 1.265e-04 | 1.536 | 0.0486 | 41.5 |  |
| D3.05 M384 | 384 | 0.020 | 3.187e-04 | 1.720 | 0.1224 | 41.5 |  |
| D3.045 M320 | 320 | 0.005 | 3.394e-04 | 1.527 | 0.1086 | 40.7 |  |
| D3.045 M320 | 320 | 0.010 | 1.186e-04 | 1.534 | 0.0380 | 41.4 |  |
| D3.045 M320 | 320 | 0.020 | 5.344e-04 | 1.799 | 0.1710 | 40.6 |  |
| D3.045 M384 | 384 | 0.005 | 2.803e-04 | 1.530 | 0.1076 | 40.4 |  |
| D3.045 M384 | 384 | 0.010 | 1.004e-04 | 1.543 | 0.0385 | 42.0 |  |
| D3.045 M384 | 384 | 0.020 | 4.701e-04 | 1.777 | 0.1805 | 42.9 |  |

D 3.05 at x_a 0.01: R·M = 0.0491, 0.0479, 0.0486 (M 256, 320, 384). D 3.7 at x_a 0.02: R·M = 1.337, 1.334, 1.319, 1.311, 1.304 at M 96, 128, 160, 192, 256. In terms of the gap, R·M·ω/g = 40.3 to 42.9 at all 26 rows of the list with M ≥ 80 that are not limited by x = 0 (D 3.7, 3.05, 3.045, and D 4 at x_a 0.02); it is 20.0 at D 4, M 48 (`results/cond_check.txt`). Cutting the data to harmonics ≤ 100, 60 or 40 on the M 384 grid leaves R·M·ω/g at 43.0 to 43.3 (D 3.05, x_a 0.01, `scratch/dbg3.py`), noise of 1e-14, 1e-12, 1e-10, 1e-8 relative lowers it to 42.8, 40.0, 32.2, 26.9; changing the arithmetic from float64 to longdouble moves R by 0.05% (`scratch/explore5.py`, `explore6.py`).

### 4.2 Exact arithmetic (`tables/D_exact.md`, from `scripts/mp_disc.py`, 50 digits)

| state | M | x_a | g | K | digits | R exact, field c | φ exact (c) | R exact, range over p, m, a, c | R float64 (c; same K and scale) | R exact / R float64 (c) | R_exact·M·ω/g (c) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D3.045_M384_x0.01_K200 | 384 | 0.010 | 2.356e-03 | 200 | 50 | 1.316e-04 | 1.518 | 1.316e-04 .. 1.471e-04 | 1.023e-04 | 1.29 | 55.1 |
| D3.0812_M192_K220 | 192 | 0.010 | 6.454e-03 | 220 | 50 | 8.901e-04 | 1.461 | 8.895e-04 .. 8.901e-04 | 5.727e-04 | 1.55 | 62.1 |
| D3.0812_M256_K220 | 256 | 0.010 | 6.454e-03 | 220 | 50 | 5.854e-04 | 1.526 | 5.334e-04 .. 6.170e-04 | 4.231e-04 | 1.38 | 54.4 |
| D3.0812_M320_K220 | 320 | 0.010 | 6.454e-03 | 220 | 50 | 5.009e-04 | 1.511 | 4.329e-04 .. 5.016e-04 | 3.365e-04 | 1.49 | 58.2 |
| D3.1_M320_x0.02_K220 | 320 | 0.020 | 2.847e-03 | 220 | 50 | 2.744e-04 | 1.550 | 2.732e-04 .. 2.745e-04 | 1.593e-04 | 1.72 | 69.9 |
| D3.7_M80_K220 | 80 | 0.020 | 5.864e-02 | 220 | 50 | 2.001e-02 (x = 0) | 3.142 | 2.001e-02 .. 2.001e-02 | 1.782e-02 | 1.12 | 49.5 |
| D3.7_M96_K260 | 96 | 0.020 | 5.865e-02 | 260 | 50 | 2.001e-02 (x = 0) | 3.142 | 2.001e-02 .. 4.396e-02 | 1.562e-02 | 1.28 | 59.4 |
| D3.7_M128_K220 | 128 | 0.020 | 5.864e-02 | 220 | 50 | 1.906e-02 | 1.322 | 1.900e-02 .. 1.908e-02 | 1.188e-02 | 1.60 | 75.4 |
| D3.7_M192_K200 | 192 | 0.020 | 5.864e-02 | 200 | 50 | 9.068e-03 | 1.455 | 9.064e-03 .. 9.077e-03 | 7.191e-03 | 1.26 | 53.8 |
| D3.7_M256_K200 | 256 | 0.020 | 5.864e-02 | 200 | 50 | 8.774e-03 | 1.455 | 8.764e-03 .. 8.779e-03 | 5.413e-03 | 1.62 | 69.5 |

The four fields agree to 0.5% in six of the ten rows (a clean pair); at D 3.0812, M 256 and 320 they differ by up to 15%, at D 3.045, M 384 field p is 12% above the other three, and at D 3.7, M 96 (x = 0) by a factor 2.2. "x = 0": at D 3.7, M 80 and 96 the exact series is dominated by x = 0, so R ≥ x_a there. The float64 value in this table uses the same K and scale as the exact run; the headline float64 radii of section 3 use K = 300 and the pipeline's own scale, so they differ from these by up to 6% (D 3.7 M 256: 5.09e-3 against 5.41e-3).

The exact radius is 1.26 to 1.72 times the float64 one (eight clean rows). It decreases with M and flattens at D 3.7 (from M 192), so the float64 1/M law is the rounding floor acting on the discrete system, not the solution's radius. At low D (D 3.0812) it has not flattened by M 320.

### 4.3 The float64 coefficients are noise beyond order 5 to 10 (`tables/D2_coeff_agreement.md`)

| state | order k | sup\|c_k\| exact | sup\|c_k\| float64 | relative difference (sup over θ, max over fields) |
|---|---|---|---|---|
| D3.045_M384_x0.01_K200_dps50 | 5 | 7.19e-09 | 7.19e-09 | 5.5e-04 |
| D3.045_M384_x0.01_K200_dps50 | 10 | 1.04e-13 | 1.51e-13 | 7.4e+04 |
| D3.045_M384_x0.01_K200_dps50 | 20 | 5.57e-13 | 6.64e-08 | 1.6e+05 |
| D3.045_M384_x0.01_K200_dps50 | 40 | 7.66e-08 | 3.73e-02 | 5.2e+05 |
| D3.045_M384_x0.01_K200_dps50 | 80 | 8.88e-06 | 1.60e+06 | 1.8e+11 |
| D3.045_M384_x0.01_K200_dps50 | 120 | 8.90e-04 | 3.52e+11 | 5.5e+16 |
| D3.045_M384_x0.01_K200_dps50 | 200 | 2.30e+00 | 4.95e+24 | 3.1e+26 |
| D3.1_M320_x0.02_K220_dps50 | 5 | 5.71e-10 | 5.71e-10 | 8.8e-03 |
| D3.1_M320_x0.02_K220_dps50 | 10 | 2.59e-16 | 1.25e-13 | 5.6e+05 |
| D3.1_M320_x0.02_K220_dps50 | 20 | 1.40e-15 | 5.09e-09 | 6.0e+06 |
| D3.1_M320_x0.02_K220_dps50 | 40 | 1.09e-13 | 2.70e-05 | 3.3e+08 |
| D3.1_M320_x0.02_K220_dps50 | 80 | 1.01e-18 | 9.32e-02 | 1.1e+17 |
| D3.1_M320_x0.02_K220_dps50 | 120 | 1.61e-22 | 2.37e+00 | 3.7e+24 |
| D3.1_M320_x0.02_K220_dps50 | 200 | 4.00e-33 | 2.16e+05 | 2.7e+39 |
| D3.7_M256_K200_dps50 | 5 | 4.94e-03 | 4.94e-03 | 8.9e-06 |
| D3.7_M256_K200_dps50 | 10 | 2.75e-03 | 2.75e-03 | 3.9e+01 |
| D3.7_M256_K200_dps50 | 20 | 1.58e-03 | 8.19e+06 | 6.9e+12 |
| D3.7_M256_K200_dps50 | 40 | 2.41e+11 | 2.44e+24 | 1.0e+13 |
| D3.7_M256_K200_dps50 | 80 | 4.99e+34 | 1.02e+55 | 4.8e+20 |
| D3.7_M256_K200_dps50 | 120 | 1.71e+55 | 3.10e+83 | 3.8e+30 |
| D3.7_M256_K200_dps50 | 200 | 1.18e+95 | 6.19e+142 | 5.3e+47 |

The chain control of section 7 still passes at 1e-13 because the steps are short and the terms at these orders are far below the node values.

## 5. Step 3: z − c² for complex θ (`tables/E_ctheta.md` for all D; here D 3.1, 3.045, 3.04)

At x = x_a + f R e^{iφ} (f = 0.5: the Taylor sum there agrees with the marcher to 4.4e-10 at worst, section 7.2; the singularity itself is not summed) the harmonics of c are summed and cut at their noise floor; they define c(x, θ) for complex θ only inside the strip where the harmonic series converges, the "evaluable range". Within it I search the grid and Newton for zeros of x − c. Newton found none.

| D | point | x_a | g | R | η₀ = √(2g/κ) | β_c at f = 0.5 | evaluable \|Im θ\| ≤ | min \|x − c\| / g in range (f = 0.5, +φ) | model 1 − (range/η₀)² | zeros in range | min \|x + c\| / g |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | node 0.005 | 0.005000 | 1.29e-02 | 7.21e-04 | 0.898 | 0.078 | 0.050 | 0.995 | 0.997 | 0 | 1.8 |
| 3.1 | node 0.01 | 0.010000 | 8.41e-03 | 4.71e-04 | 0.705 | 0.082 | 0.058 | 0.991 | 0.993 | 0 | 3.4 |
| 3.1 | node 0.02 | 0.020000 | 2.85e-03 | 1.66e-04 | 0.314 | 0.136 | 0.067 | 0.949 | 0.955 | 0 | 15.0 |
| 3.1 | valley | 0.020405 | 2.83e-03 | 1.32e-04 | 0.307 | 0.141 | 0.066 | 0.947 | 0.954 | 0 | 15.3 |
| 3.045 | node 0.005 | 0.005000 | 6.85e-03 | 2.80e-04 | 0.761 | 0.055 | 0.038 | 0.996 | 0.998 | 0 | 2.5 |
| 3.045 | node 0.01 | 0.010000 | 2.36e-03 | 1.00e-04 | 0.418 | 0.064 | 0.047 | 0.983 | 0.987 | 0 | 9.5 |
| 3.045 | node 0.02 | 0.020000 | 1.08e-02 | 4.70e-04 | 0.423 | 0.026 | 0.023 | 0.977 | 0.997 | 0 | 4.7 |
| 3.045 | valley | 0.014458 | 1.06e-04 | 4.64e-06 | 0.065 | 0.099 | 0.041 | 0.623 | 0.615 | 0 | 273.3 |
| 3.045 | left gap 1.0e-03 | 0.011896 | 1.00e-03 | 3.38e-05 | 0.249 | 0.073 | 0.046 | 0.963 | 0.965 | 0 | 24.8 |
| 3.045 | left gap 5.0e-04 | 0.012839 | 5.00e-04 | 1.73e-05 | 0.164 | 0.081 | 0.045 | 0.923 | 0.926 | 0 | 52.3 |
| 3.045 | left gap 3.0e-04 | 0.013353 | 3.00e-04 | 1.07e-05 | 0.122 | 0.086 | 0.043 | 0.872 | 0.874 | 0 | 89.9 |
| 3.045 | left gap 2.0e-04 | 0.013704 | 2.00e-04 | 8.14e-06 | 0.096 | 0.090 | 0.042 | 0.810 | 0.808 | 0 | 137.9 |
| 3.045 | left gap 1.5e-04 | 0.013951 | 1.50e-04 | 5.87e-06 | 0.081 | 0.093 | 0.041 | 0.742 | 0.740 | 0 | 186.8 |
| 3.045 | right gap 1.0e-03 | 0.016439 | 1.00e-03 | 3.43e-05 | 0.166 | 0.083 | 0.046 | 0.916 | 0.922 | 0 | 33.8 |
| 3.045 | right gap 5.0e-04 | 0.015827 | 5.00e-04 | 1.93e-05 | 0.124 | 0.093 | 0.045 | 0.870 | 0.871 | 0 | 64.2 |
| 3.045 | right gap 3.0e-04 | 0.015443 | 3.00e-04 | 1.08e-05 | 0.100 | 0.098 | 0.043 | 0.807 | 0.812 | 0 | 103.8 |
| 3.045 | right gap 2.0e-04 | 0.015156 | 2.00e-04 | 7.46e-06 | 0.084 | 0.100 | 0.042 | 0.741 | 0.747 | 0 | 152.3 |
| 3.045 | right gap 1.5e-04 | 0.014944 | 1.50e-04 | 5.81e-06 | 0.074 | 0.101 | 0.041 | 0.687 | 0.686 | 0 | 199.9 |
| 3.04 | node 0.005 | 0.005000 | 6.22e-03 | 2.75e-04 | 0.737 | 0.055 | 0.038 | 0.995 | 0.997 | 0 | 2.6 |
| 3.04 | node 0.01 | 0.010000 | 1.73e-03 | 7.73e-05 | 0.360 | 0.065 | 0.046 | 0.980 | 0.984 | 0 | 12.5 |
| 3.04 | node 0.02 | 0.020000 | 1.55e-02 | 7.80e-04 | 0.492 | 0.023 | 0.021 | 0.963 | 0.998 | 0 | 3.5 |
| 3.04 | left gap 1.0e-03 | 0.010985 | 1.00e-03 | 3.95e-05 | 0.261 | 0.070 | 0.045 | 0.966 | 0.970 | 0 | 22.9 |
| 3.04 | left gap 5.0e-04 | 0.011776 | 5.00e-04 | 2.25e-05 | 0.175 | 0.075 | 0.043 | 0.937 | 0.940 | 0 | 48.0 |
| 3.04 | left gap 3.0e-04 | 0.012148 | 3.00e-04 | 1.35e-05 | 0.131 | 0.078 | 0.041 | 0.896 | 0.901 | 0 | 81.9 |
| 3.04 | left gap 2.0e-04 | 0.012358 | 2.00e-04 | 9.04e-06 | 0.105 | 0.080 | 0.040 | 0.852 | 0.856 | 0 | 124.4 |
| 3.04 | left gap 1.5e-04 | 0.012470 | 1.50e-04 | 7.04e-06 | 0.090 | 0.082 | 0.039 | 0.809 | 0.812 | 0 | 167.1 |
| 3.04 | right gap 1.0e-03 | 0.015979 | 1.00e-03 | 4.06e-05 | 0.163 | 0.076 | 0.045 | 0.914 | 0.923 | 0 | 32.9 |
| 3.04 | right gap 5.0e-04 | 0.015526 | 5.00e-04 | 2.13e-05 | 0.120 | 0.086 | 0.043 | 0.864 | 0.871 | 0 | 63.0 |
| 3.04 | right gap 3.0e-04 | 0.015287 | 3.00e-04 | 1.30e-05 | 0.095 | 0.091 | 0.041 | 0.811 | 0.812 | 0 | 102.7 |
| 3.04 | right gap 2.0e-04 | 0.015144 | 2.00e-04 | 9.89e-06 | 0.079 | 0.094 | 0.040 | 0.743 | 0.742 | 0 | 152.2 |
| 3.04 | right gap 1.5e-04 | 0.015064 | 1.50e-04 | 7.71e-06 | 0.069 | 0.094 | 0.039 | 0.679 | 0.675 | 0 | 201.5 |

The evaluable range is 0.021 to 0.138 in |Im θ|; the complex sonic zero of the model sits at η₀ = √(2g/κ) from the real axis (θ* ± iη₀, θ* = 0.221 at the D 3.045 valley, κ = 0.0498). For g ≥ 1.5e-4 it is at η₀ ≥ 0.065, outside the evaluable range at D ≤ 3.1; it reaches the evaluable range only for g below about κ·0.04²/2 = 4e-5, i.e. within about 7e-4 in D of the closing at D 3.0431 (using #1193's slope of the gap, 0.057 per unit D). The singularity is not at that zero: R·ω/g is 0.11 whether η₀ is 0.065 or 0.9, and R does not follow η₀ (which goes as g^½/√κ).

## 6. hp's own plan against the radius (`tables_plan_vs_R.md`, `scripts/plan_vs_R.py`)

| D | x_a | hp plan step h at x_a (kt = 36) | R (float64, two-term) | h / R | R·ω/g | model check of step 3: 1 − (η_valid/η₀)² | measured min \|x − c\|/g |
|---|---|---|---|---|---|---|---|
| 3.1000 | 0.005000 (node 0.005) | 2.17e-04 | 7.21e-04 | 0.30 | 0.127 | 0.997 | 0.995 |
| 3.1000 | 0.010000 (node 0.01) | 1.52e-04 | 4.71e-04 | 0.32 | 0.127 | 0.993 | 0.991 |
| 3.1000 | 0.020000 (node 0.02) | 4.36e-05 | 1.66e-04 | 0.26 | 0.132 | 0.955 | 0.949 |
| 3.1000 | 0.020405 (valley) | 6.01e-05 | 1.32e-04 | 0.46 | 0.105 | 0.954 | 0.947 |
| 3.0500 | 0.005000 (node 0.005) | 7.74e-05 | 3.14e-04 | 0.25 | 0.106 | 0.998 | 0.996 |
| 3.0500 | 0.010000 (node 0.01) | 3.28e-05 | 1.27e-04 | 0.26 | 0.108 | 0.989 | 0.987 |
| 3.0500 | 0.020000 (node 0.02) | 8.58e-05 | 3.19e-04 | 0.27 | 0.108 | 0.992 | 0.979 |
| 3.0500 | 0.015035 (valley) | 5.58e-06 | 1.53e-05 | 0.36 | 0.102 | 0.863 | 0.859 |
| 3.0450 | 0.005000 (node 0.005) | 6.47e-05 | 2.80e-04 | 0.23 | 0.105 | 0.998 | 0.996 |
| 3.0450 | 0.010000 (node 0.01) | 2.13e-05 | 1.00e-04 | 0.21 | 0.109 | 0.987 | 0.983 |
| 3.0450 | 0.020000 (node 0.02) | 1.11e-04 | 4.70e-04 | 0.24 | 0.112 | 0.997 | 0.977 |
| 3.0450 | 0.014458 (valley) | 1.41e-06 | 4.64e-06 | 0.30 | 0.112 | 0.615 | 0.623 |
| 3.0450 | 0.013951 (left gap 1.5e-04) | 1.84e-06 | 5.87e-06 | 0.31 | 0.101 | 0.740 | 0.742 |
| 3.0450 | 0.014944 (right gap 1.5e-04) | 2.07e-06 | 5.81e-06 | 0.36 | 0.099 | 0.686 | 0.687 |
| 3.0425 | 0.005000 (node 0.005) | 1.76e-05 | 2.85e-04 | 0.06 | 0.113 | 0.997 | 0.995 |
| 3.0425 | 0.010000 (node 0.01) | 4.89e-06 | 9.03e-05 | 0.05 | 0.114 | 0.986 | 0.982 |
| 3.0425 | 0.020000 (node 0.02) | 4.19e-05 | 6.29e-04 | 0.07 | 0.125 | 0.997 | 0.970 |
| 3.0425 | 0.013114 (left gap 1.5e-04) | 5.07e-06 | 7.18e-06 | 0.71 | 0.124 | 0.782 | 0.780 |
| 3.0425 | 0.015105 (right gap 1.5e-04) | 4.36e-06 | 7.73e-06 | 0.56 | 0.133 | 0.677 | 0.682 |
| 3.0400 | 0.005000 (node 0.005) | 1.76e-05 | 2.75e-04 | 0.06 | 0.115 | 0.997 | 0.995 |
| 3.0400 | 0.010000 (node 0.01) | 4.89e-06 | 7.73e-05 | 0.06 | 0.117 | 0.984 | 0.980 |
| 3.0400 | 0.020000 (node 0.02) | 6.52e-05 | 7.80e-04 | 0.08 | 0.131 | 0.998 | 0.963 |
| 3.0400 | 0.012470 (left gap 1.5e-04) | 9.24e-06 | 7.04e-06 | 1.31 | 0.123 | 0.812 | 0.809 |
| 3.0400 | 0.015064 (right gap 1.5e-04) | 7.25e-06 | 7.71e-06 | 0.94 | 0.134 | 0.675 | 0.679 |

hp's stored plan (kt = 36, step tolerance 1e-30 in double-double, `notes/LOW_D.md`) has steps h = 0.21 to 0.46 R at D 3.1 to 3.045 over R from 1e-4 to 1e-6: hp's marching follows the same R ∝ g. The tilted plans (D 3.0425, 3.04) use steps 0.05 to 0.08 R at the nodes (shorter), and near the band the plan steps are along the warped curves, so those rows are not comparable. The step-3 model check (last two columns) agrees to 0.01 except at x_a = 0.02, where the evaluable range is only 0.02.

## 7. Controls (step 4)

### 7.1 Planted control, chain along hp's plan (`scripts/plan_check.py`, `results/plan_*.json`)

My order-36 float64 Taylor steps, chained along the stored `segs` of each node pair, against the stored next node (bar written first: 1e-9, the level of #1193's marcher check).

| state | segments | steps | worst relative error | bar |
|---|---|---|---|---|
| D 4, M 128 | 10 | 313 | 5.09e-15 | 1e-9 |
| D 3.1, M 320 | 18 | 555 | 1.12e-13 | 1e-9 |
| D 3.05, M 384 | 20 | 1368 | 1.29e-13 | 1e-9 |
| D 3.045, M 384 | 20 | 2328 | 1.43e-13 | 1e-9 |
| D 3.0425, M 320 (band excluded) | 19 | 1123 | 1.03e-13 | 1e-9 |
| D 3.04, M 320 (band excluded) | 19 | 1123 | 1.07e-13 | 1e-9 |

Mutated recursions (one wrong term; D 4 segments 0 to 2): n/2 → n 3.49e-1; (n−1) → n 1.31e-1; the λ p_θ,k−1 part of x p_θ dropped 1.47e-2; H/2 → H in the a equation 1.09e-1; the Σ W_j (k+1−j) p_{k+1−j} term dropped 4.60e-2. At D 3.045 (segments 4, 5): n/2 → n 3.10e-1, θ term 3.18e-2. All exceed the bar by 7 to 9 orders.
The tilted states' band segment (0.01 to 0.02) is excluded: its plan steps are on the warped curves and the x-chart chain meets x = c.

### 7.2 Planted control, disc sums (`scripts/planted_disc.py`, `results/planted_disc_*.json`)

Bars written before the run: sums at stored nodes with |t| ≤ 0.7 R: 1e-8; against the DOP853 marcher at |t| = 0.25 R: 1e-8, at 0.5 R: 1e-6; a node beyond R (1.3 to 2.5 R) must not agree.

| state | check | result |
|---|---|---|
| D 4, M 128 | disc about x_a = 0.02 (R 1.577e-2) summed at the stored node 0.01 (0.63 R) | 6.11e-15 (bar 1e-8) |
| D 4, M 128 | the same disc summed at the stored node 0.05 (1.90 R) | 4.5e78: diverges, as a series beyond its radius must |
| D 3.1, 3.045, 3.04 | discs at x_a 0.01 and 0.02, t = ±0.25 R and ±0.5 R, against the marcher | largest 1.9e-12 and 1.5e-10 (D 3.1), 1.7e-11 and 4.4e-10 (D 3.045), 1.3e-10 and 2.9e-10 (D 3.04) at 0.25 R and 0.5 R |
| mutants n/2 → n, (n−1) → n, θ term, H/2 → H, Σ W_j p term | D 4 node 0.01 from the disc about 0.02 | 1.46, 5.11e-2, 2.41e-1, 4.05e-2, 2.26e-1: all caught |
| mutants n/2 → n, θ term, H/2 → H, Σ W_j p term | D 3.045 against the marcher | 8.26e-3, 5.09e-4, 2.55e-2, 4.97e-4: all caught |

At D 4 only the disc about 0.02 has a stored node inside its radius (the nodes are 0.01 to 0.1 apart, R is 6e-3 to 1.6e-2); at low D the stored nodes are about 7 to 2000 R apart, so the marcher is the reference there. The marcher shares the equations with the recursion (not the code or the arithmetic).

### 7.3 Estimator controls (`scripts/est_planted_1196.py`, `results/est_planted_1196.txt`)

Synthetic series with a known pair (R in 0.3, 1, 7; φ in 0, 1, π/2, 2.2, π; algebraic exponent −0.5 and 1.5; noise 1e-3). Bars written first: R within 3%, φ within 0.05, sign flips within 0.03 of φ/π. Worst: R 2.0e-2, φ 1.3e-3, sign flips 1.7e-3. Controls: the mirrored estimator (a → −a) returns π − φ (caught); the plain one-step ratio of the sup norm scatters 48% over 20 orders (caught, bar 5%); columns with four different singularities (R 1.0 to 3.0): the pooled fit returns the nearest, R 1.0038, φ 1.203 (true 1.0, 1.2); on one pair the Hankel envelope's Domb-Sykes windows spread 9.1e-5 against 2.9e-3 for the sup norm. All pass (`ESTIMATOR CONTROLS PASS`).

### 7.4 The precision control

Section 4.2 is a control that **fired**: the same recursion in 50 digits gives different (larger) radii than float64 and it is the reason the verdict is "undetermined". The float64 numbers are quoted as float64.

## 8. Verdict, and what should follow

**Does the closing come from a singularity approaching the real axis in the valley band? Undetermined** (reasons in section 0, last rows). What the discs establish:

- every disc at D 3.04 to 3.1 has one pair at x_a ± iR, R ∝ g(x_a)/ω; at the valley R falls with the gap and reaches the real axis as g → 0;
- z − c² has no zero near it where the data can be evaluated; the model puts the complex sonic zero at |Im θ| = η₀ ≥ 0.065, a different location from the pair;
- R depends on M and arithmetic: in 50 digits 1.26 to 1.72 times larger, M-dependent, not converged at low D.

What should follow, in order of what it would settle:

1. **Exact discs from hp's own kernel** (double-double is the least; quad or octo-double at order about 100): at D 3.045, M 384 and 512, node 0.01, and at the valley point after a double-double march. Settles whether R_exact(M) levels off at about 0.2 to 0.3 g/ω as at D 3.7, i.e. whether the pair is the solution's. Cost: hp's `taylor_coeffs` to order 100 at one point is minutes on a build machine; this sprite cannot build hp.
2. **Discs in the warped chart** of LOW_D_SONIC (`solver/lowd_sonic/band.py`) at D 3.04, about points on the curves x = ζ + b(ζ)φ(θ): if their radius stays of order the marching step while the x-chart R → 0 with g, the closing is the chart's wall and not a singularity of the family (this would make the verdict "no"). Needs a Taylor recursion for the warped equations (LOW_D_SONIC section 2 has them; they march with DOP853).
3. **A θ-resolved state** at D just above the closing (M ≥ 600, as #1193 estimated for 1e-13) so that the evaluable strip reaches η₀ = 0.065: then the zero of x − c can be seen or excluded directly.
4. For hp: nothing to change for correctness (the chain control passes at 1e-13). hp's plan steps are 0.21 to 0.46 of the float64 R, and R_exact is 1.26 to 1.72 times larger, so the plan may be shorter than needed; whether hp's double-double coefficients at orders near 36 are themselves floor-limited (as the float64 ones are beyond order 10) was **not examined** and decides that.

## 9. What could not be done, and why

- **Exact (50-digit) discs at the valley and at M above 384.** The valley points are marched, so their data carry the marcher's 1e-13 floor, which acts as noise; the stored nodes (double-double) are the only exact data. M 384 took 11 min per x_a, and larger M exceeds the 20-minute limit here.
- **A converged low-D radius.** Not reachable at M ≤ 384 (section 4.2).
- **Padé.** I used the sign pattern and the two-term recurrence for the direction (a Padé of order [1/1] would be the same information); a higher-order Padé of float64 coefficients is meaningless beyond order 10 (section 4.3), and of the 50-digit ones at 200 orders it was not tried.
- **The valley at D 3.0425 and 3.04.** Below the closing the band meets x = c; the x-chart disc about the valley is not defined. The ladder (gap down to 1.5e-4) replaces it. dh610's ξ values are used only as a rough position (d_valley, approximate).
- **D 3.035 and 3.030** are not in the raw-data repository.
- **Pushing results.** No credentials; everything is in `~/out1196/results/`.
- **hp's Python driver's Taylor coefficients.** The driver only calls the kernel; no hpkernel here.

## 10. Discrepancies with the notes and the issues

1. **#1193's premise for this retargeting, "A real-axis Taylor disc about x_a is limited by that strip only to √(x_a² + x_c²) ≥ x_a, which is what hp's marching uses"**: the first half is an upper bound and holds; the second half does not: the discs are 10 to 1000 times smaller, and hp's plan steps (0.21 to 0.46 R) follow R ∝ g (sections 3.2 and 6).
2. **#1193 section 3.1 compares x_c with the valley and the strip**; for discs about real points the local radius R ∝ g/ω (0.1 to 0.3 g/ω) is the relevant scale, not either of those.
3. **The brief's estimator choice (ratio test and Domb-Sykes on the sup norm)** is unreliable for a pair at ±i: the windows' spread is 1.13 (median) and 1.27 (largest) for the sup norm, and the ratio test scatters 48% on a synthetic pair. I used a two-term recurrence as headline and kept the others as cross-checks.
4. **Float64 Taylor coefficients at low D are noise beyond order 5 to 10** (section 4.3). Any radius read from a float64 series of these states is a floor-limited estimate. #1193's center and horizon series (form S in z) are a different recursion; I did not test them for this.
5. **AGENTS.md** asks raw output to be pushed to the raw-data repository: not possible here (no credentials).
6. **D 4 has no node at x = 0.005** although the brief lists it for every D: marched back from 0.01.
7. The earlier #1193 report writes `~/w1193/solver/factored` into `march.py`; it still exists on this machine and I imported `march.py` as it is.

## 11. Commands

All from `~/w1196` (`PY=~/venv/bin/python`; every command `nice -n 10 $PY -W ignore -I`). Scripts in `~/out1196/scripts/`, results in `~/out1196/results/`, logs in `~/out1196/logs/`.

| number | command | output |
|---|---|---|
| discs, radii, direction (sections 3, 6) | `scripts/run_discs.py KEY results/discs_KEY.json` (KEY D4, D3.1, D3.05, D3.045, D3.0425, D3.04; K 300) | `results/discs_*.json`, `logs/discs_*.log` |
| float64 M dependence | `scripts/mdep.py results/mdep.json` | `results/mdep.json` |
| 50-digit discs | `scripts/mp_disc.py STATE X_A K DPS OUT.json LAMBDA` (the six states of `tables/D_exact.md`; arguments in the file names) | `results/mp2_*.json`, `logs/mp2_*.log` |
| step 3 | `scripts/complex_theta.py results/discs_KEY.json results/ctheta_KEY.json` | `results/ctheta_*.json` |
| hp plan against R, model check | `scripts/plan_vs_R.py tables_plan_vs_R.md` | `tables_plan_vs_R.md` |
| planted chain and mutants | `scripts/plan_check.py KEY results/plan_KEY.json [--mutate=nh\|n1\|theta\|a\|W] [--segs=0,1,2]` | `results/plan_*.json`, `logs/plan_*` |
| planted disc sums and mutants | `scripts/planted_disc.py KEY none\|MUT results/planted_disc_KEY[_mut_MUT].json` | `results/planted_disc_*.json` |
| estimator controls | `scripts/est_planted_1196.py` | `results/est_planted_1196.txt` |
| tables | `scripts/make_tables.py tables` then `scripts/build_report.py` | `tables/*.md`, `REPORT.md` |
| exploration (not quoted as results, kept for the numbers in section 4.1 and 3.1) | `scratch/explore1..6.py`, `scratch/dbg1..4.py` | printed |

Code reused from #1193: `e1lib.py` (`load`, `est_radius`, `windows`) and `march.py` (`Marcher`); results read: `results/e1_*.json` (x_c) and `results/e2/*.json` (valley), both from `~/out1193`.
