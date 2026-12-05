# #1216: plan to reach D 3.010 on the tilted chart (desk work, no runs on hp)

Status: DRAFT. The verdicts, tables and plan are filled in below the pass rules.

## 0. Pass rules, written before the model fits were run (2026-12-05 UTC, see `rules_written.txt` for the clock)

Disclosure: before these rules I had printed, but not fitted, the tables of per-call times, own-plan steps, margins and
Δ differences (`states.csv`, `calls.csv` from `scripts/collect.py`). The model forms below were chosen after that look at
the raw numbers. Every fit, hindcast and control below was run after this section was written.

Common: a model is *used* in the plan only if its hindcast rule passes. A model that fails is reported, and the plan then
quotes the envelope of the models that were tried, labelled "spread over models". Every control must fail on purpose.

| id | quantity | model (fit set) | hold-out | pass rule | control that must fail |
|---|---|---|---|---|---|
| R1 | own plan steps N of the valley segment | N = N* (m/m*)^(−r), m the converged state's tilt margin min(c − x + ω x_θ); fit on M 320, D ≥ 3.035 (4 states) | M 320: 3.0325 (A 1.45e-3), 3.031 and 3.030 (A 2.5e-3); M 384 fit on D ≥ 3.036 (3 states), hold-out 3.033 | every hold-out within ±20% of the stored own-plan steps | margins permuted among the fit states: some hold-out must miss by more than 20% |
| R2 | seconds per Newton call, t_jac | ln t = ln s_M + γ ln N + δ (load − 10), per (machine, M) | leave one state out (mean of its calls) | LOO error of the state mean within ±35% for every state; any state outside is named as an outlier and the cost envelope widens by its factor | N permuted among states: LOO error must exceed 35% somewhere |
| R3 | start residual of a new D | \|F\|₀ = K3 · Π\|D − Dᵢ\| (parabola through the last three states); K3 fitted as a power of (D − D_K) from the logged starts | each logged start predicted from the earlier ones | one-step-ahead within a factor 1.5 for the starts below D 3.035 | K3 held constant at its D 3.035 value: must miss by more than 1.5 at D ≤ 3.031 |
| R4 | M needed for an error of 1e-6 | ln e(M, D) = a − b s(D) M, s(D) the e-folding rate per harmonic of the field spectrum envelope (x ∈ [0.02, 0.3], p m a c, long-double DFT of the stored states); a, b fitted on the x-chart ladder at D 3.05 and 3.0562 (Δ differences of `hp/data/delta_dd_lowD.csv`) | ladder at D 3.0625 to 3.0875, and the tilted pair at 3.0425 (M 320 vs 384, 1.164e-10) | each hold-out e within a factor 3 | b set to 0 (no D dependence of the rate): must fail the 3.0425 hold-out by more than 3 |
| R5 | margin as a function of (D, A, κ) | m = min over θ of [g(D) + b_θ Δθ² + e_t A (φ_κ(Δθ) − ⟨φ_κ⟩)], b_θ and e_t fitted to the recorded margins at κ 5.5 and the three variants at D 3.04315 | A 2.5e-3 at D 3.030 and 3.031, κ 2 at 3.04315 | each within 25% | e_t set to 0: must fail |
| R6 | cost per 0.001 and totals | the product of R1–R3 with the D-step set by \|F\|₀ ≤ 0.12 and 4 calls per point below \|F\|₀ 0.07, 5 above (the logged counts) | the logged elapsed time of the M 384 track on macm3 and the M 320 track on dh610 from D 3.0425 down | the model's call-hours for the states already solved within ±30% of the logged call-hours (sum of `wall_s` over the converged states) | doubling t_jac: must fail |

What each error bar will be called: *spread over fit choices* (the same data fitted with the listed alternative models),
*hindcast error* (a held-out state against its prediction), *resolution change* (Δ differences between M), *bound* only for
a proved inequality. None of this report's numbers is a rigorous enclosure.

