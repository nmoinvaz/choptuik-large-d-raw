# REPORT, #1193: form S at low D on stored states (desk work, no solve)

Run on the t5 sprite, 2026-12-05 07:00 to {{END}} UTC. Checkout `~/w1193` at `1e1d6e6c` (main) with `~/out1193/i1193.patch` applied and uncommitted.
Python `~/venv/bin/python` 3.14 (numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0), always `python -I`, at most 4 processes, all `nice -n 10`,
every run about 1 to 2 min or less (the truncation scans, four at a time, 70 s each). Nothing committed, pushed or posted. GitHub API calls: 7 of 50 (issue 1193, its comments, #1194 to #1197, one tree listing of
the raw-data repository). The raw-data files came from `raw.githubusercontent.com` one file at a time (8 files), not by a sparse clone.

Paths: the brief names `~/w1185b` and `~/out1185b` in its first paragraph and `~/out1193` in its last. I used `~/w1193` (the worktree I was started in) and
`~/out1193`. `~/out1185b/REPORT.md` is the earlier #1185b report and is untouched.

## 0. Verdicts

| item | result | kind of number | status |
|---|---|---|---|
| E1, do form S's two series overlap? | **No, at any D tested.** Margin (centre radius x_c minus the horizon series' lower edge) −0.60 (D 4), −0.83 (3.7), −0.74 (3.5), −0.92 (3.1), −0.96 (3.05, 3.045, 3.0425, 3.04). Best case over every variant tried (m_h cleaned to its analytic harmonics, data cut to 8 to 64 harmonics): the horizon series' edge is still above the centre series' reach by 0.069 (D 3.1), 0.100 (3.5), 0.113 (3.7), 0.116 (4) and 0.35 (3.05). | Domb-Sykes fit of coefficient decay, confirmed by sums at stored nodes (section 3) | numerical evidence |
| What stops the centre series | The tau strip of the data, not the valley: a singularity at imaginary x, x_s = ± i β c₀min/ω (β the decay rate of p₁'s harmonics). Measured x_c is 1.3 to 2.1 times that estimate and falls toward it as M grows. x_c / x_v (valley) = 0.12 (D 4), 0.08 (3.7), 0.03 (3.1), 0.018 (3.045). | fit, plus a heuristic estimate (inferred) | numerical evidence |
| Centre radius | x_c = 1.45e-2 (D 4, M 128), 6.9e-3 (3.7, M 256), 5.2e-3 (3.5), 6.0e-4 (3.1), 3.0e-4 (3.05), 2.7e-4 (3.045), 2.9e-4 (3.0425 and 3.04) | Domb-Sykes fit | numerical evidence |
| Horizon series' lower edge | x = 0.61 (D 4), 0.83 (3.7), 0.75 (3.5), 0.92 (3.1), 0.96 (3.05 to 3.04). Its radius in u = 1 − x falls from 0.39 to 0.04. | Domb-Sykes fit on the raw stored m_h; the m_h cleaned of its noise floor gives edges between 0.005 higher (D 3.7) and 0.046 lower (D 3.04) | numerical evidence |
| E2, B/(D−3) tends to a limit as D → 3? | **No.** min B/(D−3): 0.467 (D 4), 0.511 (3.5, its maximum), 0.349 (3.1), 0.264 (3.05), 0.241 (3.04), still falling; local exponent of min B in ε = D − 3 rises from 0.80 to 1.42. B_h/(D−3) rises from 0.67 to 0.79 (D 4) to 2.83 to 2.99 (3.04); local exponent 0.30 to 0.80. B/(D−3) at x = 0.3 rises from 0.49 to 0.74 (D 4) to 2.09 to 2.31 (3.05). | measured (marched stored states); exponents are finite differences | numerical evidence |
| The hand derivation (B = εβ) | The algebra is right: both rescaled equations are identities (sympy, and on stored nodes to the rounding of the matrix products). Its premise, that q_S stays finite as ε → 0, is **not** what the data show: ε·max q_S = 1.81, 1.88, 1.85 (D 4, 3.7, 3.5), 1.27 (3.1), 1.28 (3.05 to 3.04), the maximum at x = 0.074 (D 4) falling to 0.007 (3.04), so q_S grows like 1/ε. | sympy (checked symbolically) and measured | checked symbolically; premise: numerical evidence against |
| Valley position | x_v = 0.125 ε for ε ≥ 0.5, then x_v/ε rises to 0.32 (D 3.045); x_v = 0.01446 (3.045), flattens: four points ε in [0.045, 0.0625] fit 0.0094 + 0.112 ε | marched stored states | numerical evidence (the floor is an extrapolation, inferred) |
| σ, the SSH exponent | σ_j = (n/2 − 1 + ḡ − ijω)/(1 − ḡ). Re σ falls from +0.629 (D 4) to −0.2495 (3.04), crosses 0 at D ≈ 3.280, never reaches ±1. Im σ_j = −jω/(1−ḡ) is −3.0 to −3.8 for j = 1: σ_j is never an integer, so **no logarithms**. Smallest singular value of the horizon solve A_k: 1.72 (D 4) to 2.62 (3.04), within 12% of the Floquet value. | formula (proved by hand in LARGE_D_BASICS §2) evaluated on stored a_h; singular values measured | numerical evidence |
| Controls | planted control passes at D 4 and D 3.7, five mutated recursions are caught; estimator controls, scale invariance, marcher control and the sympy mutations all behave (section 6) | | |
| Not done | D 3.035 is not in the raw-data repository yet; valley position below the closing is not measured here (section 8) | | |

## 1. What each number is

| name | meaning | kind |
|---|---|---|
| x_c, ρ_z | centre series' radius in x and z = x². | **Domb-Sykes fit** (`ds`) of the sup norm over the tau grid of the order-k coefficients, r_k = √(N_k/N_{k−2}) = ρ⁻¹(1 + b/k) fitted linearly in 1/k on orders K/2 to K (K = 240), taken as the smallest over U, V, c, X. Cross-check **LS3**: log N_k = a + k ln(1/ρ) + (g−1) ln k, least squares on the same orders. |
| windows' spread | the DS value on fit windows K/3 to K, K/2 to K, 2K/3 to K, pooled over fields | a spread over fit choices, **not a bound** |
| nodes: converges / diverges | the series summed at hp's stored nodes: relative error of U below 1e-3 (centre) or 1e-6 (horizon) against above | **measured** bracket of the radius, as coarse as the node spacing |
| ρ_w, lower edge | horizon series' radius in w = 1 − x² (K = 300) and the smallest x at which it converges, √(1 − ρ_w) | Domb-Sykes fit, as above. "raw" starts from the stored m_h; "clean" keeps only m_h's harmonics above its noise floor |
| strip estimate | β c₀min/ω, with β the slope of −ln\|F_j\| against the odd harmonic j of p₁ (j = 21 to 61), c₀min the smallest centre value of c | a heuristic (inferred) |
| x_v, valley gap | smallest c − x over the tau grid, as a function of x, on the marched fields; x_v from a parabola through three samples (spacing 2.5e-5 in the band 0.005 to 0.02) | **measured**, not a bound; cross-check: the same code gives hp's published valley to 1e-5 in x and 1e-3 in the gap (section 6.4) |
| min B | smallest 1/a² over (x, θ) on the marched fields (parabola through three samples, 60 per segment, 400 in 0.005 to 0.02) | **measured**; the stored nodes alone would give 0.0481 at D 3.1 (38% high), 0.0133 at 3.05, 0.468 at D 4 (0.2% high), so the marching matters at low D |
| exponents | d ln Q / d ln ε between two D, and least-squares fits over ε in [0.04, 0.2] | finite differences and fits (numerical evidence), not asymptotics |

## 2. Inputs

{{inputs}}

Eight rows are the main table: the highest M at each requested D. The scans of E2 and σ use the highest-M state at each of 27 stored D (`results/e2_list2.txt`)
plus the three raw-repository states D 3.045 (M 320 and 384), 3.0425 and 3.04. At D 4, 3.7, 3.1, 3.05 and 3.045 several M were run for the dependence on M.

**D 3.035 was not available and is skipped.** `I1153-dh610/pilot/` has no `p5xr_D3.0350_M320` or `p5x_*` file: the raw URLs return 404, the repository's tree
listing shows only `run_p5x.sh`, and the folder's README lists `p5x_D<D>_M<M>.*` in its "Files" section without them being there yet. The two lowest tilted
states there are used instead: D 3.0425 (`pilot_D3.0425_M320.npz`) and D 3.0400 (`p5s_D3.0400_M320.npz`, converged, reason `floor`, |F| 1.3e-28). Both are below the closing at
3.04312 (their min c − x is −3.5e-5 and −1.8e-4 in dh610's records).

**How the tilted chart's centre and SSH data were read.** They did not need a different reader. The state vector has the same length, 2M + 4M·21 + 2M + 1 = 28161,
and the same blocks (p₁, c₀, the 21 node states p, m, a, c, then m_h, a_h, Δ). The tilt acts only inside the segment 0.01 to 0.02, whose ends are hp's curves of constant x
(LOW_D_SONIC §2), so p₁, c₀, m_h, a_h and the node fields are x-chart fields. `meta` has extra keys (`iv`, `A`, `kappa`, `start`) that the reader ignores. The reading is checked by the result. Center series at the first node (x = 0.000157, M 320): U error 4.9e-5 (D 3.04), 9.7e-5 (3.0425), against 1.2e-4 for hp's own D 3.045 state at the same M (section 6.3). Horizon series at the last node 0.975: U error 1.7e-9 (3.04) and 9.7e-10 (3.0425, M 320), against 5.6e-10 (3.045, M 320), 3.2e-11 (3.045, M 384) and 9.8e-12 (3.05, M 384): the same growth as the fall in D of the a_h differences of section 5, and not specific to the tilted states. What the tilted chart does not give is a marching across the band,
so the valley is not measured for them (section 8).

## 3. E1: the radii and the overlap

### 3.1 Centre series (form S in z = x²)

{{e1_centre}}

### 3.2 Horizon series (form S in s = w/w_K, w = 1 − x²) and the overlap

{{e1_horizon}}

A matching point needs x_c above the horizon series' lower edge, equivalently ρ_z + ρ_w > 1. **No D has one.** The margin is the width of the missing interval of x.
At D 3.1 the centre series stops at x = 6.0e-4 and the horizon series starts at 0.925. The valley (x_v = 0.0204 there) lies in the gap between them, 34 times farther out than the centre series' reach.

### 3.3 Dependence on M: the radii at the stored M are upper values

{{e1_mdep}}

x_c falls monotonically as M grows, at each of the five D with several M (D 3.7: 1.14e-2 at M 80 to 6.9e-3 at M 256), and x_c / strip falls toward 1 (2.14 to 1.31 at D 3.7). A series built from data with fewer harmonics
looks more convergent. So the stored-M radii overestimate the intrinsic one (inferred, from the trend; the limit M → ∞ is not computed). The horizon edge moves the other way (0.66 to 0.83 at D 3.7)
because m_h's noise floor (median amplitude of its top quarter of harmonics, field `mh.floor` of the E1 files) falls with M and the horizon recursion amplifies it: at D 3.7 it is 2.1e-10, 1.4e-11, 8.6e-14, 4.1e-16, 7.4e-18 and 7.2e-18 for M 80, 96, 128, 160, 192, 256; at D 3.05 4.6e-7, 2.5e-8 and 1.4e-9 for M 256, 320, 384.
At D 3.1 to 3.045 the raw horizon edge stays between 0.92 and 0.963 for every M listed.

**The centre series' singularity is at imaginary x.** At the θ where the largest terms sit, orders 121 to 200 change sign at every step (fraction 1.00), and over all θ that carry terms above 5% of the largest the fraction is 0.97 to 1.00
(D 4, 3.7, 3.05; `results/signs.txt`). So the nearest singularity is on the negative real z axis, as the strip estimate says. It is at a distance x_c from the origin, but at distance
√(x_a² + x_c²) from a real point x_a. Re-expansion at real points (hp's Taylor steps) is therefore limited by this singularity only to √(x_a² + x_c²) ≥ x_a (other singularities are not located here).

### 3.4 What if the data are cut to few harmonics?

A solve with few harmonics could differ. `reach.py` cuts the stored p₁, c₀, m_h to M_cut tau points (a seed, not a solution of the M_cut problem) and finds where each series still converges within 400 (centre) or 320 (horizon) orders, on a grid (centre ratio 1.14, horizon step 0.02):

{{e1_reach}}

Cutting gains the centre series up to a factor 2 to 3 (D 4: 0.0145 to 0.034; D 3.5: 0.0052 to 0.0096; D 3.1: 0.0006 to 0.0011) and gives the horizon series an edge as low as 0.07 (D 3.1, M_cut 16 and 32; the grid's lowest point is 0.05), so that its edge sits near the grid's lowest point, where only the centre x = 0 can limit it. The gap never closes: smallest 0.069 (D 3.1), 0.100 (D 3.5), 0.113 (D 3.7), 0.116 (D 4), 0.350 (D 3.05). The horizon edge does not vary smoothly with M_cut (0.07 to 0.75 at D 3.1 and 3.05):
the resampled m_h carries different amounts of its noise floor. These are measured convergence boundaries on a grid, not radii.
The three digit levels I tried (10, 26 and 58 digits lost, for float64, double-double, octo-double) coincide because the series stops converging before its terms grow large: a truncated system is nonlinear,
so its series has a finite radius of its own. More precision does not move the boundary.

## 4. E2: the scaling of B, the valley, c₀

### 4.1 The hand derivation (sympy)

`derive_beta.py` (log `results/derive_beta.txt`). With ε = n − 1, X = B − 1, B = εβ, the residual of the slaving equation R0 = (ω∂_θ − ε − q)X − q equals ε[(ω∂_θ − q − ε)β + 1] identically
(sympy: the difference simplifies to 0), and G = ε c (a² − 1) = c (1/β − ε) identically. At ε = 0 they read (ω∂_θ − q)β = −1 and 2z c_z = c/β. **Checked symbolically.**
Controls (each exits 1): `--mutate=1` flips the sign of the ε term, `2` the source's sign, `3` drops the ε term, `4` writes B = ε²β, `5` flips the sign of the 1 in a² − 1; each fails at least one of checks 1 and 2.
On the nodes of the D 3.05 state (M 384) the same identity holds to 4.98e-13 of the terms' size, 1.9 times the rounding scale of the two matrix-vector products, once the matrix's own constant-annihilation error ω D(1) is included
(its size alone is 9.6e-12, and the check subtracts it: R0 − εR_β = −ωD(1) exactly). Control `--mutate=1` gives 3.5e-2 there. Unmutated exit 0, mutated exit 1 (all five).

The algebra says nothing about whether q_S, β and c stay finite as ε → 0. That is a statement about the solutions, and the data in 4.3 speak against it.

### 4.2 Per D

{{e2_main}}

`march vs stored node` is the largest relative difference between the marched a, c and the stored next node, over all segments (a control, section 6.4). At D 3.0425 and 3.04 the band 0.01 to 0.02 meets x = c:
the marching ran from each end until min(c − x) fell to 3e-4 and the interval [0.01215, 0.01529] (D 3.04) and [0.01272, 0.01540] (D 3.0425) was skipped. Their min B lies at 0.0184 and 0.0190, outside it. Their valley is not measured here;
dh610's tilted marching gives (their `final` records) min c − x = −1.7945e-4 at ξ = 0.013703 for D 3.04 and −3.545e-5 at ξ = 0.014023 for D 3.0425.

### 4.3 The scan over D

{{e2_scan}}

Local exponents p = d ln Q/d ln ε between neighbouring D (from `results/exponents.txt`; `exponents.py`):

| pair of D | min B | B_h (min) | c₀min | c₀max | x_v | x of min B | max q_S | max (p²+m²) |
|---|---|---|---|---|---|---|---|---|
{{exptable}}

Least-squares fits Q = A ε^p over ε in [0.04, 0.2] (17 states): min B p = 1.381 (max residual of ln 0.022), B_h p = 0.701 (0.038), c₀min p = 0.555 (0.038), c₀max p = 0.375 (0.068), max q_S p = −0.900 (0.078), max (p²+m²) p = −0.51 (0.21).
(The last pair in the table, 3.05 to 3.04, has a positive p²+m² entry only because the skipped band holds its maximum there.)

**Reading.**
- B/(D − 3) tends to no limit. The minimum of B is ∝ ε^1.4 and B_h ∝ ε^0.7 over [0.04, 0.2]. They differ, so B is not a function of ε times one profile at any fixed x. B at x = 0.3 over ε:
  0.49 to 0.74 (D 4), 0.61 to 0.90 (3.7), 0.75 to 1.06 (3.5), 1.72 to 1.96 (3.1), 2.09 to 2.31 (3.05) (from the `B_at_x0.3` field of the E2 files).
- The exponents of min B (0.80 to 1.42) and B_h (0.30 to 0.80) have not levelled off, so a limiting power cannot be read from D ≥ 3.04. A natural guess from the slaving equation, B ≈ ε/q_S for large q_S with q_S ≈ 1.3/ε, would give min B → ε² (**conjecture**, not tested here; the layer is where ωβ_θ also matters).
- ε·max q_S is 1.81 to 1.88 over D 4 to 3.4, 1.55 at D 3.2, 1.27 at 3.1, a minimum 1.22 at 3.0875, then 1.28 at 3.05 to 3.04: q_S ∝ 1/ε across the whole range. The x of its maximum falls from 0.074 (D 4) to 0.0030 (3.0875), then the maximum moves to a second lobe at 0.0094 (3.081) and falls to 0.0067 (3.04). So the equation (ω∂_θ − q_S − ε)β = −1 has a coefficient of order 1/ε in the layer, not an order-one one.
  p²+m² has its maximum 1.4 (D 4) to 9.7 (3.045), ∝ ε^−0.5: p and m are not bounded either.
- c₀ is not ∝ ε: c₀min/ε rises from 0.108 to 0.278, c₀max/ε from 0.455 to 1.755. Local exponents fall (c₀min 0.96 to 0.47, c₀max 0.77 to 0.23), so c₀ changes slower than ε near D 3.
- **Valley position.** x_v = 0.125 ε for ε ≥ 0.5 (0.1254, 0.1261, 0.1263, 0.1273, 0.1280, 0.1292 at D 4, 3.7, 3.65, 3.6, 3.55, 3.5). It then flattens: x_v/ε = 0.154 (3.2), 0.204 (3.1), 0.301 (3.05), 0.321 (3.045).
  The four states with ε in [0.045, 0.0625] fit x_v = 0.00941 + 0.1123 ε, which extrapolates to 0.0094 at ε = 0 (extrapolation, from four points over a narrow range). The gap closes linearly: 3.811e-4 (3.05), 1.060e-4 (3.045).

**Verdict for #1195's condition ("B/(D−3) tends to a limit in the bulk"): not met** (numerical evidence, D ≥ 3.04).

## 5. σ, the SSH exponent

σ_j = (n/2 − 1 + ḡ − i j ω)/(1 − ḡ) for odd j, ḡ = ⟨(n−1)(a_h² − 1)⟩ from the stored a_h (LARGE_D_BASICS §2). Re σ is the same for every harmonic.

{{sigma_main}}

Re σ along the whole branch (every stored D; `results/sigma.csv`, `results/tables/sigma_scan.md`): 0.629 (4.0), 0.374 (3.7), 0.200 (3.5), 0.019 (3.3), −0.028 (3.25), −0.178 (3.1), −0.236 (3.05), −0.2495 (3.04).
It crosses 0 at **D ≈ 3.280** (linear interpolation between the stored D 3.30 and 3.25) and stays inside (−0.25, 0.63). A linear extension by 0.04 in D gives about −0.30 at D 3 (an extrapolation).

- **No integer is crossed except 0, and 0 is harmless.** Im σ_j = −jω/(1 − ḡ) is −2.97 (D 4) to −3.77 (D 3.04) for j = 1, never zero. σ_j equals an integer only if Im σ_j = 0, so it never does, and no logarithm enters the horizon series.
  The operator the horizon recursion inverts at order k, A_k = ωD_θ + diag(k(1−g) − (n/2 − 1 + g)), has eigenvalues ⟨a_k⟩ + iωj (j odd; first-order operator, integrating factor, **proved by hand**), which never vanish. Measured: the smallest singular value of A_k over k = 0 to 8 is 1.72 (D 4), 1.77 (3.7), 2.26 (3.1), 2.53 (3.05), 2.62 (3.04), against Floquet minima 1.84, 1.83, 2.27, 2.53, 2.62; the ratio of the two is 0.88 to 0.999 over all 31 states (the operator is non-normal at D 4).
- When Re σ < 0 (D below 3.28) the non-analytic SSH mode u^σ is unbounded at the SSH, so the horizon condition is boundedness rather than smoothness (as in NEG_N §1, check 5, for n < 0). This does not change the series.
- **Control:** the same code with σ's g term dropped (`--mutate=sigma` in `fseries_s.py`) fails the planted control (section 6), and `ḡ` here is the mean of the same a_h that the horizon series reproduces (form S's a_h from the slaving at the SSH equals hp's a_h to 3.3e-14 (D 4), 4.4e-12 (D 3.1), 1.2e-9 (D 3.05), 5.9e-9 (D 3.045), 2.6e-7 (D 3.0425), 4.7e-7 (D 3.04): rows `ah_rel_diff_vs_state` of the E1 files; the growth with falling D is the stored states' tau truncation).

## 6. Controls

### 6.1 Planted control, form S's recursions against hp's stored nodes (`planted.py`)

The series are summed at the stored nodes inside each series' own radius (x ≤ 0.75 x_c for the centre, 1 − x² ≤ 0.9 ρ_w for the horizon) and compared with the node fields U = p + m, V = (p − m)/x, c and X = 1/a² − 1.
No node lies inside both radii, since the series do not overlap; "inside both" is read as inside each one's own. Bars were fixed before the run from the tau truncation (errors fall as e^{−βM}, section 6.3): D 4, M 128: 1e-6 (U, V, c) and 1e-5 (X); D 3.7, M 256: 1e-11 and 1e-9.
Five mutated recursions (one coefficient or term changed in `fseries_s.py`): `ccoef` (centre denominator 2k + n − 1 → 2k + n), `hcoef` (horizon Q_k denominator 2k(1 − g) → 2k), `noslave` (q_S = 0), `evenD` (the θ derivative of even fields halved), `sigma` (the SSH exponent without g).

```
{{planted}}
```

All unmutated runs pass and all five mutants fail at least one series, by 4 to 10 orders of magnitude over the bar. The residuals at the nodes of the passing runs are the tau truncation of the stored state, not the recursions' (6.3).

### 6.2 The estimators (`est_planted.py`, `results/est_planted.txt`)

- Synthetic sequences ρ^−k k^{g−1}(1 + 0.8/k + 3/k²)(1 + 1e-3 noise), ρ in {0.3, 1, 7}, g in {−0.5, 0.5, 1.5, 2.5}: DS and LS3 return ρ to 1.55e-4 at worst (bar 3e-2). Control `ds_nokcorr` (drops the 1/k term) at K = 24, g = 2.5 misses by 6.7% (bar: more than 5%; unmutated 0.4%). At K = 240 the dropped term is 0.6%, so the real runs do not depend on it.
- A conjugate pair of singularities on the circle (|cos(0.9k + 0.3)|·k^0.5) gives DS windows 0.82, 0.99, 1.65: the windows' spread flags a case the estimators cannot handle. The real runs' spreads (tables above) are at most 0.096 (ρ_z) and 0.131 (ρ_w, raw) of the median.
- Scale invariance on the real recursion (D 3.7, M 128): ρ_z for z-scales 2e-5, 8e-5, 3e-4 agrees to 7.5e-13; ρ_w for w_K = 0.5, 0.3, 0.15 agrees to 4.1e-6. The control (ρ left in scaled units) differs by a factor 14.0.
- `test_scaling.txt`: with the z-scale 1 the patched `centre` is bitwise identical to the original, the default `horizon` too; scales 3e-4 and 1e-2 give the same sums to 2.1e-16 (U) and 1.7e-15 (β).

### 6.3 The recursions follow the tau truncation of the stored states

Relative error of the centre series at the first node inside the radius, against β e^{−βM} (β the slope of p₁'s spectrum): D 3.7: M 80 2.0e-5, 96 8.0e-6, 128 1.0e-6, 160 2.3e-8, 192 4.9e-10, 256 5.9e-13 (β e^{−βM}: 5.3e-6 down to 2.1e-15);
D 4: M 48 4.7e-4, 96 2.1e-6, 128 3.9e-8; D 3.05: M 256 7.6e-4, 320 1.1e-4, 384 6.7e-6 (`results/e1_*.json`, field `centre.nodes`). The error of U falls exponentially with M at the rate (log-slope per unit M, whole range)
0.099 at D 3.7 (β = 0.126), 0.125 at D 4 (β = 0.152), 0.040 at D 3.1 (β = 0.050), 0.037 at D 3.05 (β = 0.036), 0.020 at D 3.045 (β = 0.035): 0.6 to 1.0 times β, the rate of the stored spectrum, as a truncation error does (measured; the node's x/x_c also changes with M).
X (slaved) is worse than U by a factor 40 (D 4) to 1200 (D 3.05, M 256) at the first node, because form S imposes the momentum constraint and hp integrates the Hamiltonian equation for a: at D 3.05, M 384 the relative error of X at x = 1.57e-4 is 4e-3 and falls with M (M 256: 0.89).
This is why `check_s.py`'s check 2 (bar 1e-9) fails at x ≤ 0.05 on these states (section 9).

### 6.4 The marcher (`march.py`, `march_test.py`; `results/march_test.txt`)

hp's equations (`hp/src/model.rs` header) marched node to node in float64 (DOP853, rtol 1e-12) reproduce the next stored node to at most 2.7e-10 (p), 1.6e-10 (m), 1.8e-12 (a), 8.4e-14 (c) in relative size, at D 3.7 (M 128, all 14 segments), D 3.05 (M 320, segments 0.01 to 0.02, the valley, and 0.02 to 0.05) and D 3.045 (M 320, the same two).
In the 31 E2 runs the largest difference of a and c to the stored node over all segments is 4.0e-12 (`march_err_max`). At D 3.045 the valley (x_v 0.01446, gap 1.060e-4 at M 384, 1.059e-4 at M 320) matches LOW_D.md §17's table (x 0.01445, gap 1.060e-4; M 384: 1.0596e-4).
At D 3.05 it gives x_v 0.01504, gap 3.811e-4, on the line through §17's 3.0475 and 3.045 rows (3.83e-4): that line is not a measurement.

## 7. What #1194 to #1197 should do next

**#1194 (form S Newton at D 3.1 and 3.035): its own blocking condition is false. Do not start it as written.** "Start only if E1 finds the centre and horizon series overlap at D 3.1 and D 3.035": at D 3.1 the centre series reaches 6.0e-4 and the horizon series 0.925 (gap 0.92); at the tilted D 3.04, 2.9e-4 and 0.964. No cut of the data to few harmonics closes it (gap ≥ 0.069).
A form S solve that matches at one point has no point to match at, at the M that resolves the solution (M 320 or more; β = 0.05 at D 3.1 needs about 30/β ≈ 600 harmonics for 1e-13, hp's M 320 stops at e^{−βM} = 1e-7). The route these numbers leave open (inferred) is to put hp's Taylor steps (or another real-axis continuation)
between the centre series (up to about 0.7 x_c) and the horizon series (from w ≤ 0.9 ρ_w). That shares the stepping and, below the closing, the chart with #1153, so it would no longer be an independent check of it. If #1194 is wanted anyway, take as its scope:
(a) the form S slaving as a replacement of the Hamiltonian a-equation inside hp's chain, with the planted truth at D 4 and 3.7 this report already has (centre to 4e-8 / 6e-13, horizon to 1e-14), and (b) the shared code written down, as the issue asks.

**#1195 (D → 3 as a singular limit, B = (D−3)β): its blocking condition ("B/(D−3) tends to a limit in the bulk") is not met** in the data down to D 3.04. If it is started anyway, step 1 (the symbolic check with a control that fails) is done by `derive_beta.py` and can be reused as is.
What the data ask of it: B_min ∝ ε^1.4 and B_h ∝ ε^0.7 (not ε), ε q_S,max ≈ 1.3 (so q_S is order 1/ε in the layer at x ≈ 0.007, not regular), p² + m² ∝ ε^−0.5, c₀ not ∝ ε, the valley at 0.0094 + 0.112 ε. Test B = ε^p β̃ with p = 2 in the layer (conjecture) and ask for states at D between 3.001 and 3.04 (below the closing these need the tilted chart), since a factor of 2.5 in ε cannot fix a power.
Also state that the stored data stop at ε = 0.04, so every statement about ε → 0 is an extrapolation.

**#1196 (complex-path continuation of the centre series): its premise is wrong in the way that matters.** It is "needed only if the centre series' radius stops at the valley near x ≈ 0.014". It stops far before it (x_c / x_v = 0.12 at D 4, 0.018 at D 3.045), and at an imaginary-x singularity of the tau strip (sign alternation 0.97 to 1.00), not at a complex singularity next to the real axis near the valley.
A real-axis continuation by Taylor discs is not stopped by it (it limits a disc at x_a only to √(x_a² + x_c²) ≥ x_a), which is what hp does. The open question is the one E1 cannot answer because the centre series never reaches the valley: where are the singularities of a Taylor disc about a real point x_a in [0.005, 0.02] at D 3.04, and does z − c² vanish near them for complex θ?
Retarget #1196 to that, starting from hp's own states (Taylor discs at the nodes 0.005, 0.01, 0.02 with the ratio test of this report), and keep the planted check at D 4 (continued series equal hp's fields at real nodes).

**#1197 (Δ's Taylor orders near D 3 by form S jets): blocked by #1194, and E1 adds a second reason.** At D 3.0475 (the state of #1067, not examined here) the centre series' radius is about 3e-4 and the horizon series' edge about 0.96 (interpolated from D 3.05 and 3.045), so form S's jets in D would need the same intermediate stepping.
Nothing in this report bears on the jets' radius in D.

**Desk work that would help and is cheap:** (1) E1 at the M 512 state of #1067 (D 3.0475) to see the trend of x_c with M beyond 384; (2) the Taylor-disc radii at real nodes (for #1196); (3) the same E2 scan at D below 3.04 once dh610's tilted states at 3.035 and 3.03 are pushed, with the band marched on the tilted chart.

## 8. What could not be done, and why

- **D 3.035** (and 3.030): no state in the raw-data repository (section 2). D 3.0425 and 3.0400 stand in. These are *tilted-chart* states as the brief says; the 3.035 run's README lines are there but its files are not yet.
- **Valley position and gap below the closing** (D 3.0425, 3.0400): marching on curves of constant x meets g_p = 0 in the band 0.01 to 0.02, and the tilt profile code (`hp/i1153/pilot.py`) is on `wip/i1153-pilot`, not on main. dh610's own numbers are quoted (section 4.2). `min B` for those two D skips 0.0122 to 0.0153 (D 3.04) and 0.0127 to 0.0154 (D 3.0425); its minimum lies outside the skipped part.
- **The radius at M → ∞.** Only the trend with M (section 3.3). The strip estimate is a heuristic, not a bound.
- **A rigorous enclosure.** None of the radii is a bound. The brackets by nodes are measured but as coarse as the node spacing (a factor 2 in x at low D).
- **Double-double or higher precision.** Not needed: the series stop converging, they do not lose digits first (section 3.4).
- **A sparse clone of the raw-data repository.** Replaced by eight single-file downloads with `curl` (T82-win's two 3.045 states, `I1153-dh610/pilot/` README, `p5s_D3.0400_M320.{npz,json,log}`, `pilot_D3.0425_M320.{npz,json}`); the files are in `~/out1193/data/raw_*` (each folder only data, read with `python -I`).
- **Pushing raw output.** AGENTS.md puts raw output in the raw-data repository; I have no credentials. Everything is in `~/out1193/results/` for someone with them (a folder `I1193-t5/` would follow the naming).
- **Newton, series jets, a form S solve.** Not part of the task.

## 9. Discrepancies with the notes and the issues

1. **`check_s.py` as documented fails on low-D states.** `python3 solver/factored/check_s.py hp/data/lowD_states/d4hm_D4.0000_M96.npz` prints FAIL for checks 2, 3, 4 (D 3.7 M 128 too). Check 2's bar 1e-9 meets 8.3e-5 at x = 0.01: the tau truncation of M 96 (6.3).
   Check 3's centre series is NaN at kc = 200: its coefficients grow by 3.5e3 per order (x_c = 0.0166) and overflow float64 near order 80. Check 4's Hamiltonian residual bar 1e-12 meets 2.4e-4 at order 1. Not code defects; `centre(..., lam=...)` in `i1193.patch` is what lets the series run.
2. **#1193's premise for E1 ("compare the centre radius with the valley") and #1196's premise** are contradicted by the data: the centre series stops at x_c = 0.0145 (D 4) to 0.00027 (D 3.045), which is 0.116 to 0.018 of the valley position (section 3). The reason is the tau strip, a singularity at imaginary x.
3. **#1193's E2 hypothesis** (B ∝ (D − 3) in the bulk as D → 3) and **its hand derivation's "both stay regular"**: the algebra is right; the data show min B ∝ ε^1.4, B_h ∝ ε^0.7, q_S ∝ 1/ε (section 4).
4. **notes/LARGE_D_FACTORED.md §2.2's layout** (centre series to z_K = 1/2, horizon series from x* = 1/√2, matched there) does not exist at low D: at D 4 the centre series converges to 0.0145 and the horizon series from 0.61. Not a discrepancy of that note (it is a large-D layout), but nothing at D ≤ 4 resembles it.
5. **No discrepancy** with LOW_D.md §17 (valley gap 1.060e-4 at x 0.01445, reproduced), §20 (β at D 3.05 and 3.1 is 0.0363 and 0.0503 in both) and LOW_D_SONIC's Δ at 3.045 (2.4464747274661773 equals the stored M 384 Δ 2.446474727466177).
6. The README of `I1153-dh610/pilot/` lists `p5x_*` / `p5xr_*` files that are not in the folder (404): the brief's `p5xr_D3.0350_M320` does not exist yet.

## 10. Commands

All from `~/w1193`; `PY=~/venv/bin/python`; every command `nice -n 10 $PY -I` (add `-W ignore` to hide scipy's trial-step warnings); scripts in `~/out1193/scripts/`; outputs in `~/out1193/results/`.

| number | command | output |
|---|---|---|
| radii, nodes, spectra (E1) | `e1.py STATE.npz results/e1_<stem>.json` (19 states; `--quiet`) | `results/e1_*.json`; tables `results/tables/e1_*.md` by `make_tables.py` |
| planted control and mutants | `planted.py hp/data/lowD_states/d4hm_p1_D4.0000_M128.npz 1e-6 1e-5` and `... highm15_D3.7000_M256.npz 1e-11 1e-9` | `results/planted_D4_D3.7.txt` |
| estimator controls | `est_planted.py` | `results/est_planted.txt` |
| patch identity at z-scale 1 | `test_scaling.py` | `results/test_scaling.txt` |
| sign pattern | `signs.py STATE...` | `results/signs.txt` |
| truncation reach | `reach.py STATE.npz results/reach_<stem>.json` (D 4, 3.7, 3.5, 3.1, 3.05) | `results/reach_*.{json,log}` |
| marcher control | `march_test.py STATE [segment indices]` | `results/march_test.txt` |
| valley, min B, c₀, q_S (E2) | `e2.py STATE.npz results/e2/<stem>.json` (`--noband` for D 3.0425, 3.04) over `results/e2_list2.txt`, `data/raw_T82/..._D3.0450_M{320,384}.npz`, the two tilted states | `results/e2/*.json`, `results/e2_all.log` |
| exponents, fits | `exponents.py` | `results/exponents.txt` |
| sympy check, controls | `derive_beta.py [--mutate=1..5] hp/data/lowD_states/lowDhm_x0.000157-0.975_D3.0500_M384.npz` | `results/derive_beta.txt` |
| σ | `sigma.py results/sigma.csv STATE...` (31 states) | `results/sigma.csv` |
| report tables | `make_tables.py`, `tables.py`, `make_report.py` | `results/tables/*.md`, `REPORT.md` |

The patch is `i1193.patch` (`git diff` of `solver/factored/fseries_s.py`, 9 insertions, 6 deletions): an optional z-scale `lam` in `FactoredS.centre` (default 1, bitwise unchanged), two mutants `ccoef` and `hcoef`, and the key `lam` in the output.
Original saved as `fseries_s.orig.py`. The reader `e1lib.py` is mine; the rest of `solver/factored/` is used as it is.
