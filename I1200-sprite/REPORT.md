# #1200 and #1201: smoothness through the sonic closing, and the law of Δ as D → 3 (desk work, no solve)

Sprite for t5, 2026-12-05 14:48 to 16:02 UTC. Code `choptuik-large-d` main at 652d97d4 (untouched, no commit, nothing pushed or posted). Everything below is in
`~/out1200`: scripts in `scripts/`, outputs in `results/`, the rules in `PROTOCOL.md` (copied in Appendix A), the issues in `issues/`, a blobless clone of the raw-data repository in `raw/`
(read only; the files used are named in each table). Python `~/venv` (numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, multidouble 6.8.0), at most 4 processes at once, each under `nice -n 10`.
Outputs have not been pushed to the raw-data repository (no credentials); `~/out1200/{scripts,results,PROTOCOL.md,REPORT.md}` is the folder to push as `I1200-sprite/` (t5).

## 0. Verdicts

**#1200: the family is smooth through the sonic closing. No kink was detected in g or in Δ, and the largest kinks the data exclude are small.**

| claim | result | kind of number | where |
|---|---|---|---|
| g(D) smooth through D_c | smooth preferred in all 4 resolved windows (D ≤ 3.05, 3.0625, 3.075, 3.125; 18–28 rows). Largest \|z\| of any kink term 3.3; the rule needs \|z\| ≥ 6 (and ≥ 5 by the first rule) together with a LOO ratio ≤ 0.5. | model comparison (leave-one-out, Wald z) | §3.3, `results/tables/p1_real_g_*.md` |
| largest kink g excludes (3σ, \|s\| = the kink term's size at \|D − D_c\| = 0.01) | jump in slope 5.4×10⁻⁹ to 1.5×10⁻⁸; \|u\|^{3/2}: 6.6×10⁻⁹ to 2.6×10⁻⁸; u ln\|u\|: 1.4×10⁻⁸ to 2.6×10⁻⁸ (range over the 4 resolved windows) | Δχ² = 9 profile at the best smooth degree, χ² scale 1 | §3.3 |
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
  `.npz` states (`hp/data/lowD_states`, raw `T82-win`, `I945-win2`, `I1014-dh170`). The marched state matches the stored next node to ≤ 2.4×10⁻¹⁰ (relative, every segment of 75 states).
- **Below the closing (tilted chart), `scripts/tilt_g.py`.** The valley segment 0.01 → 0.02 of each converged tilted state (raw `I1153-dh610/pilot`, `I1153-macm3/m384`) is marched in ξ with
  x = ξ + h(θ)β(ξ), β = 16 s²(1 − s)², h′ = A(φ − ⟨φ⟩), φ = exp(κ(cos 2(θ − θ_v) − 1)), κ = 5.5, θ_v the valley's grid angle at the start node; the transformed equations are those of
  `I1153-mac/probes/p2_tilt_segment.py` (re-derived, own code): u_x = u_ξ/x_ξ, u_θ|_x = u_θ|_ξ − x_θ u_x. c − x is taken at the true x(ξ, θ_j) of each grid angle; the minimum over θ is
  taken of f(θ) = c(θ) − ξ − h(θ)β(ξ), which is periodic. This is the same minimum over the (x, θ) domain, since (ξ, θ) → (x, θ) is a bijection where x_ξ > 0 (the tilt margin below stays > 0: least 2.6×10⁻⁴ at A 1.45×10⁻³, 3.8×10⁻⁴ at A 2.5×10⁻³).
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

| D | side | M | used | g (continuum) | σ_g | g (grid) | g/(D−3.0431231) | source |
|---|---|---|---|---|---|---|---|---|
| 3.031 | below | 320 | 1 | -7.312438e-04 | 3.0e-10 | -7.312414e-04 | 0.06032 | recomputed tilt_g.py p5x_D3.0310_M320.npz A=0.0025 |
| 3.0325 | below | 320 | 1 | -6.351476e-04 | 3.0e-10 | -6.347699e-04 | 0.05979 | recomputed tilt_g.py p5x_D3.0325_M320.npz A=0.00145 |
| 3.033 | below | 384 | 1 | -6.035431e-04 | 3.0e-10 | -6.033286e-04 | 0.05962 | recomputed tilt_g.py q384_D3.0330_M384.npz A=0.00145 |
| 3.035 | below | 320 | 1 | -4.790845e-04 | 3.0e-10 | -4.790185e-04 | 0.05898 | recomputed tilt_g.py p5x_D3.0350_M320.npz A=0.00145 |
| 3.036 | below | 384 | 1 | -4.179523e-04 | 3.0e-10 | -4.177492e-04 | 0.05868 | recomputed tilt_g.py q384_D3.0360_M384.npz A=0.00145 |
| 3.038 | below | 384 | 1 | -2.976744e-04 | 3.0e-10 | -2.976199e-04 | 0.05810 | recomputed tilt_g.py q384_D3.0380_M384.npz A=0.00145 |
| 3.03875 | below | 320 | 1 | -2.532063e-04 | 3.0e-10 | -2.531323e-04 | 0.05790 | recomputed tilt_g.py p5x_D3.038750_M320.npz A=0.00145 |
| 3.04 | below | 320 | 1 | -1.798086e-04 | 3.0e-10 | -1.794504e-04 | 0.05757 | recomputed tilt_g.py p5sr_D3.0400_M320.npz A=0.00145 |
| 3.0425 | below | 384 | 1 | -3.549233e-05 | 3.0e-10 | -3.529356e-05 | 0.05696 | recomputed tilt_g.py pilot_D3.0425_M384.npz A=0.00145 |
| 3.043 | below | 384 | 1 | -6.997564e-06 | 3.0e-10 | -6.913409e-06 | 0.05684 | recomputed tilt_g.py pilot_D3.0430_M384.npz A=0.00145 |
| 3.04315 | above | 384 | 1 | 1.528168e-06 | 3.0e-10 | 1.587484e-06 | 0.05681 | recomputed march_g.py lowD343_D3.043150_M384.npz |
| 3.04315 | above | 384 | 0 | 1.528185e-06 | 3.0e-10 | 1.587485e-06 | 0.05681 | recomputed tilt_g.py pilot_D3.043150_M384.npz A=0.00145 |
| 3.04335 | above | 384 | 1 | 1.287975e-05 | 1.0e-09 | 1.291275e-05 | 0.05676 | stored hp stepper record I933-win2/gap_M384.jsonl (state not in the ra |
| 3.04335 | above | 320 | 0 | 1.287965e-05 | 1.0e-09 | 1.309667e-05 | 0.05676 | stored hp stepper record I926-mac/depth_M320.jsonl (state not in the r |
| 3.04355 | above | 384 | 1 | 2.421313e-05 | 1.0e-09 | 2.422750e-05 | 0.05672 | stored hp stepper record I933-win2/gap_M384.jsonl (state not in the ra |
| 3.04355 | above | 320 | 0 | 2.421302e-05 | 1.0e-09 | 2.449190e-05 | 0.05672 | stored hp stepper record I926-mac/depth_M320.jsonl (state not in the r |
| 3.04375 | above | 384 | 1 | 3.552849e-05 | 1.0e-09 | 3.553188e-05 | 0.05667 | stored hp stepper record I933-win2/gap_M384.jsonl (state not in the ra |
| 3.04375 | above | 320 | 0 | 3.552838e-05 | 1.0e-09 | 3.587670e-05 | 0.05667 | stored hp stepper record I926-mac/depth_M320.jsonl (state not in the r |
| 3.04438 | above | 320 | 1 | 7.077465e-05 | 1.0e-09 | 7.103961e-05 | 0.05653 | stored hp stepper record I926-mac/depth_M320.jsonl (state not in the r |
| 3.045 | above | 384 | 1 | 1.058520e-04 | 3.0e-10 | 1.059569e-04 | 0.05640 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0450_M384.npz |
| 3.0475 | above | 384 | 1 | 2.445667e-04 | 3.0e-10 | 2.445671e-04 | 0.05588 | recomputed march_g.py lowD1014b_D3.0475_M384.npz,lowDhm_x0.000157-0.97 |
| 3.05 | above | 384 | 1 | 3.809400e-04 | 3.0e-10 | 3.810961e-04 | 0.05539 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0500_M384.npz |
| 3.05625 | above | 320 | 1 | 7.131424e-04 | 3.0e-10 | 7.131779e-04 | 0.05433 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0562_M320.npz |
| 3.0625 | above | 320 | 1 | 1.035084e-03 | 3.0e-10 | 1.035249e-03 | 0.05342 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0625_M320.npz,lowDhm_x |
| 3.06875 | above | 320 | 1 | 1.348805e-03 | 3.0e-10 | 1.349046e-03 | 0.05263 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0688_M320_rn.npz,lowDh |
| 3.075 | above | 320 | 1 | 1.655758e-03 | 3.0e-10 | 1.655965e-03 | 0.05194 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0750_M320_rn.npz,lowDh |
| 3.08125 | above | 320 | 1 | 1.957005e-03 | 3.0e-10 | 1.957100e-03 | 0.05133 | recomputed march_g.py lowDhm_x0.000157-0.975_D3.0812_M320_rn.npz,lowDh |
| 3.0875 | above | 320 | 1 | 2.253343e-03 | 3.0e-10 | 2.253347e-03 | 0.05078 | recomputed march_g.py lowDhm_x0.000313-0.95_D3.0875_M320.npz,lowDhm_x0 |
| 3.1 | above | 320 | 1 | 2.833606e-03 | 3.0e-10 | 2.834122e-03 | 0.04982 | recomputed march_g.py lowDhm_x0.000313-0.95_D3.1000_M320.npz,lowDhm_x0 |
| 3.1125 | above | 256 | 1 | 3.400083e-03 | 5.5e-10 | 3.400239e-03 | 0.04901 | recomputed march_g.py lowDhm_x0.000313-0.95_D3.1125_M256.npz |
| 3.11875 | above | 256 | 1 | 3.678927e-03 | 4.8e-10 | 3.679308e-03 | 0.04865 | recomputed march_g.py lowDhm_x0.000313-0.95_D3.1187_M256.npz,lowDhm_x0 |
| 3.125 | above | 256 | 1 | 3.955164e-03 | 3.8e-10 | 3.955197e-03 | 0.04831 | recomputed march_g.py lowDhm_x0.000313-0.95_D3.1250_M256_rn.npz,lowDhm |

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

| D | M | Δ | σ_R | σ_C | σ_S | series Δ | Δ − series |
|---|---|---|---|---|---|---|---|
| 3.031 | 320 | 2.3231651839798 | 1.00e-10 | 3.24e-09 | 3.24e-07 | 2.323165507493 | -3.235e-07 |
| 3.0325 | 320 | 2.3376979781382 | 1.00e-10 | 1.33e-09 | 1.33e-07 | 2.337698111087 | -1.329e-07 |
| 3.033 | 384 | 2.3424617826775 | 1.00e-10 | 9.79e-10 | 9.79e-08 | 2.342461880624 | -9.795e-08 |
| 3.035 | 320 | 2.3611338403965 | 1.00e-10 | 2.42e-10 | 2.42e-08 | 2.3611338646 | -2.420e-08 |
| 3.036 | 384 | 2.3702492724118 | 1.00e-10 | 1.15e-10 | 1.15e-08 | 2.370249283932 | -1.152e-08 |
| 3.038 | 384 | 2.3880634597420 | 1.00e-10 | 1.00e-10 | 1.99e-09 | 2.388063461734 | -1.992e-09 |
| 3.03875 | 320 | 2.3946063639023 | 1.00e-10 | 1.00e-10 | 6.69e-10 | 2.394606364571 | -6.687e-10 |
| 3.04 | 320 | 2.4053516530506 | 1.00e-10 | 1.00e-10 | 1.00e-10 | 2.405351653076 | -2.540e-11 |
| 3.0425 | 384 | 2.4262710359508 | 1.16e-10 | 1.16e-10 | 1.16e-10 | 2.426271035955 | -4.173e-12 |
| 3.043 | 384 | 2.4303673605152 | 1.04e-10 | 1.04e-10 | 1.04e-10 | 2.430367360516 | -8.247e-13 |

## 3. #1200 results

### 3.1 Models and rules

Written before the fits (`PROTOCOL.md`, Part 1). g = Σ_{j=1}^k a_j w^j (+ b·kink), w = √(D − 3) − √(D_c − 3), D_c free (the root); the kinks are functions of u = D − D_c:
|u|^{3/2}, u ln|u|, u·1[u < 0] (a jump in slope). Degree by leave-one-out (every parameter refit, D_c too). Detection: LOO ratio kink/smooth ≤ 0.5 **and** |z| ≥ 6 (amended from 5, §6).
The polynomial in u itself, the issue's wording, does not reach the noise level beyond D 3.045 (D = 3 is 0.043 from D_c): the u-polynomial LOO at window 3.05 is 262 at k 5 and 242 at k 6 (σ units),
and 10⁷ at D ≤ 3.1; it is listed in `results/p1/real_g_*.json` (`u_poly_hatLOO`). A window is *resolved* when its best smooth LOO ≤ 10: windows 3.05, 3.0625, 3.075, 3.125 are; 3.1 is not under the
fixed-D_c LOO the rule uses (its refit LOO is 1.05, so this is a borderline label; it is reported and does not enter the verdict).

### 3.2 Planted truths (smooth base = the LOO-best fit of the real rows; noise = σ_g; 300 smooth and 100 per kink size)

Amended rule (|z| ≥ 6). False positive rate on smooth plants, and s*, the smallest planted size with power ≥ 80 % (sizes 10⁻⁹, 3×10⁻⁹, …, 10⁻⁶):

| window D ≤ | rows | base k | base LOO | FP |u|^1.5 | FP u ln|u| | FP jump | s* |u|^1.5 | s* u ln|u| | s* jump | sd(D_c) smooth plants |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.05 | 18 | 5 | 2.10e+00 | 0.003 | 0.000 | 0.000 | 1e-07 | 3e-07 | 3e-08 | 7.7e-09 |
| 3.0625 | 20 | 6 | 2.87e+00 | 0.030 | 0.000 | 0.030 | 3e-08 | 1e-07 | 3e-08 | 4.0e-09 |
| 3.075 | 22 | 6 | 3.91e+00 | 0.003 | 0.000 | 0.000 | 3e-08 | 3e-08 | 3e-08 | 3.3e-09 |
| 3.1 | 25 | 6 | 1.05e+00 | 0.003 | 0.000 | 0.000 | 3e-08 | 3e-08 | 1e-08 | 3.4e-09 |
| 3.125 | 28 | 10 | 6.81e-01 | 0.033 | 0.000 | 0.020 | 3e-08 | 1e-07 | 3e-08 | 3.6e-09 |

Pre-registered rule (|z| ≥ 5) for the record: false positives reach 7.0 % (|u|^{3/2}) and 5.7 % (jump) at window 3.0625, 5.3 % and 5.0 % at 3.125, above the 5 % bar:

| window D ≤ | rows | base k | base LOO | FP |u|^1.5 | FP u ln|u| | FP jump | s* |u|^1.5 | s* u ln|u| | s* jump | sd(D_c) smooth plants |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.05 | 18 | 5 | 2.10e+00 | 0.003 | 0.000 | 0.007 | 1e-07 | 3e-07 | 3e-08 | 7.7e-09 |
| 3.0625 | 20 | 6 | 2.87e+00 | 0.070 | 0.000 | 0.057 | 3e-08 | 1e-07 | 3e-08 | 4.0e-09 |
| 3.075 | 22 | 6 | 3.91e+00 | 0.017 | 0.000 | 0.000 | 3e-08 | 3e-08 | 3e-08 | 3.3e-09 |
| 3.1 | 25 | 6 | 1.05e+00 | 0.020 | 0.000 | 0.010 | 3e-08 | 3e-08 | 1e-08 | 3.4e-09 |
| 3.125 | 28 | 10 | 6.81e-01 | 0.053 | 0.000 | 0.050 | 3e-08 | 1e-07 | 3e-08 | 3.6e-09 |

The full power curves are `results/tables/p1_planted_g_curves.md`. The kink fits cross-talk (a planted jump is also called |u|^{3/2} at the same size); the table counts each type by its own detection.

### 3.3 Real g

| window | rows | resolved | k | smooth LOO | D_c | |u|^1.5: LOO ratio / z / verdict | u ln|u|: ratio / z / verdict | jump: ratio / z / verdict | 3σ limit on |s| (+/−): |u|^1.5 | u ln|u| | jump |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.05 | 18 | yes | 5 | 2.1 | 3.043123097 | 0.64 / -0.4 / no | 3.28 / -0.2 / no | 0.70 / -1.2 / no | 2.42e-08 / 2.59e-08 | 2.64e-08 / 2.58e-08 | 1.46e-08 / 1.55e-08 |
| 3.0625 | 20 | yes | 6 | 2.87 | 3.043123107 | 5.67 / 3.3 / no | 1.71 / 0.1 / no | 1.30 / -1.8 / no | 2.30e-08 / 2.40e-08 | 2.40e-08 / 2.34e-08 | 1.48e-08 / 1.54e-08 |
| 3.075 | 22 | yes | 6 | 3.91 | 3.043123100 | 0.28 / 2.2 / no | 1.92 / 0.4 / no | 0.23 / -1.5 / no | 6.57e-09 / 7.73e-09 | 1.57e-08 / 1.36e-08 | 5.40e-09 / 6.25e-09 |
| 3.1 | 25 | no | 6 | 1.05 | 3.043123105 | 19.01 / 2.2 / no | 26.94 / -0.2 / no | 2.17 / -1.6 / no | 8.70e-09 / 7.79e-09 | 1.51e-08 / 7.83e-09 | 7.36e-09 / 6.33e-09 |
| 3.125 | 28 | yes | 10 | 0.681 | 3.043123106 | 1.19 / 2.9 / no | 2.10 / -0.3 / no | 2.51 / -1.9 / no | 1.24e-08 / 1.23e-08 | 1.99e-08 / 1.86e-08 | 9.25e-09 / 9.15e-09 |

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

| window D ≤ | rows | base k | base LOO | FP |u|^1.5 | FP u ln|u| | FP jump | s* |u|^1.5 | s* u ln|u| | s* jump | sd(D_c) smooth plants |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.05 | 18 | 6 | 6.58e+00 | 0.000 | 0.000 | 0.000 | 1e-07 | 1e-07 | 1e-07 |  |
| 3.0625 | 20 | 8 | 2.27e+02 | 0.000 | 0.000 | 0.000 | 1e-07 | 1e-07 | 1e-07 |  |
| 3.075 | 22 | 8 | 2.57e+03 | 0.005 | 0.000 | 0.000 | 1e-06 | 1e-07 | 1e-07 |  |
| 3.1 | 25 | 9 | 3.00e+04 | 0.000 | 0.000 | 0.000 | 1e-07 | 1e-07 | 1e-07 |  |
| 3.125 | 28 | 11 | 1.85e+01 | 0.000 | 0.000 | 0.000 | 1e-07 | 1e-07 | 1e-08 |  |

Real, model C (primary):

| window | rows | resolved | k | smooth LOO | D_c (fixed) | |u|^1.5: LOO ratio / z / verdict | u ln|u|: ratio / z / verdict | jump: ratio / z / verdict | 3σ limit on |s| (+/−): |u|^1.5 | u ln|u| | jump |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.05 | 18 | yes | 6 | 6.58 | 3.043123100 | 9.18 / 0.6 / no | 0.51 / -0.4 / no | 1.92 / -0.5 / no | 1.31e-08 / 8.90e-09 | 1.35e-08 / 1.00e-08 | 6.94e-09 / 4.83e-09 |
| 3.0625 | 20 | no | 8 | 227 | 3.043123100 | 0.65 / 1.4 / no | 39.90 / -0.3 / no | 0.80 / -1.3 / no | 1.89e-08 / 9.21e-09 | 1.09e-08 / 7.33e-09 | 9.10e-09 / 4.79e-09 |
| 3.075 | 22 | no | 8 | 2.57e+03 | 3.043123100 | 1.59 / 1.6 / no | 3.32 / -0.1 / no | 1.80 / -1.5 / no | 1.33e-08 / 4.74e-09 | 7.00e-09 / 6.71e-09 | 7.51e-09 / 2.90e-09 |
| 3.1 | 25 | no | 9 | 3e+04 | 3.043123100 | 0.00 / 2.0 / no | 1.02 / -0.0 / no | 0.05 / -1.8 / no | 9.83e-09 / 2.87e-09 | 6.19e-09 / 6.17e-09 | 6.18e-09 / 1.93e-09 |
| 3.125 | 28 | no | 11 | 18.5 | 3.043123100 | 2.54 / 2.9 / no | 1.53 / 0.3 / no | 4.05 / -2.7 / no | 9.04e-09 / 3.52e-09 | 5.46e-09 / 6.61e-09 | 5.60e-09 / 2.32e-09 |

Model S and model R are `results/tables/p1_real_delta_S.md` and `p1_real_delta_R.md`: no detection in any window, largest |z| 2.9. The 3σ limits in the resolved windows are 4.8×10⁻⁹ to 1.35×10⁻⁸ (C, window 3.05)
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

| ε_max | truth family | its class | → finite | → power | → undecided | identified |
|---|---|---|---|---|---|---|
| 0.05 | F | finite | 65 | 15 | 20 | 0.65 |
| 0.05 | P | power | 45 | 24 | 31 | 0.24 |
| 0.05 | Q | finite | 79 | 4 | 17 | 0.79 |
| 0.1 | F | finite | 100 | 0 | 0 | 1.00 |
| 0.1 | P | power | 0 | 100 | 0 | 1.00 |
| 0.1 | Q | finite | 100 | 0 | 0 | 1.00 |
| 0.2 | F | finite | 100 | 0 | 0 | 1.00 |
| 0.2 | P | power | 0 | 100 | 0 | 1.00 |
| 0.2 | Q | finite | 100 | 0 | 0 | 1.00 |
| 0.4 | F | finite | 100 | 0 | 0 | 1.00 |
| 0.4 | P | power | 0 | 100 | 0 | 1.00 |
| 0.4 | Q | finite | 100 | 0 | 0 | 1.00 |
| 0.7 | F | finite | 100 | 0 | 0 | 1.00 |
| 0.7 | P | power | 0 | 100 | 0 | 1.00 |
| 0.7 | Q | finite | 100 | 0 | 0 | 1.00 |

### 4.2 Real data: the leave-one-out comparison (all 15 cells)

| error model | ε_max | rows | verdict | LOO finite (min F,Q,L) | LOO power (P) | F | P | Q | L | ε* (F vs P ≥ 1e-5) |
|---|---|---|---|---|---|---|---|---|---|---|
| R | 0.05 | 18 | finite | 66 | 200 | F K=6: 143 | P K=6, p=0.0204: 200 | Q K=5, q=0.789: 547 | L K=5, j=2: 66 | 0.0185 |
| R | 0.1 | 25 | finite | 429 | 2.36e+09 | F K=8: 5.44e+05 | P K=6, p=0.0327: 2.36e+09 | Q K=5, q=0.722: 1.8e+08 | L K=8, j=1: 429 | 0.0253 |
| R | 0.2 | 31 | finite | 5.57e+06 | 5.19e+12 | F K=8: 1.43e+09 | P K=6, p=0.0476: 5.19e+12 | Q K=5, q=0.667: 1.69e+11 | L K=8, j=1: 5.57e+06 | 0.0301 |
| R | 0.4 | 35 | finite | 2.86e+08 | 1.92e+14 | F K=8: 5.39e+10 | P K=6, p=0.0661: 1.92e+14 | Q K=5, q=0.619: 3.22e+12 | L K=8, j=1: 2.86e+08 | 0.0310 |
| R | 0.7 | 45 | finite | 1.17e+07 | 9.99e+12 | F K=8: 2.13e+09 | P K=6, p=0.0839: 9.99e+12 | Q K=5, q=0.587: 1.75e+11 | L K=8, j=1: 1.17e+07 | 0.0310 |
| C | 0.05 | 18 | finite | 6.58 | 913 | F K=6: 6.58 | P K=6, p=0.0220: 913 | Q K=4, q=0.742: 157 | L K=8, j=4: 11.4 | 0.0196 |
| C | 0.1 | 25 | finite | 438 | 8.79e+08 | F K=8: 2.73e+05 | P K=6, p=0.0347: 8.79e+08 | Q K=5, q=0.713: 5.98e+07 | L K=8, j=1: 438 | 0.0268 |
| C | 0.2 | 31 | finite | 2.8e+06 | 2.51e+12 | F K=8: 6.43e+08 | P K=5, p=0.0607: 2.51e+12 | Q K=4, q=0.630: 6.23e+10 | L K=8, j=1: 2.8e+06 | 0.0310 |
| C | 0.4 | 35 | finite | 1.64e+08 | 1.12e+14 | F K=8: 2.23e+10 | P K=6, p=0.0694: 1.12e+14 | Q K=5, q=0.613: 1.61e+12 | L K=8, j=1: 1.64e+08 | 0.0310 |
| C | 0.7 | 45 | finite | 4.3e+06 | 5.03e+12 | F K=8: 9.49e+08 | P K=6, p=0.0904: 5.03e+12 | Q K=5, q=0.578: 8.81e+10 | L K=8, j=1: 4.3e+06 | 0.0310 |
| S | 0.05 | 18 | finite | 28.5 | 777 | F K=6: 59.9 | P K=5, p=0.0295: 777 | Q K=4, q=0.736: 182 | L K=5, j=1: 28.5 | 0.0233 |
| S | 0.1 | 25 | finite | 145 | 1.78e+08 | F K=8: 2.85e+04 | P K=6, p=0.0383: 1.78e+08 | Q K=5, q=0.699: 1.05e+07 | L K=7, j=1: 145 | 0.0301 |
| S | 0.2 | 31 | finite | 6.98e+05 | 1.18e+12 | F K=8: 2.53e+08 | P K=6, p=0.0543: 1.18e+12 | Q K=4, q=0.624: 2.82e+10 | L K=8, j=1: 6.98e+05 | 0.0310 |
| S | 0.4 | 35 | finite | 8.68e+07 | 6.73e+13 | F K=8: 1.13e+10 | P K=6, p=0.0732: 6.73e+13 | Q K=5, q=0.606: 8.84e+11 | L K=8, j=1: 8.68e+07 | 0.0310 |
| S | 0.7 | 45 | finite | 2.67e+06 | 2.34e+12 | F K=8: 5.6e+08 | P K=6, p=0.0957: 2.34e+12 | Q K=5, q=0.571: 4.02e+10 | L K=8, j=1: 2.67e+06 | 0.0310 |

LOO values are in σ² units. Only window 0.05 under model C has a family at the noise level (F, LOO 6.6, K 6); under R no family does there (F 143: 10⁻¹⁰ is too small an error), under S F reaches 60.
In the windows ε_max ≥ 0.1 every family is misfit-limited (F's LOO 10²–10¹⁰), so the verdict there ranks approximants. P puts p at or near its lower bound in the windows ≤ 0.2 (0.020–0.061), i.e. it
approaches a finite limit, and never gets near 0.15 (best p 0.022, 0.035, 0.061, 0.069, 0.090 at C, rising with the window). The verdict is "finite" in every cell, but the planted bar is missed in window 0.05:
**undecided by the rule**.

### 4.3 The power law at fixed p, and the published curve (`scripts/p2_pprofile.py`, Amendment 4)

| error model | ε_max | rows | χ² at p=0.02 | p=0.03 | p=0.05 | p=0.1 | p=0.15 | p=0.2 | pure A ε^p (K=0), p free | y − 3.878 ε^0.15 at D 3.031 |
|---|---|---|---|---|---|---|---|---|---|---|
| C | 0.05 | 18 | 16.9 (K 6) | 812 (K 5) | 1.68e+03 (K 6) | 1.65e+04 (K 6) | 5.59e+04 (K 6) | 1.35e+05 (K 6) | p = 0.1437, A = 3.8198, χ² 2.67e+14 | +0.0201 |
| R | 0.05 | 18 | 77 (K 6) | 1.31e+03 (K 6) | 1.32e+04 (K 6) | 1.22e+05 (K 6) | 4.13e+05 (K 6) | 1.01e+06 (K 6) | p = 0.1406, A = 3.7835, χ² 1.21e+15 | +0.0201 |
| S | 0.05 | 18 | 0.0259 (K 6) | 0.919 (K 5) | 7.58 (K 6) | 70.1 (K 6) | 235 (K 6) | 566 (K 6) | p = 0.1461, A = 3.8487, χ² 4.46e+13 | +0.0201 |
| C | 0.1 | 25 | 1.48e+08 (K 6) | 1.74e+07 (K 6) | 8.53e+08 (K 5) | 4.2e+09 (K 6) | 1.64e+10 (K 6) | 4.19e+10 (K 6) | p = 0.1542, A = 3.9485, χ² 1.06e+16 | +0.0201 |

The χ² column is for the weighted fit with p fixed and the best K ≤ 6, on 18 rows (7 free coefficients, ν = 11). Model C: p ≥ 0.03 is excluded by Δχ² ≥ 800; model R by 1300; model S allows p up to at least 0.05
(χ² 7.6; 70 at 0.1) and excludes 0.1 and 0.15 (235). The pure law A ε^p (K = 0) gives p = 0.144 but misses every row by 10⁻²; 3.878 ε^0.15 lies 0.0201 below the row at D 3.031.
Plants with P at fixed p (coefficients fitted to the real rows at that p), 100 draws, error model C:

| ε_max | planted p | K | χ² of this curve on the real rows | → finite | → power | → undecided | median fitted p |
|---|---|---|---|---|---|---|---|
| 0.05 | 0.1 | 6 | 1.65e+04 | 0 | 100 | 0 | 0.1000 |
| 0.05 | 0.15 | 6 | 5.59e+04 | 0 | 100 | 0 | 0.1501 |
| 0.1 | 0.1 | 6 | 4.2e+09 | 0 | 100 | 0 | 0.1000 |
| 0.1 | 0.15 | 6 | 1.64e+10 | 0 | 100 | 0 | 0.1500 |
| 0.2 | 0.1 | 3 | 1.4e+14 | 2 | 15 | 83 | 0.1000 |
| 0.2 | 0.15 | 1 | 1.3e+16 | 0 | 0 | 100 | 0.1500 |

Windows 0.05 and 0.1: a power law with p = 0.1 or 0.15 would be called "power" every time (and its p recovered to 10⁻³). The real rows are called "finite". (Window 0.2: those plants are poorly fit curves, K 1–3, and the selection says
"undecided"; not informative.)

### 4.4 The decisive ε for one extra converged point (error 10⁻⁶)

Rule (pairwise): ε* = the largest ε below 0.031 with |Δ_F − Δ_P| ≥ 10⁻⁵ for the real best F and P fits, and its planted check (refit both on noise draws from a plant of F, resp. P; add a point at ε*; fraction with z ≥ 10):

| ε_max | ε* (|F−P| ≥ 1e-5), model C | D* | planted F: frac z ≥ 10 | planted P: frac z ≥ 10 | F refit bias at D 3.02 (planted) | F refit bias at D 3 (planted) |
|---|---|---|---|---|---|---|
| 0.05 | 0.0196 | 3.0196 | 0.01 | 0.32 | -1.9e-05 | -0.029 |
| 0.1 | 0.0268 | 3.0268 | 0.96 | 0.00 | -1.3e-05 | -0.024 |
| 0.2 | 0.0310 | 3.0310 | 1.00 | 1.00 | -2.5e-09 | -0.000 |
| 0.4 | 0.0310 | 3.0310 | 1.00 | 1.00 | -4.0e-10 | -0.000 |
| 0.7 | 0.0310 | 3.0310 | 1.00 | 1.00 | +8.6e-11 | +0.000 |

Over error models (window 0.05 / 0.1): ε* = 0.0185 / 0.0253 (R), 0.0196 / 0.0268 (C), 0.0233 / 0.0301 (S); in windows ≥ 0.2 it is 0.031, the data's edge, because P misses the rows there.
**The claim fails its own planted check in the resolved window**: F plants are separated from P at z ≥ 10 in 1 % of draws, P plants in 32 %, because the refit's extrapolation is biased (F: −1.9×10⁻⁵ at D 3.02, −0.029 at D 3) when its K is chosen by LOO. It passes only in windows ≥ 0.2 (and for F alone at 0.1), where no family resolves the rows.

Amendment 3 (identification with the extra point included, the three plants F, P, Q, 100 draws, model C):

| ε_max | ε_x | D_x | F identified | P identified | Q identified | all ≥ 0.9 |
|---|---|---|---|---|---|---|
| 0.05 | 0.025 | 3.025 | 0.59 | 0.20 | 0.71 | no |
| 0.05 | 0.02 | 3.020 | 0.87 | 0.21 | 0.94 | no |
| 0.05 | 0.015 | 3.015 | 1.00 | 0.86 | 0.94 | no |
| 0.05 | 0.01 | 3.010 | 1.00 | 0.97 | 1.00 | yes |
| 0.05 | 0.005 | 3.005 | 1.00 | 1.00 | 1.00 | yes |
| 0.05 | 0.002 | 3.002 | 1.00 | 1.00 | 1.00 | yes |
| 0.1 | 0.025 | 3.025 | 1.00 | 1.00 | 1.00 | yes |
| 0.1 | 0.02 | 3.020 | 1.00 | 1.00 | 1.00 | yes |
| 0.1 | 0.015 | 3.015 | 1.00 | 1.00 | 1.00 | yes |
| 0.1 | 0.01 | 3.010 | 1.00 | 1.00 | 1.00 | yes |
| 0.1 | 0.005 | 3.005 | 1.00 | 1.00 | 1.00 | yes |
| 0.1 | 0.002 | 3.002 | 1.00 | 1.00 | 1.00 | yes |

At window 0.05 (model C only; R and S not run) the point separates all three at ≥ 90 % from ε_x = 0.010 (D 3.010) down; at 0.015 P is 86 %. **Next D that decides it: 3.010** (a solve at D 3.010, M ≥ 384, error ≤ 10⁻⁶).
At window 0.1 every ε_x in the grid decides it, but that window is misfit-limited on the real rows.

### 4.5 Predictions at D 3.02, 3.01 and 3

Best fit of each family by LOO, per window and error model: `results/tables/p2_pred.md` (all 60 fits), summarized here:

| family | D | window 0.05, model C | window 0.1, model C | spread over R,C,S × windows 0.05, 0.1 | spread over R,C,S × all 5 windows |
|---|---|---|---|---|---|
| F | 3.02 | 2.20330 | 2.20330 | 2.2033 .. 2.2033 | 2.2027 .. 2.2033 |
| F | 3.01 | 2.06419 | 2.06431 | 2.0642 .. 2.0644 | 2.0605 .. 2.0644 |
| F | 3.0 | 1.84782 | 1.86864 | 1.8475 .. 1.8733 | 1.7709 .. 1.8733 |
| P | 3.02 | 2.20329 | 2.20316 | 2.2030 .. 2.2033 | 2.1921 .. 2.2033 |
| P | 3.01 | 2.06363 | 2.06150 | 2.0604 .. 2.0638 | 2.0204 .. 2.0638 |
| P | 3.0 | 0.00000 | 0.00000 | 0.0000 .. 0.0000 | 0.0000 .. 0.0000 |
| Q | 3.02 | 2.20329 | 2.20326 | 2.2032 .. 2.2033 | 2.2013 .. 2.2033 |
| Q | 3.01 | 2.06390 | 2.06345 | 2.0631 .. 2.0642 | 2.0555 .. 2.0642 |
| Q | 3.0 | 1.83006 | 1.82077 | 1.8156 .. 1.8412 | 1.7412 .. 1.8412 |
| L | 3.02 | 2.20359 | 2.20330 | 2.2033 .. 2.2036 | 2.2032 .. 2.2036 |
| L | 3.01 | 2.11239 | 2.06459 | 2.0644 .. 2.1124 | 2.0637 .. 2.1124 |
| L | 3.0 | 44.50856 | 2.07808 | 1.9119 .. 44.5086 | 1.9119 .. 44.5086 |

Window 0.05, model C: F 2.20330 / 2.06419 / 1.84782, P 2.20329 / 2.06363 / 0, Q 2.20329 / 2.06390 / 1.83006 (D 3.02 / 3.01 / 3). Planted bias of the F refit's prediction (the K chosen by LOO differs from the plant's):
−1.9×10⁻⁵ at D 3.02, −4.7×10⁻⁴ at 3.01, −0.029 at 3 (window 0.05); −1.3×10⁻⁵, −2.9×10⁻⁴, −0.024 (window 0.1). The estimator sd of the same refits (bootstrap from the F plant) is 1.6×10⁻⁷, 2.1×10⁻⁶, 6.4×10⁻⁵ (window 0.05),
so the bias, not the sd, is the error of the extrapolation. The L family at D 3 is unstable (2–44); ignore it there. P gives 0 at D 3 by construction.
At D 3.02 every family and every window ≤ 0.1 agrees, 2.2033 (the series' continuation in `notes/LOW_D_CONTINUE.md` is 2.203344859, tail 4.1×10⁻⁵). **Δ(3) ≈ 1.85 (F), 1.83 (Q), spread 1.82–1.87 over R, C, S and windows 0.05, 0.1; 1.74–1.87 over all five windows; the planted bias is −0.03.**

The issue's rough table, from the best F fit (`results/tables/p2_issue_table.md`):

| fit window ε_max | ε | dΔ/dD (best F fit) | √ε·dΔ/dD | ε·dΔ/dD/Δ |
|---|---|---|---|---|
| 0.05 | 0.043 | 8.164 | 1.693 | 0.1444 |
| 0.05 | 0.034 | 9.335 | 1.721 | 0.1350 |
| 0.05 | 0.031 | 9.812 | 1.728 | 0.1309 |
| 0.1 | 0.1 | 4.528 | 1.432 | 0.1633 |
| 0.1 | 0.043 | 8.164 | 1.693 | 0.1444 |
| 0.1 | 0.034 | 9.335 | 1.721 | 0.1350 |
| 0.1 | 0.031 | 9.812 | 1.728 | 0.1309 |

### 4.6 Controls for #1201

| mutation | ε_max | verdict, real | LOO finite / power, real | verdict, mutated | LOO finite / power, mutated |
|---|---|---|---|---|---|
| swap | 0.05 | finite | 6.58 / 913 | undecided | 7.27e+15 / 6.93e+15 |
| swap | 0.1 | finite | 438 / 8.79e+08 | undecided | 6.33e+16 / 5.93e+16 |
| noerr | 0.05 | finite | 6.58 / 913 | finite | 6.42e-07 / 2.05e-06 |
| noerr | 0.1 | finite | 438 / 8.79e+08 | finite | 1.07e-05 / 26.4 |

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
| 3 | 2026-12-05 15:39:57 UTC | add planted identification with the extra point | the pairwise check failed its planted test |
| 4 | 2026-12-05 15:50:36 UTC | add fixed-p profile and plants | the real P fit puts p at its bound |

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

# Pass rules, written before any fit, test or planted run touched the real tables

Written 2026-12-05 15:05 UTC (file creation 15:05:50 by `stat`; the clock, not a guess), after the tables `results/g_table.csv` and `results/delta_table.csv` were built
(`scripts/build_tables.py`) and before `scripts/fitlib.py` existed. The planted runs and the real-data runs both come after this
file. If a rule below fails on a control, the report says so; no threshold is moved after the planted runs without a dated
second round written here.

## Data (fixed)

- **g(D)** = min over x (or ξ) and θ of c − x, the continuum minimum: c is interpolated between the θ grid points by zero-padded
  trigonometric interpolation and the minimum refined by a parabola in x (ξ) through three samples. Above the closing the x
  equations of `hp/src/model.rs` are marched in float64 from the stored node states (`scripts/march_g.py`); below, the valley
  segment of each converged tilted state is marched in ξ with x = ξ + h(θ)β(ξ) (`scripts/tilt_g.py`), c − x taken at the true x
  of each θ. Same definition on both charts. The runners' `gap_min` is the grid minimum on hp's plan, which is higher than this by
  0 to 4×10⁻⁷ (θ grid); it is listed, not used.
- **σ_g** = max(|g(M_hi) − g(M_lo)|, |g(A 1.45×10⁻³) − g(A 2.5×10⁻³)|, 3×10⁻¹⁰): a resolution change and a chart change, not a bound.
  The four rows 3.04335–3.044375 are hp's own stored stepper records (the states are not in the raw repository); σ = 10⁻⁹ there.
- **Δ(D)** above: the best rows of `hp/data/delta_dd_lowD.csv` (Δ_hi + Δ_lo), D ≤ 3.7 (rows 3.72–3.8 have no `change_from_lower_M`
  and are not used). Below: the tilted-chart rows of `delta_table.csv`. Three error models, each a stated kind:
  - **R** (resolution): σ = max(|change_from_lower_M|, 10⁻¹⁰); tilted rows: max(|Δ(M384) − Δ(M320)|, 10⁻¹⁰) where both M exist, else 10⁻¹⁰.
    10⁻¹⁰ is the M 320 vs M 384 change measured at D 3.0430 and 3.0425 (1.04×10⁻¹⁰, 1.16×10⁻¹⁰) and above the closing; below 3.04 the
    resolution change is not measured, and R assumes it stays there.
  - **C** (calibrated): R, and for tilted rows also 0.01 × |Δ − Δ_series|. The series' tail estimate equals |Δ − Δ_series| to 1 % at
    3.038, 3.036, 3.033, 3.031 (ratios 0.99–1.01, runner reports), so the solver's own error is taken as at most 1 % of it. An inference.
  - **S** (series difference, conservative): R, and for tilted rows |Δ − Δ_series| in full. It is the series' truncation, not a solver error.
  C is the primary; the verdicts must agree under R, C and S to stand.
- Fits use `la.lstsq` (multidouble double-double, rounded once to float64; `solver/proof/la.py`) for every quoted real-data number. The bulk
  planted runs use float64 QR on column-scaled designs, refuse a design with cond > 10⁹, and are spot-checked against `la.lstsq`
  on 20 realizations (the maximum relative difference of the fitted curve at the data is reported).

## Part 1 (#1200): smooth or kinked

u = D − D_c, D_c free (the root of g), searched in [3.0425, 3.0436]. v = u/0.06 inside the design for conditioning.

Families (weighted least squares, weights 1/σ_i):

| name | model for g | model for Δ (D_c fixed at the step-4 value) |
|---|---|---|
| S_k | Σ_{j=1..k} a_j u^j, k = 1..6 | Σ_{j=0..k} a_j u^j, k = 1..9 |
| K32_k | S_k + b \|u\|^{3/2} | same |
| KL_k | S_k + b u ln\|u\| | same |
| KJ_k | S_k + b u·1[u < 0] (a jump b in the slope) | same |

LOO score = mean over rows of ((y_i − ŷ_{−i}(D_i))/σ_i)², each row left out with every parameter refit (D_c too). Planted bulk runs use the
hat-matrix LOO with D_c fixed at the full-data optimum; the two are compared on the real data and on 20 realizations.

- **Kink size** s = the kink term's value at |u| = 0.01 (units of g or Δ). For the three types, |u|^{3/2}: b = 10³ s; u ln|u|: b = −21.7 s; jump: b = 100 s in slope.
- **Detection of type t** (a window, an error model): (R1) min_k LOO(K_t,k) ≤ 0.5 × min_k LOO(S_k), and (R2) |b̂| ≥ 5 σ_b, σ_b from the
  weighted normal matrix at the fitted D_c with the σ_i as given (not rescaled).
- **Planted truths:** the LOO-best smooth fit of the real data, plus each kink type at s ∈ {10⁻⁹, 3×10⁻⁹, 10⁻⁸, 3×10⁻⁸, 10⁻⁷, 3×10⁻⁷, 10⁻⁶} for g and
  s ∈ {10⁻¹⁰, 3×10⁻¹⁰, 10⁻⁹, 3×10⁻⁹, 10⁻⁸, 10⁻⁷, 10⁻⁶} for Δ, noise N(0, σ_i²) on the real D grid. 200 smooth realizations and 60 per kink size.
- **Bars (each can fail):** false positive rate on smooth plants ≤ 5 % for each type; power ≥ 80 % at the smallest size reported as detected;
  *s\** (the smallest tested size with power ≥ 80 % and the false-positive bar met) is the smallest kink the test detects. Positive control on
  real data: the data plus a planted kink of 20 s\* must be detected (`--mutate inject`). Negative control on real data: replace g by |g| (a slope jump of
  ≈ 0.12, `--mutate abs`) and the jump family must be detected and the smooth family rejected (LOO ratio below 0.5).
- **Verdict on real data (g, then Δ):** "smooth preferred" if no type is detected in the primary window (D ≤ 3.1 for g, all rows D ≤ 3.1 for Δ)
  and the best smooth LOO is within a factor 2 of the best kink-family LOO. If a type is detected the verdict is "kink flagged", reported with its b̂,
  and not moved. "Largest kink the data exclude": for each type and sign, the smallest |s| whose refit with b fixed raises χ² by 9 over the free fit
  (3σ), with χ² scaled by χ²_min/(n − p) when that exceeds 1 (then it is a scaled, not a noise-only, limit). Windows D_max ∈ {3.075, 3.1, 3.125}
  for g, {3.075, 3.1} for Δ, are sensitivity checks; the primary decides.
- **D_c (step 4):** the central value is the D_c of the LOO-best smooth family in the primary window. The "spread over fit choices" is the minimum and maximum
  of D_c over every (family, k, window) whose LOO is within a factor 2 of the best smooth LOO. The estimator error is the standard deviation of D_c over 200
  refits of planted smooth realizations. Compared with #926's 3.043120 (3.043108–3.043122).

## Part 2 (#1201): the law of Δ as ε = D − 3 → 0

Rows: `delta_table.csv` with ε ≤ ε_max, ε_max ∈ {0.05, 0.1, 0.2, 0.4, 0.7}; the 0.05 window has the 12 rows ε 0.031–0.050 (tilted and above). Error models R, C, S.
Families (weighted least squares, LOO as above, all parameters refit):

| name | model | free parameters |
|---|---|---|
| F_K (i) | Σ_{k=0..K} b_k ε^{k/2}, K = 2..8 | b_k |
| P_K (ii) | ε^p Σ_{k=0..K} a_k ε^k, K = 0..6 | p ∈ (0.02, 1.5), a_k |
| Q_K (iii) | Δ₀ + ε^q Σ_{k=0..K} a_k ε^k, K = 0..5 | Δ₀, q ∈ (0.05, 1.5), a_k |
| L_{K,j} (iv) | F_K + c ε^{j/2} ln ε, j = 1..4 | b_k, c |

Only families with at most n − 2 parameters in a window are fitted. A family's score is the minimum over K (and j) of its LOO. "Finite limit" = best of F, Q, L; "power law" = P.

- **Family verdict per (window, error model):** "finite limit" if score(finite) ≤ 0.5 score(P); "power law" if score(P) ≤ 0.5 score(finite); else "undecided".
- **Planted identification:** for each window and each truth family T ∈ {F, P, Q}: realizations (100) drawn from the real-data LOO-best fit of T in that window
  with noise σ (model C) on the real ε grid; the whole selection is run; the rate at which the family verdict equals T's class (finite limit for F and Q, power
  law for P). "Undecided" and a wrong class count as failures. **Bar: ≥ 90 % for each T in a window for that window's verdict to count as identified.** The
  confusion table is reported.
- **Real-data verdict:** "finite limit" or "power law" only if, over the 5 windows × 3 error models, the same class is the family verdict in at least 2/3
  of the cells *and* the planted identification rate of that class is ≥ 90 % in those windows; otherwise "undecided".
- **Decisive ε for one extra converged point (error 10⁻⁶):** for each window and error model, the real-data best (i) = F and (ii) = P fits give d(ε) = |Δ_F(ε) − Δ_P(ε)|.
  ε* = the largest ε below the smallest ε in the data (0.031) with d(ε) ≥ 10 × 10⁻⁶; if d ≥ 10⁻⁵ already at 0.031 it is reported as "decided at the data's edge". The
  next D that would decide is 3 + ε*. Spread over windows and error models is a spread over fit choices. Planted check: with truth F (resp. P), refit both on 100
  noise draws and add the point y = Δ_T(ε) + N(0, 10⁻¹²); the fraction of draws with (|y − Δ_wrong| − |y − Δ_right|)/10⁻⁶ ≥ 10 is reported at ε*; a fraction
  below 80 % is reported as a failure of the 10-sigma claim.
- **Predictions** at D 3.02, 3.01, 3: each family's best fit per window, with the planted-refit standard deviation (estimator error, parametric bootstrap from that fit) and the
  spread over windows and error models (fit choices). The pure power law A ε^p of Ecker et al. (A = 3.878, p = 0.15) is listed for reference.
- **Controls:** (a) planted truths above; (b) `--mutate swap`: swap the Δ values of two rows (3.0475 and 3.062) before fitting: the LOO of every family must rise by a factor ≥ 10;
  (c) `--mutate noerr`: all σ_i set equal to 10⁻⁶: the verdict must become "undecided" (the data lose their power).

## Amendment 1 (2026-12-05 15:08 UTC, `stat` mtime 15:08:24; before any kink statistic was computed on the real tables)

Reason. D = 3 is singular for g and Δ, 0.0431 below D_c, so a polynomial in u = D − D_c cannot converge past |u| = 0.043. A timing run on the real g
table showed the smooth LOO of S_k in u is 10⁷ (σ units) at D_max = 3.1 and 3×10⁶–2×10⁵ at 3.075–3.0625: misfit, not noise, and only the window D ≤ 3.045 (16 rows,
k = 6, LOO 9.4) reaches the noise level. A kink test on a misfit-limited window would let the kink term absorb the misfit. A smooth-only scan (no kink term,
no kink statistic) in the variable w = √(D − 3) − √(D_c − 3), which is analytic in D at D_c, gave LOO 0.6–2 at k = 4–5 for D_max = 3.05, 3.0625, 3.075
and 0.6 at k = 8 for 3.125 (44 at 3.1, k = 7).

Changes (all before the kink statistics):
1. The smooth part of every family is a polynomial in w, v = w/0.1 (g: powers 1..k; Δ: 0..k). The kink terms stay functions of u = D − D_c, as written above, so
   they are non-analytic at D_c in D whatever the variable of the smooth part. The u-polynomial is kept as a reported misfit table, not a test.
2. k_max = 10 for g, 12 for Δ (with n − p ≥ 3 and the cond ≤ 10⁹ guard).
3. Windows for g: D_max ∈ {3.05, 3.0625, 3.075, 3.1, 3.125}. A window is *resolved* if the best smooth hat-LOO there is ≤ 10 (noise level, σ units). The kink verdict
   is "smooth preferred" iff no kink type is detected in any resolved window; the planted bars (false positive ≤ 5 %, power ≥ 80 %) are checked in each resolved window.
   A window that is not resolved is reported and does not enter the verdict. For Δ: D_max ∈ {3.05, 3.0625, 3.075, 3.1, 3.125}, same rule, error model C primary.
4. The "largest kink the data exclude" is taken in the widest resolved window and the smallest resolved window.

## Amendment 2 (2026-12-05 15:27:39 UTC; after the planted g runs of windows 3.05, 3.0625, 3.075, before the real-data kink statistics of windows ≥ 3.0625 were read)

Reason. The planted smooth realizations of window D ≤ 3.0625 (base k = 6, 20 rows) give a false-positive rate of 7.0 % for |u|^{3/2} and 5.7 % for the slope jump at
(R1 ratio ≤ 0.5, R2 |z| ≥ 5): above the 5 % bar. The z of a kink term fitted at a smaller smooth degree than the plant's absorbs the missing smooth term, so |z| is not N(0, 1) under the null;
the planted smooth runs give its empirical null. At |z| ≥ 6 the same realizations give 3.0 %, 0.0 %, 3.0 % (windows 3.0625) and ≤ 0.3 % elsewhere; no smooth realization of
900 (three windows, three types) had ratio ≤ 0.5 with |z| ≥ 8.
Change. R2 becomes |z| ≥ 6 for the g and Δ kink tests, in every window; R1 (ratio ≤ 0.5) is unchanged. The pre-registered |z| ≥ 5 results are listed beside the amended ones. If the planted runs of
windows 3.1 and 3.125 then exceed 5 % at |z| ≥ 6, R2 becomes the smallest integer z that meets the bar in all five windows, and that is the last change. The detection rates, s* and the real-data
verdicts under the amended rule are recomputed from the stored per-realization ratio and z (nothing is rerun). The real-data fits of windows 3.0625–3.125 were running when this was written; their ratios and z
were not read before this amendment (only the first 80 characters of their log, which print the window, k, LOO and D_c).

## Amendment 3 (2026-12-05 15:39:57 UTC; additive, before the runs below were read)

Reason. The planted extra-point check of Part 2 at ε* (pairwise prediction difference ≥ 10⁻⁵) refits the families on noisy realizations with the K of lowest LOO; that K is not the
plant's K, and the refit's prediction is biased: in window 0.05 the mean refit of an F plant is 1.9×10⁻⁵ low at D 3.02 and 0.029 low at D 3 (`results/p2/extra_0.05_C.json`). The pairwise
difference of the two real-data fits therefore overstates what a point can decide. Added, not replacing: the decisive ε is also given by the planted *identification* with the extra point included.
For ε_x ∈ {0.025, 0.02, 0.015, 0.01, 0.005, 0.002}, plants F, P, Q from the real best fits of window ε_max (0.05 and 0.1), the data plus one point at ε_x (σ = 10⁻⁶, value truth + N(0, 10⁻¹²)),
the whole selection run, 100 realizations (`part2.py withpoint`). The decisive ε_x of a window is the largest ε_x with identification ≥ 90 % for all three truths; if none, "no ε_x in the grid decides it".

## Amendment 4 (2026-12-05 15:50:36 UTC; additive; the fixed-p runs below had not been run, the p-profile of the real data had)

Reason. In the real data the family P (p free in (0.02, 1.2)) puts p at its lower bound in the windows ε_max ≤ 0.2 (`results/p2/real_C.json`), so the planted "P truth" of the rule above is a curve
with p = 0.022, which is a finite limit in every practical sense, and its 24 % identification in window 0.05 says that such a P cannot be told from F there. It does not say whether the proposed
law (p ≈ 0.15, Δ → 0) would be identified. Added: (a) the profile of the real fit over fixed p (χ² and LOO of ε^p (a₀ + … + a_K ε^K), best K, `p2_pprofile.py`), with the published curve 3.878 ε^0.15 against the rows;
(b) planted identification with the plant P at fixed p = 0.1 and p = 0.15 (the coefficients and K fitted to the real rows of the window at that p), same noise, same selection, 100 realizations (`part2.py plantedP`).
They are reported next to the rule's identification table; they do not replace it, and the verdict word follows the rule's text.