Scenario choice: #1209 (dh170, comment 7441770806) reported CHART'S, so scenario (a) is the plan. Scenario (b) is
written as a branch with its trigger, in case #1209's verdict is overturned by a state below D 3.030.

### Amendment A1 to R4 (written after `spec_explore.csv` 17:14:26 UTC and `spec_diag.py` 17:14:39, before the first R4 output `m_model_spectra.csv` 17:15:45; file times by `stat`)

The exploratory run (`spec_explore.csv`, `scripts/spec_diag.py` on the M 320 state at D 3.0425) showed that the fields m and a at
x ≥ 0.02 carry a flat floor of 1e-6 to 1e-8 of their largest coefficient from k ≈ 20 to the Nyquist, so an envelope over
them measures that floor, not a decay rate. R4 now takes s(D) from the fields p and c at the node x = 0.005 (just before
the valley segment, where the spectrum decays smoothly), as the slope of ln|coefficient| against harmonic index over
k = 30 to 120 (M 320 and M 384; k up to 0.375 M for the M 192 states), long-double DFT of zh + zl with the odd fields twisted by
e^(−iπ j/M) (twist = 1; the untwisted odd spectra are not smooth, `spec_diag.py`). The hold-out rule and the control are unchanged
(the control keeps s at its D 3.05 value).

### Rule R3b (written in the same command that first ran `scripts/z_sections.py`, 17:21:38 UTC by `stat`; no output of it had been seen)

Quantity: where the quadratic predictor's error sits in z, by section (centre p1, centre c0, nodes 0-6 [x ≤ 0.01], node 7 and up,
horizon data, Δ). Method: Lagrange parabola through three stored same-M states; hold-outs M 320 at D 3.0325 (from 3.035, 3.03875, 3.040)
and D 3.031 (from 3.0325, 3.035, 3.03875); M 384 at D 3.033 (from 3.036, 3.038, 3.0425). Planted check: states built as an exact
quadratic in D must be predicted to 1e-12 relative; the same with two D labels swapped must miss by more than 1e-4 (control).
Reported, not a pass rule: each section's share of the squared error, and the third divided difference of Δ alone.

### Rule R7, written before `scripts/design_margin.py` was run (file time of this block in `rules_R7.txt`)

Question: on the stored converged D 3.031 state (M 320, tilted chart A 2.5e-3, κ 5.5), what margin does a tilt designed from the
state's own profile reach, and how large must the tilt be at lower D? Method: march the valley segment (node x = 0.01 to 0.02) in
float64 (DOP853, rtol 1e-10, atol 1e-12) in a valid tilted chart; collect c(x, θ); design h′ by the rule of
`solver/lowd_sonic/band.design_phi` (softplus of ε₀ − g*, mean removed, divided by ω β_min), adapted to β(ξ) = 16 s²(1 − s)²; evaluate
min(c − x + ω x_θ) and min x_ξ for the new chart on the same c(x, θ) (interpolation in x at each θ).

| id | check | pass | control that must fail |
|---|---|---|---|
| R7a | the marcher's end state equals the stored node 0.02 | relative max-difference ≤ 1e-5 | chart term ω x_θ dropped: end differs by more than 1e-3 or the march is non-finite |
| R7b | the marched min(c − x) equals the logged one (−7.31e-4 at the converged state, `p5x_D3.0310_M320.json` final) | within 5% | the equations of D + 0.01: more than 5% off |
| R7c | designed chart for ε₀ = 5e-4 and 1e-3: margin ≥ 0.8 ε₀ and min x_ξ ≥ 0.2 | both | h → −h: margin < 0 |
| R7d | extrapolation (reported, no pass rule): g* lowered uniformly by 0.07 (3.031 − D), pessimistic against the logged 0.061–0.065 per unit D; amplitude of the designed h at D 3.030 … 3.010 and its min x_ξ | constraint x_ξ ≥ 0.2 | none |

### Amendment R7-A1 (after the first R7 run, 17:3x UTC by `stat` of `r7_design_v1_FAILED.csv`)

