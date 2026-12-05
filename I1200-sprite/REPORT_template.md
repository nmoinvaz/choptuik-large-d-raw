# #1200 and #1201: smoothness through the sonic closing, and the law of Δ as D → 3 (desk work, no solve)

Sprite for t5, 2026-12-05 14:48 to {{NOW}} UTC. Code `choptuik-large-d` main at 652d97d4 (untouched, no commit, nothing pushed or posted). Everything below is in
`~/out1200`: scripts in `scripts/`, outputs in `results/`, the rules in `PROTOCOL.md` (copied in Appendix A), the issues in `issues/`, a blobless clone of the raw-data repository in `raw/`
(read only; the files used are named in each table). Python `~/venv` (numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, multidouble 6.8.0), at most 4 processes at once, each under `nice -n 10`.
Outputs have not been pushed to the raw-data repository (no credentials); `~/out1200/{scripts,results,PROTOCOL.md,REPORT.md}` is the folder to push as `I1200-sprite/` (t5).

## 0. Verdicts

**#1200: the family is smooth through the sonic closing. No kink was detected in g or in Δ, and the largest kinks the data exclude are small.**

| claim | result | kind of number | where |
|---|---|---|---|
| g(D) smooth through D_c | smooth preferred in all 4 resolved windows (D ≤ 3.05, 3.0625, 3.075, 3.125; 18–28 rows). Largest \|z\| of any kink term {{MAXZ}}; the rule needs \|z\| ≥ 6 (and ≥ 5 by the first rule) together with a LOO ratio ≤ 0.5. | model comparison (leave-one-out, Wald z) | §3.3, `results/tables/p1_real_g_*.md` |
| largest kink g excludes (3σ, \|s\| = the kink term's size at \|D − D_c\| = 0.01) | jump in slope {{LIM_KJ}}; \|u\|^{3/2}: {{LIM_K32}}; u ln\|u\|: {{LIM_KL}} (range over the 4 resolved windows) | Δχ² = 9 profile at the best smooth degree, χ² scale 1 | §3.3 |
| smallest kink the g test detects (planted, power ≥ 80 %, false positive ≤ 3.3 %) | jump 1×10⁻⁸ to 3×10⁻⁸, \|u\|^{3/2} 3×10⁻⁸ to 10⁻⁷, u ln\|u\| 3×10⁻⁸ to 3×10⁻⁷ (by window) | simulation, 100 per size, 300 smooth | §3.2 |
| Δ(D) smooth through D_c | smooth preferred in the one window where a smooth fit reaches the noise (D ≤ 3.05, 18 rows, model C) and in D ≤ 3.125 under model S. Largest \|z\| there 0.6 (C, 3.05), 0.3 (S, 3.125). 3σ limits: jump 4.8–6.9×10⁻⁹, \|u\|^{3/2} 0.9–1.3×10⁻⁸, u ln\|u\| 1.0–1.35×10⁻⁸. | as above | §3.5 |
| smallest kink the Δ test detects | 10⁻⁷ at the coarse grid (10⁻⁸ not reached at 80 %); false positive ≤ 0.5 % | simulation | §3.5 |
| D_c, the zero of g | **3.0431231** (3.04312311): fit 3.0431231060 (window 3.125, k 10); estimator sd 3.3–7.7×10⁻⁹; spread over fit choices 3.04312307–3.04312312; the two rows that bracket it give 3.0431231137 | estimator; spread over fit choices | §3.4 |
| g′(D_c), g″(D_c) | 0.056816, −0.4601 (the same to 6 digits in 4 windows) | fit | §3.4 |

D_c is 3.1×10⁻⁶ above #926's line value (3.043120) and 1.1×10⁻⁶ above the top of its spread (3.043108–3.043122), which came from extrapolating the gaps above the closing (§7).

**#1201: undecided by the pre-registered rule; the proposed power law is excluded, and a finite limit Δ(3) ≈ 1.85 is what the data lean to.**

| claim | result | kind of number | where |
|---|---|---|---|
| family verdict by leave-one-out | "finite limit" in 15 of 15 cells (5 windows × error models R, C, S) | model comparison | §4.2 |
| planted identification (model C) | window ε ≤ 0.05: F 65 %, P 24 %, Q 79 % (bar 90 %, **missed**); windows ε ≤ 0.1 to 0.7: 100 % each | simulation, 100 per cell | §4.1 |
| verdict word | **undecided**: the rule needs ≥ 90 % identification in the windows that give the verdict; the one window where a family fits at the noise (ε ≤ 0.05) misses it. | rule | §4.2 |
| the proposed law Δ ∝ ε^0.15 (Δ → 0) | **excluded**: χ² of ε^p(a₀ + … + a₆ε⁶) on the 18 rows ε ≤ 0.05 is 16.9 at p = 0.02 and 5.6×10⁴ at p = 0.15 (model C); under S (series difference as error) 0.03 and 235. Planted data from p = 0.1 or 0.15 are called "power" 100/100 in windows 0.05 and 0.1, the real rows are called "finite". Published curve 3.878 ε^0.15 lies 0.0201 below Δ(3.031). | χ² profile; simulation | §4.3 |
| what stays open | a power law with p ≤ 0.02 (C, R) or p between 0.05 and 0.1 (S), which for p ≲ 0.05 is a finite limit for any practical ε | fit-choice dependent | §4.3 |
| Δ(3.02), Δ(3.01), Δ(3) | F (finite): 2.20330, 2.0642, 1.848 (window 0.05, C); Q: 2.2033, 2.0639, 1.830; P: 2.2033, 2.0636, 0. Planted selection bias of F: −1.9×10⁻⁵, −4.7×10⁻⁴, −0.029. Δ(3) over R, C, S and windows 0.05, 0.1: F 1.847–1.873, Q 1.816–1.841. | fit; spread over fit choices; planted bias | §4.5 |
| next D that decides | **D ≈ 3.010 (ε 0.010)**: one point of error 10⁻⁶ there identifies F, P, Q at 100 %, 97 %, 100 % (D 3.015: 100 %, 86 %, 94 %). The rule's pairwise difference gives ε* = 0.0196 (D 3.0196; R 0.0185, S 0.0233), but its planted check fails (z ≥ 10 in 1 % of F plants, 32 % of P plants). | simulation; spread over error models | §4.4 |

Each error bar is one of: **resolution change** (M 320 vs M 384, or M 256 vs the next lower M, of the same quantity), **chart change** (tilt amplitude A 1.45×10⁻³ vs 2.5×10⁻³),
**estimator** (standard deviation of refits of planted noise draws), **spread over fit choices** (minimum and maximum over every family, degree and window within a LOO factor 2 of the best),
**3σ profile** (Δχ² = 9 with the other parameters refit), **bound** (none is a rigorous enclosure). §8 lists each ± in the report with its kind.

## 1. What was done

1. Read both issues, `notes/LOW_D.md` §6, §17, §20, `notes/LOW_D_CONTINUE.md` §1 and the comments of #1153 (38; the last at 14:43 UTC). API calls: 4 (three issues, #1153's comments).
2. Rebuilt g(D) on both charts from stored states with the same definition (§2.1), cross-checked it against hp's own double-double records (§2.2).
3. Wrote the pass rules before any fit or test touched the real tables, into `PROTOCOL.md` (REPORT.md did not exist until the end; file times 15:05:50 for the rules, 15:08:24 for Amendment 1, by `stat`; copied verbatim as Appendix A). Four dated amendments (§6).
4. Ran the planted-truth tests, then the real data, then the mutation controls, for #1200 (g and Δ), then for #1201.

## 2. Data

### 2.1 How g is evaluated on each chart

g(D) = min over x (or ξ) and θ of c − x. Same definition on both sides: c is interpolated between the grid angles by zero-padded trigonometric interpolation (32×, as `hp/sonic_valley.py`),
the minimum over θ is refined by a parabola through three samples in the radial variable (spacing 10⁻⁵).

- **Above the closing (x chart), `scripts/march_g.py`.** The equations of the header of `hp/src/model.rs` (x c_x = G, 2x a_x = H, x(x ∓ c) p_x, m_x as there) are marched in float64
  (scipy DOP853, rtol 10⁻¹², atol 10⁻¹⁴) from each stored node state to the next, over the nodes 0.005 to 0.05 (the valley lies at x 0.0143–0.023). Own code, not I1193's `march.py`. Input: the stored
  `.npz` states (`hp/data/lowD_states`, raw `T82-win`, `I945-win2`, `I1014-dh170`). The marched state matches the stored next node to ≤ {{MM_X}} (relative, every segment of 75 states).
- **Below the closing (tilted chart), `scripts/tilt_g.py`.** The valley segment 0.01 → 0.02 of each converged tilted state (raw `I1153-dh610/pilot`, `I1153-macm3/m384`) is marched in ξ with
  x = ξ + h(θ)β(ξ), β = 16 s²(1 − s)², h′ = A(φ − ⟨φ⟩), φ = exp(κ(cos 2(θ − θ_v) − 1)), κ = 5.5, θ_v the valley's grid angle at the start node; the transformed equations are those of
  `I1153-mac/probes/p2_tilt_segment.py` (re-derived, own code): u_x = u_ξ/x_ξ, u_θ|_x = u_θ|_ξ − x_θ u_x. c − x is taken at the true x(ξ, θ_j) of each grid angle; the minimum over θ is
  taken of f(θ) = c(θ) − ξ − h(θ)β(ξ), which is periodic. This is the same minimum over the (x, θ) domain, since (ξ, θ) → (x, θ) is a bijection where x_ξ > 0 (the tilt margin below stays > 0: least {{MARG}}).
  Two amplitudes, A = 1.45×10⁻³ and 2.5×10⁻³; the value from the amplitude with the smaller end mismatch is used (the one the state was solved at where that is known).
- **Rows I could not recompute.** D 3.04335, 3.04355, 3.04375 (M 384) and 3.044375 (M 320): the states are not in the raw repository. The values are hp's stored double-double stepper records
  (`I933-win2/gap_M384.jsonl`, `I926-mac/depth_M320.jsonl`, `gap_cont`), σ_g = 10⁻⁹ assumed (hp's M 320 and M 384 records differ by ≤ 1.1×10⁻¹⁰ there).
- **σ_g** = max(|g(M_hi) − g(M_lo)|, |g(A 1.45×10⁻³) − g(A 2.5×10⁻³)|, 3×10⁻¹⁰): a resolution change and a chart change, floor-limited. Not a bound.
- The runners' "min(c − x)" (`gap_min`, `grid`) is the minimum over the grid angles on hp's plan; it lies above the continuum minimum by 0 to 4×10⁻⁷. Both are in `g_table.csv`; only the continuum is used.

### 2.2 Checks of the g pipeline (`scripts/crosscheck_g.py`, `results/g_crosscheck.md`)

| check | result |
|---|---|
| x march vs hp's stored double-double stepper, same states (3 states, continuum and grid minima) | continuum ≤ 8.5×10⁻¹¹, grid ≤ 5.3×10⁻¹⁰ |
| tilted march (grid minimum) vs hp's own `gap_min`, 21 states | ≤ 2.9×10⁻⁹ (sampling of ξ, hp's plan) |
| tilted continuum minimum, A 1.45×10⁻³ vs 2.5×10⁻³, 21 states | ≤ 3.4×10⁻¹¹ |
| continuum minimum, M 320 vs M 384, same D | 9×10⁻¹¹ (3.0430), 8×10⁻¹¹ (3.0425), 1.0×10⁻¹⁰ (3.04315, x chart); grid minima differ by 4×10⁻⁸ to 1.6×10⁻⁷ |
| D 3.04315, x chart vs tilted chart (M 384) | 1.528168×10⁻⁶ vs 1.528185×10⁻⁶ (1.6×10⁻¹¹) |
| control, the x equations at D + 10⁻⁴ (`results/g/control_mutate_dD1e-4_3.05_M256.jsonl`) | end mismatch 1.3×10⁻³ against 5.7×10⁻¹¹ unmutated: fires |
| control, tilted march with the chart term dropped | non-finite: fires. At D + 10⁻⁴: mismatch 1.5×10⁻³ against 8.2×10⁻¹¹: fires |

What the two sides of each check share: the stored node states and the equations of `hp/src/model.rs` (and, for the tilted check, the chart's h and β). Nothing of the integrator: hp steps a Taylor series in double-double on its own plan, this code uses DOP853 in float64 on its own samples.

### 2.3 The g table (`results/g_table.csv`; `use` = 1 rows; g/(D − D_c) with D_c = 3.0431231)

{{T:g_table}}

Rows with `used` 0 are the other M or the tilted run at D 3.04315 (agree to 10⁻¹⁰). The three rows above 3.1 (3.1125, 3.11875, 3.125) enter only window 3.125.

### 2.4 The Δ table (`results/delta_table.csv`; all rows ε ≤ 0.7 are used by #1201; the 28 rows D ≤ 3.125 by #1200)

Above: the best rows of `hp/data/delta_dd_lowD.csv` (Δ_hi + Δ_lo as floats), D 3.04315–3.7; the rows 3.72–3.8 have no `change_from_lower_M` and are not used. Below: the converged tilted
states, D 3.0430 down to 3.031 (3.030 left out). Three error models:

| model | σ for a row above | σ for a tilted row | kind |
|---|---|---|---|
| R | max(\|change_from_lower_M\|, 10⁻¹⁰) | max(\|Δ(M384) − Δ(M320)\|, 10⁻¹⁰) where both M exist (3.0430: 1.04×10⁻¹⁰, 3.0425: 1.16×10⁻¹⁰), else 10⁻¹⁰ | resolution change; 10⁻¹⁰ assumed below 3.04 |
| C (primary) | as R | R, and 0.01 × \|Δ − Δ_series\| | the solver's error taken as ≤ 1 % of the difference to the series continued from above |
| S | as R | R, and \|Δ − Δ_series\| | the series' own truncation (not a solver error); conservative |

Why C: the series' tail estimate equals |Δ − Δ_series| to 1 % at 3.038, 3.036, 3.033, 3.031 (runner reports; here 1.992×10⁻⁹, 1.152×10⁻⁸, 9.795×10⁻⁸, 3.235×10⁻⁷ against tail 1.98×10⁻⁹,
1.14×10⁻⁸, 9.72×10⁻⁸, 3.23×10⁻⁷), so the tilted Δ is accurate to a small fraction of it (an inference; the tail estimator is not recomputed here). The tilted rows (Δ, M, D − series):

{{T:delta_tilted}}

## 3. #1200 results

### 3.1 Models and rules

Written before the fits (`PROTOCOL.md`, Part 1). g = Σ_{j=1}^k a_j w^j (+ b·kink), w = √(D − 3) − √(D_c − 3), D_c free (the root); the kinks are functions of u = D − D_c:
|u|^{3/2}, u ln|u|, u·1[u < 0] (a jump in slope). Degree by leave-one-out (every parameter refit, D_c too). Detection: LOO ratio kink/smooth ≤ 0.5 **and** |z| ≥ 6 (amended from 5, §6).
The polynomial in u itself, the issue's wording, does not reach the noise level beyond D 3.045 (D = 3 is 0.043 from D_c): the u-polynomial LOO at window 3.05 is 262 at k 5 and 242 at k 6 (σ units),
and 10⁷ at D ≤ 3.1; it is listed in `results/p1/real_g_*.json` (`u_poly_hatLOO`). A window is *resolved* when its best smooth LOO ≤ 10: windows 3.05, 3.0625, 3.075, 3.125 are; 3.1 is not under the
fixed-D_c LOO the rule uses (its refit LOO is 1.05, so this is a borderline label; it is reported and does not enter the verdict).

### 3.2 Planted truths (smooth base = the LOO-best fit of the real rows; noise = σ_g; 300 smooth and 100 per kink size)

Amended rule (|z| ≥ 6). False positive rate on smooth plants, and s*, the smallest planted size with power ≥ 80 % (sizes 10⁻⁹, 3×10⁻⁹, …, 10⁻⁶):

{{T:p1_planted_g}}

Pre-registered rule (|z| ≥ 5) for the record: false positives reach 7.0 % (|u|^{3/2}) and 5.7 % (jump) at window 3.0625, 5.3 % and 5.0 % at 3.125, above the 5 % bar:

{{T:p1_planted_g_z5}}

The full power curves are `results/tables/p1_planted_g_curves.md`. The kink fits cross-talk (a planted jump is also called |u|^{3/2} at the same size); the table counts each type by its own detection.

### 3.3 Real g

{{T:real_g}}

Columns: window, rows, resolved, smooth degree, smooth LOO, D_c, then for each kink type "LOO ratio / z / verdict" (verdict under |z| ≥ 6; a parenthesis marks a difference at |z| ≥ 5), then the 3σ limit on |s|
(positive and negative sign). Nothing is detected in any window under either |z| threshold. Ratios below 0.5 occur (|u|^{3/2} and the jump at window 3.075, 0.28 and 0.23) with |z| of 2.2 and 1.5:
the planted smooth runs give a LOO ratio ≤ 0.5 alone in 0.7–32 % of realizations, so the ratio alone says nothing. The limits are Δχ² = 9 with χ²_min/(n − p) < 1 (scale 1), so they are noise-limited.
In slope units the jump limit s/0.01 is 1.5×10⁻⁶ (window 3.05) to 5.4×10⁻⁷ (window 3.075), against g′(D_c) = 0.0568.

### 3.4 D_c, step 4 (`scripts/dc_summary.py` → `results/p1/dc_summary.txt`, `dc_slope.json`; fits in `results/p1/real_g_*.json`)

| window | k | D_c (LOO-best smooth) | accepted fits (LOO ≤ 2× best), min .. max | estimator sd (300 planted smooth refits) |
|---|---|---|---|---|
| ≤ 3.05 | 5 | 3.0431230974 | 3.0431230974 .. 3.0431231193 (5 fits) | 7.7×10⁻⁹ |
| ≤ 3.0625 | 6 | 3.0431231070 | 3.0431231068 .. 3.0431231126 (3) | 4.0×10⁻⁹ |
| ≤ 3.075 | 6 | 3.0431231002 | 3.0431231000 .. 3.0431231083 (6) | 3.3×10⁻⁹ |
| ≤ 3.1 (not resolved) | 6 | 3.0431231051 | 3.0431231051 (1) | 3.4×10⁻⁹ |
| ≤ 3.125 (primary: widest resolved) | 10 | **3.0431231060** | 3.0431231060 .. 3.0431231089 (3) | 3.6×10⁻⁹ |

Spread over fit choices (all accepted fits, resolved windows): 3.0431230974 to 3.0431231193 (2.2×10⁻⁸). The u-polynomial at window 3.045 (the one window where it reaches the noise, k 6, LOO 9.4) gives
3.0431230831; its k 4–10 give 3.0431230691 to 3.0431230992. The two rows that bracket the zero, D 3.0430 (g −6.9976×10⁻⁶) and 3.04315 (g +1.5282×10⁻⁶), give 3.0431231137 by linear interpolation.
So D_c = 3.04312311 with a spread over fit choices of about ±3×10⁻⁸ and an estimator error of 4–8×10⁻⁹ (planted noise draws, g's own σ). g′(D_c) = 0.056816 and g″(D_c) = −0.4601 in every resolved window.
#926's line through the last three M 320 gaps had slope 0.05695 and zero 3.043120 (§7).

### 3.5 Δ(D) through D_c

D_c fixed at 3.0431231 (a ±3×10⁻⁶ change moves nothing here: the rows nearest are at u = +2.7×10⁻⁵ and −1.2×10⁻⁴; the check was not rerun). Same families, degrees 1–12, constant term free.
Planted (error model C): false positives ≤ 0.5 % in all windows; s* = 10⁻⁷ for all three kinds in the resolved window (10⁻⁸ not reached at 80 %; the size grid is coarse there). Only window 3.05 is resolved under C
(smooth LOO 6.6, k 6, 18 rows); under S only 3.125 (LOO 8.2, k 10); under R none (LOO 143 at 3.05: 10⁻¹⁰ is too small an error for these rows).

{{T:planted_delta}}

Real, model C (primary):

{{T:real_delta_C}}

Model S and model R are `results/tables/p1_real_delta_S.md` and `p1_real_delta_R.md`: no detection in any window, largest |z| {{MAXZ_D_ALL}}. The 3σ limits in the resolved windows are 4.8×10⁻⁹ to 1.35×10⁻⁸ (C, window 3.05)
and 6.2×10⁻⁹ to 1.2×10⁻⁸ (S, window 3.125); in slope units s/0.01 ≈ 5×10⁻⁷ to 10⁻⁶ against dΔ/dD ≈ 9.8 at 3.031 and 8 at 3.043 (relative 5×10⁻⁸ to 10⁻⁷). These limits come from Δχ² at the best smooth
degree, and are tighter than the detection rule's s* = 10⁻⁷ because they do not need the LOO ratio.
An independent check, from the runners (not recomputed): the tilted Δ against the series continued from above through the closing, 1.03×10⁻¹⁰ and 8×10⁻¹³ at D 3.0430 (M 320, M 384),
1.12×10⁻¹⁰ and 4×10⁻¹² at D 3.0425; the series is built from states above D_c only.

### 3.6 Controls for #1200

| control | expected | result |
|---|---|---|
| planted smooth data | no detection | false positive ≤ 3.3 % (g, amended), ≤ 0.5 % (Δ) |
| planted kinks | detected above s* | §3.2 |
| g → \|g\| on every row (a V of slope jump 0.114), window 3.05 (`--mutate abs`, `results/p1/real_g_mut_abs_3.05.*`) | smooth rejected, jump found | smooth LOO 6.8×10¹⁰ (not resolved); |u|^{3/2}: ratio 0.057, z 5.9×10⁵; jump: ratio 0.0, z −6.1×10⁵: **fires** |
| real rows + planted jump 6×10⁻⁷ = 20 s* (`--mutate inject --inject_fam KJ`, `results/p1/real_g_mut_injectKJ_3.05.*`) | jump detected | jump ratio 0.0, z −175; |u|^{3/2} also (0.057, z 160); u ln\|u\| not: **fires** |
| real rows + planted |u|^{3/2} 2×10⁻⁶ (`..._injectK32_3.05.*`) | detected | ratio 0.0, z 724 (jump also: 0.043, z −344): **fires** |
| real rows + planted u ln\|u\| 6×10⁻⁶ (`..._injectKL_3.05.*`) | detected | ratio 0.0, z −758, the others not: **fires** |
| x or tilted march with D + 10⁻⁴ or the chart term dropped | fails the end check | §2.2: fires |
| f64 against `la.lstsq` (double-double), 20 planted realizations per window and four Part 2 families | same fit | curve ≤ 1.5×10⁻¹⁵ relative, D_c identical; LOO ≤ 10⁻⁵ relative (one float64 LOO was refused by the 1 − h < 10⁻⁸ guard, i.e. infinite, where double-double gave a finite value) (`results/p1/spotcheck_f64_vs_dd.json`) |
| hat-matrix LOO (D_c fixed) against refit LOO, 20 planted realizations, window 3.05 | same decisions | same kink flags 20/20, same best k 7/20 (hat LOO is 0.43× the refit LOO: optimistic) |

## 4. #1201 results

### 4.1 Models, rules, planted identification

Families on ε = D − 3 (`PROTOCOL.md`, Part 2): F = Σ_{k=0}^K b_k ε^{k/2} (finite limit); P = ε^p Σ_{k=0}^K a_k ε^k, p ∈ (0.02, 1.2); Q = Δ₀ + ε^q Σ_{k=0}^K a_k ε^k, q ∈ (0.05, 1.2);
L = F + c ε^{j/2} ln ε, j 1–4. "Finite limit" = best LOO of F, Q, L; "power law" = P; verdict by a factor 2 in LOO. Windows ε_max 0.05, 0.1, 0.2, 0.4, 0.7 (18, 25, 31, 35, 45 rows). Planted identification
(model C; plants are the real best fit of each family in the window; 100 draws per cell):

{{T:p2_planted}}

### 4.2 Real data: the leave-one-out comparison (all 15 cells)

{{T:p2_real}}

LOO values are in σ² units. Only window 0.05 under model C has a family at the noise level (F, LOO 6.6, K 6); under R no family does there (F 143: 10⁻¹⁰ is too small an error), under S F reaches 60.
In the windows ε_max ≥ 0.1 every family is misfit-limited (F's LOO 10²–10¹⁰), so the verdict there ranks approximants. P puts p at or near its lower bound in the windows ≤ 0.2 (0.020–0.061), i.e. it
approaches a finite limit, and never gets near 0.15 (best p 0.022, 0.035, 0.061, 0.069, 0.090 at C, rising with the window). The verdict is "finite" in every cell, but the planted bar is missed in window 0.05:
**undecided by the rule**.

### 4.3 The power law at fixed p, and the published curve (`scripts/p2_pprofile.py`, Amendment 4)

{{T:p2_pprofile}}

The χ² column is for the weighted fit with p fixed and the best K ≤ 6, on 18 rows (7 free coefficients, ν = 11). Model C: p ≥ 0.03 is excluded by Δχ² ≥ 800; model R by 1300; model S allows p up to at least 0.05
(χ² 7.6; 70 at 0.1) and excludes 0.1 and 0.15 (235). The pure law A ε^p (K = 0) gives p = 0.144 but misses every row by 10⁻²; 3.878 ε^0.15 lies 0.0201 below the row at D 3.031.
Plants with P at fixed p (coefficients fitted to the real rows at that p), 100 draws, error model C:

{{T:p2_plantedP}}

Windows 0.05 and 0.1: a power law with p = 0.1 or 0.15 would be called "power" every time (and its p recovered to 10⁻³). The real rows are called "finite". (Window 0.2: those plants are poorly fit curves, K 1–3, and the selection says
"undecided"; not informative.)

### 4.4 The decisive ε for one extra converged point (error 10⁻⁶)

Rule (pairwise): ε* = the largest ε below 0.031 with |Δ_F − Δ_P| ≥ 10⁻⁵ for the real best F and P fits, and its planted check (refit both on noise draws from a plant of F, resp. P; add a point at ε*; fraction with z ≥ 10):

{{T:p2_extra}}

Over error models (window 0.05 / 0.1): ε* = 0.0185 / 0.0253 (R), 0.0196 / 0.0268 (C), 0.0233 / 0.0301 (S); in windows ≥ 0.2 it is 0.031, the data's edge, because P misses the rows there.
**The claim fails its own planted check in the resolved window**: F plants are separated from P at z ≥ 10 in 1 % of draws, P plants in 32 %, because the refit's extrapolation is biased (F: −1.9×10⁻⁵ at D 3.02, −0.029 at D 3) when its K is chosen by LOO. It passes only in windows ≥ 0.2 (and for F alone at 0.1), where no family resolves the rows.

Amendment 3 (identification with the extra point included, the three plants F, P, Q, 100 draws, model C):

{{T:p2_withpoint}}

At window 0.05 (model C only; R and S not run) the point separates all three at ≥ 90 % from ε_x = 0.010 (D 3.010) down; at 0.015 P is 86 %. **Next D that decides it: 3.010** (a solve at D 3.010, M ≥ 384, error ≤ 10⁻⁶).
At window 0.1 every ε_x in the grid decides it, but that window is misfit-limited on the real rows.

### 4.5 Predictions at D 3.02, 3.01 and 3

Best fit of each family by LOO, per window and error model: `results/tables/p2_pred.md` (all 60 fits), summarized here:

{{T:p2_pred_spread}}

Window 0.05, model C: F 2.20330 / 2.06419 / 1.84782, P 2.20329 / 2.06363 / 0, Q 2.20329 / 2.06390 / 1.83006 (D 3.02 / 3.01 / 3). Planted bias of the F refit's prediction (the K chosen by LOO differs from the plant's):
−1.9×10⁻⁵ at D 3.02, −4.7×10⁻⁴ at 3.01, −0.029 at 3 (window 0.05); −1.3×10⁻⁵, −2.9×10⁻⁴, −0.024 (window 0.1). The estimator sd of the same refits (bootstrap from the F plant) is 1.6×10⁻⁷, 2.1×10⁻⁶, 6.4×10⁻⁵ (window 0.05),
so the bias, not the sd, is the error of the extrapolation. The L family at D 3 is unstable (2–44); ignore it there. P gives 0 at D 3 by construction.
At D 3.02 every family and every window ≤ 0.1 agrees, 2.2033 (the series' continuation in `notes/LOW_D_CONTINUE.md` is 2.203344859, tail 4.1×10⁻⁵). **Δ(3) ≈ 1.85 (F), 1.83 (Q), spread 1.82–1.87 over R, C, S and windows 0.05, 0.1; 1.74–1.87 over all five windows; the planted bias is −0.03.**

The issue's rough table, from the best F fit (`results/tables/p2_issue_table.md`):

{{T:p2_issue_table}}

### 4.6 Controls for #1201

{{T:p2_controls}}

- `swap` (the Δ of the rows at D 3.0475 and 3.062 interchanged): the LOO of every family rises by a factor 10⁷ to 10¹⁵ and the verdict becomes undecided: **fires**.
- `noerr` (all σ = 10⁻⁶): the protocol said the verdict must become "undecided". **It does not: it stays "finite"** (window 0.05: LOO 6.4×10⁻⁷ vs 2.1×10⁻⁶, ratio 0.31). Cause: the rule compares LOO ratios without requiring the winning LOO to be at the noise level; with σ = 10⁻⁶
  every family has LOO ≪ 1 and the ratio is a ratio of two overfit numbers. This is a defect of the pre-registered rule, found by its control; it is reported, not repaired. It does not change the verdict "undecided", which comes from the identification bar. It does mean that a "finite"
  family verdict in a misfit window (LOO ≫ 1) or an over-resolved one (LOO ≪ 1) carries little weight, and that only window 0.05, model C, is a noise-level comparison.
- Planted truths: §4.1, §4.3.

## 5. What could not be done

- D 3.030 (not converged) is left out, as told. The tilted rows end at D 3.031.
- g rows at D 3.04335–3.044375 are hp's stored records, not recomputed (the states are not in the raw repository). The tilted g is my float64 march of the valley segment, not hp's plan (cross-checks in §2.2).
- g above D 3.125 and Δ's rows 3.72–3.8 are not used (no error for the latter). I1193's E2 table has valley gaps to D 4 (grid minima from its own march), not used.
- The planted runs for Δ (#1200 step 3) and for #1201 use error model C only; models R and S are real-data runs.
- Nothing was pushed (no credentials). The raw-data folder name for the push is for t5 to choose.
- No solve, no build of hp, no subagent.

## 6. Amendments to the pass rules (all dated before the data they affect were read; full text in Appendix A)

| # | clock (UTC) | change | reason |
|---|---|---|---|
| 1 | 15:08:24 | smooth part in w = √(D − 3) − √(D_c − 3) instead of u; k_max 10 (g), 12 (Δ); windows 3.05–3.125; a window is *resolved* if its best smooth LOO ≤ 10 | D = 3 lies 0.043 below D_c; the u-polynomial is misfit-limited beyond D 3.045 (a timing run showed LOO 10⁷) |
| 2 | 15:27:39 | R2 becomes \|z\| ≥ 6 | false positives 7.0 % and 5.7 % at window 3.0625 under \|z\| ≥ 5 (kink term absorbs a missing smooth term); real kink statistics of windows ≥ 3.0625 not read |
| 3 | {{AMEND3}} | add planted identification with the extra point | the pairwise check failed its planted test |
| 4 | {{AMEND4}} | add fixed-p profile and plants | the real P fit puts p at its bound |

No threshold was moved after a real-data kink statistic was read. Amendments 3 and 4 are additive. Amendment 3 was written after the pairwise extra-point check (`extra_*`) had been read and after its own run (`withpoint`) had been launched, before that run's results were read;
Amendment 4 after the real p profile had been read (its purpose is to say what the profile means) and before its own plants were run.

## 7. Discrepancies with the notes and the issues

1. **D_c.** g's zero is 3.0431231 (§3.4); `LOW_D.md` §17 / #926 give 3.043120 (spread 3.043108–3.043122) from a line through gaps above the closing. Ours is 3.1×10⁻⁶ higher and 1.1×10⁻⁶ above the top of that spread; its slope there (0.05695) is 0.2 % above ours (0.056816).
   The spread of #926 was over fit choices and an extrapolation; the zero here is bracketed by rows on both sides.
2. **The runners' "min(c − x)"** (`gap_min`, e.g. −3.529×10⁻⁵ at D 3.0425 M 384; the issue table's −6.03×10⁻⁴ at 3.033 and −7.31×10⁻⁴ at 3.031) is the grid minimum. The continuum minimum is lower by 0 to 3.8×10⁻⁷ (−3.5492×10⁻⁵, −6.0354×10⁻⁴, −7.3124×10⁻⁴). #926's table has the same two columns ("on the grid", "between grid points"); the issue table's g/(D − D_c) column changes in the 4th digit.
3. **#1200's "g/(D − 3.0431)"** at 3.1 is 0.0498 here (issue 0.050), at 3.033 0.0596 (0.060): consistent.
4. **#1201's "Δ(3) ≈ 1.7"** is the one-term √ε estimate (Δ = Δ₀ + 3.46 √ε gives 1.71 at ε = 0.031). The √ε·dΔ/dD column is 1.43, 1.69, 1.72, 1.73 here too (the issue: 1.44, 1.69, 1.72, 1.73), but it has not levelled off,
   and the multi-term fits give 1.83–1.85 (bias −0.03, spread ±0.03).
5. **#1201's "they differ at 3.02 by about 0.009"**: in the windows where a family fits (≤ 0.1) F, P and Q differ by < 10⁻⁴ at D 3.02; 0.0081 appears only in the 0.7 window (P 2.1948 vs F 2.2029) where P misses the rows by 10⁻²–10⁻⁴.
6. **The pre-registered rule of #1200 failed its false-positive bar** (|z| ≥ 5, window 3.0625 and 3.125); amended (§6).
7. **The `noerr` control of #1201 fails** (§4.6): a defect of the family rule.
8. **Window 3.1 is not "resolved"** under the fixed-D_c hat LOO the rule specifies, while its refit LOO is 1.05; the label is borderline and does not enter the verdict (the same conclusion holds if it does: no detection, largest |z| 2.2).
9. The runner-reported tilted Δ − series (2.5×10⁻¹¹ at 3.040; 6.7×10⁻¹⁰ at 3.03875; 1.99×10⁻⁹ at 3.038; 1.15×10⁻⁸ at 3.036; 2.42×10⁻⁸ at 3.035; 9.8×10⁻⁸ at 3.033; 1.33×10⁻⁷ at 3.0325; 3.235×10⁻⁷ at 3.031) are reproduced from the stored records (`delta_table.csv`).

## 8. Error bars in this report

| ± or limit | kind |
|---|---|
| σ_g | resolution change (M, A) with a floor 3×10⁻¹⁰; 10⁻⁹ assumed for hp's stored records |
| σ_Δ, models R, C, S | R: resolution change (10⁻¹⁰ floor, assumed below 3.04); C: 1 % of the series difference; S: the series difference (its truncation) |
| estimator sd of D_c, of predictions | standard deviation over 100–300 refits of planted noise draws |
| spread of D_c, of Δ(3.02), Δ(3.01), Δ(3), of ε* | minimum to maximum over fit choices (family, degree, window, error model); not a bound |
| 3σ kink limits | Δχ² = 9 profile at the best smooth degree (scale 1); conditional on the smooth model and σ |
| s*, identification rates, FP rates | simulation counts out of 100–300 |
| planted bias of F | mean of 100 refits minus the plant |
| no bound in this report is a rigorous enclosure |  |

## 9. Files and commands

`scripts/reproduce.sh` lists the exact commands in the order they were run (the long steps are `scripts/run_planted_g.sh`, `run_delta.sh`, `run_planted_p2.sh`, `run_plantedP.sh`). Where each result lives:

| what | file |
|---|---|
| g rows, Δ rows, with sources and σ | `results/g_table.csv`, `results/delta_table.csv`; the 55 tilted records `results/tilted_all_records.csv` |
| marched g per state | `results/g/g_above.jsonl` (75 states), `results/g/g_below_A{1.45e-3,2.5e-3}.jsonl` (21 each); cross-checks `results/g_crosscheck.md` |
| #1200 planted, real | `results/p1/planted_g_*.json`, `planted_delta_*.json`, `real_g_*.json`, `real_delta_{C,R,S}.json`, `dc_summary.txt`, `dc_slope.json`, `spotcheck_f64_vs_dd.json` |
| #1201 planted, real | `results/p2/planted_*_C.json`, `real_{C,R,S}.json`, `extra_*_C.json`, `withpoint_*_C.json`, `plantedP_*.json`, `pprofile_*.json`, `real_C_mut_*.json` |
| tables in this report | `results/tables/*.md` (made by `make_tables.py`, `p2_summary.py`); key numbers `results/key_numbers.json` |
| the issues and #1153's comments as read | `issues/` |

---

## Appendix A: the pass rules and amendments, verbatim (`PROTOCOL.md`)

{{PROTOCOL}}