First run of `design_margin.py`: R7a and R7b passed (end-state difference 4.4e-8, marched min(c − x) −7.3124e-4 equal to the logged −7.3124e-4).
R7c FAILED for the first design (uniform mean removal after the softplus, as in `band.design_phi`): margin −5.6e-4 for ε₀ = 5e-4 even after
raising ε₀ by 1.3× ten times (`r7_design_v1_FAILED.csv`; `design_debug.py` shows the margin minimum +9e-6 at the oval's edge, θ index 52, where the removed
mean makes ω h′ = −6.2e-4). Cause: the mean is taken from the whole θ circle, including θ close to the oval, so the negative offset lands where
c − x is only about 2 ε₀. Amendment: the compensating negative part of h′ is placed where g*(θ) > 5 ε₀ (weight clip(g* − 5ε₀, 0)), and ε₀ is raised
additively (not by a factor) until the margin reaches 0.9 ε₀ (≤ 12 steps). The pass rule R7c is unchanged (margin ≥ 0.8 ε₀, min x_ξ ≥ 0.2). The first design stays in the report as a negative result.

### Result of the amended R7 run, and rule R7e (written before `scripts/design_margin2.py` was run)

Amended run (`r7_design.csv`, D 3.031 as stored, ε₀ 5e-4): margin 4.33e-4, min x_ξ 0.75, max |h β′| 0.25: R7c PASSES at ε₀ 5e-4. For ε₀ 1e-3 it FAILS
(margin 5.2e-4, min x_ξ −1.46). Under the uniform-shift extrapolation (R7d) ε₀ 5e-4 gives margin 3.96e-4 at D 3.030 (just under the 0.8 ε₀ rule), and fails by
D 3.025 (margin 9e-5 with min x_ξ −1.2); deeper cases did not run (NaN from an empty weight set). The tilted segment's radial bump β(ξ) peaks at ξ = 0.015
while the valley's radial position, `gap_xi` of the converged states, falls from 0.01411 (D 3.04315) to 0.01258 (D 3.031): see `valley_drift.csv`.
Rule R7e: with β replaced by s²(1 − s)^(2r) (zero value and slope at both ends), normalised to peak 1 at s_p = 1/(1 + r), s_p ∈ {0.5, 0.3, 0.2}, designed as in R7c at ε₀ 5e-4,
and the profile shifted for D 3.031 → D by δx = 0.125 (3.031 − D) toward lower x and g* lowered by 0.07 (3.031 − D): pass if some s_p keeps margin ≥ 0.8 ε₀ and min x_ξ ≥ 0.2 at D = 3.025
(the first D where s_p = 0.5 fails). Reported for 3.020, 3.015. This is an *estimate* (a shifted copy of the D 3.031 profile), not a solution at those D.

### Result of R7e and rule R8 (written before `scripts/node_wall.py` was run)

R7e did not give a usable answer: at D 3.025 every shape (s_p 0.5, 0.3, 0.2) fails with runaway designs (margins of order −10³): a bug-like failure of the
shifted-profile design, not a physical result (`r7e_recentred.csv`, kept). Reading its inputs, the shifted profile has c − x of only about 7e-5 at the node
ξ = 0.01 at D 3.025, and β = 0 there, so no tilt can lift it. That suggests a simpler, exact statement, tested by R8:
at ξ = 0.01 and 0.02 the tilt vanishes, so the margin of any chart that keeps those nodes is at most min_θ(c − x) at the node.
R8: G6(D) = min_θ c(θ, node x = 0.01) − 0.01 and G7(D) = min_θ c(θ, node x = 0.02) − 0.02 on every converged state (fields c of node 6 and 7 of z). Checks:
(1) the logged converged margin ≤ G6 in every state (an identity if my reading of z is right); control: the same with field a instead of c must fail for some state;
(2) G6 extrapolated to 0 by linear, quadratic and power fits over the M 320 states (3.0425 and below, ≥ 6 states): zero D_n, spread over the three fits.
No pass bar on D_n (reported); check (1) is the pass rule.
