# Text for FORMAL.md (rows 85 to 87), lean/README.md (table and check list), lean/review/coverage.txt, by leannode (#1329)

Nothing here has been pasted. Names are as in the files at the commit of this branch (wip/i1329-lean-node, on wip/i1329-lean-center).

## lean/review/coverage.txt

No `target` lines: no theorem of the five files has a dot in its name, and every break is named `wrong_<name>` in the namespace of its theorem
(`DSS.EchoFreeCont`, `DSS.EchoFreeFlow`, `DSS.EchoFreeSlowCont`, and `DSS.EchoFreeUnif` for both `EchoFreeUnif.lean` and `EchoFreePole.lean`).
`python3 ~/covstatic.py ~/wleannode EchoFreeCont,EchoFreeFlow,EchoFreeSlowCont,EchoFreeUnif,EchoFreePole leannode`: 62 theorems, 62 printed,
62 breaks, the four lists empty.

## proof/FORMAL.md §3, candidate table (columns: # | Result (where) | What the Lean statement would say | Present in Mathlib | Missing | Effort | Value)

| 85 | Theorem 1 of [notes/NEW_MATH.md](../notes/NEW_MATH.md), step 2: C(N) is continuous between whole numbers | for 1 < n < 4, C(N) = lim at 0⁺ of r = (ψ_c − ψ₀)/w^N (`Cc n N`: the limit along every `ValidCenter`, the center's curve from a start x₁ in the cone and the plane solution through its end point; it does not depend on x₁) is continuous at every N₀ > 1, N₀ > n/2 that is not whole (hence on every (k, k + 1), k ≥ 2): the center series are continuous in the datum a and the start in the cone is uniform near a₀; the plane flow in the cone is Lipschitz in N and in its start (Grönwall); the slow series is continuous in N with one radius near a non-whole N₀; \|r_N(w) − C(N)\| ≤ A w^ε uniformly near N₀ (ε = (n − 1)/(2 (n + 1))) | `continuousOn_tsum`, `dist_le_of_approx_trajectories_ODE_of_mem`, `gronwallBound`, `ContDiffOn.exists_lipschitzOnWith`, `monotoneOn_of_deriv_nonneg` | the coefficient recursion's continuity in a, the explicit constants (T, L, ρm), the independence of the start | S–M, done (#1329) | large |
| 86 | Theorem 1, step 3: the pole of C at a whole k | for 1 < n < 4 and every whole K ≥ 2, C(N) (N − K) → −R_K/2 as N → K (N ≠ K, both sides), R_K = `Rk n K`: the reference curve Φ = P + a_K (w^K − w^N), P = Σ_(i<K) a_i w^i, a_K = R_K(N)/(2 (N − K)), has residual ≤ M w^(K+1) w^(−1/2) uniformly (the coefficients of the residual of P below K vanish by the recursion, the one at K is R_K, the ones from 3 K on vanish); q = (ψ_c − Φ)/w^N obeys q′ = h q + f with \|h\| ≤ L w^(ε−1), \|f\| ≤ M w^(−3/4), so q is bounded uniformly; ψ₀ − P − a_K w^K = O(w^(K+1)) for fixed N, so \|C(N) + a_K(N)\| ≤ M and C(N) (N − K) = −R_K(N)/2 + O(N − K) | `Polynomial.eval_eq_sum_range'`, `PowerSeries.derivative_coe`, `monotoneOn_of_deriv_nonneg`, `Real.add_one_le_exp` | the explicit Taylor remainder of the cut series, the forced linear bound | S–M, done (#1329) | large |
| 87 | Theorem 1 (b), assembled | for 1 < n < 4, k₀ ≥ 2: `NormalFormData n (Cc n) k₀` (row 57's hypothesis) holds with C the center's constant, and for k₀ > 1, k₀ > 2/(4 − n) there are infinitely many N, one in every (k, k + 1), k ≥ k₀, strictly increasing and unbounded, with `Cc n N = 0` | row 57's `echoFree_zeros` | the lift of the plane curve to x, the glue χ(y), the derivation of E1–E4 | S–M, done (#1329) | small |

## proof/FORMAL.md, status table (columns: # | Status | Lean files and main theorems | Not in Lean)

| 85 | proved in Lean | `EchoFreeCont.lean`: `coeff_cont_built`, `ev_joint`, `center_ev_joint`, `center_start_unif`; `EchoFreeFlow.lean`: `fld_lip_joint`, `flow_compare`, `chi_lip`, `flow_cont`; `EchoFreeSlowCont.lean`: `Rj_cont`, `echoA_cont`, `slow_unif`; `EchoFreeUnif.lean`: `rate_lemma`, `s_decay_explicit`, `rderiv`, `H_bound_explicit`, `dev_explicit`, `cone_s_decay_explicit`, `plane_sol`, `valid_of_start`, `valid_agree`, `decay_unif`, `cont_of_rate`, `center_data_exists`, `limit_exists_valid`, `center_const_exists`, `Cc_spec`, `Lf_cont`, `aof_cont`, `Cc_continuousAt`, `Cc_continuousOn_gap` | the constants are uniform on a neighborhood of each N₀, not on a whole compact interval; the lift of the plane curve to x; the glue χ(y); that E1–E4 are the field equations |
| 86 | proved in Lean | `EchoFreePole.lean`: `one_sub_rpow_bound`, `theta_deriv`, `theta_resonance`, `theta_bound`, `theta'_bound`, `EPhi_abstract`, `forced_bound`, `rderiv_forced`, `coe_Ppoly`, `coe_Epoly`, `coeff_Eser_congr`, `Eser_trunc_low`, `Eser_trunc_k`, `tt_trunc_zero`, `sq2_trunc_zero`, `Eser_trunc_high`, `Pv_deriv`, `eval_Ppoly`, `eval_Epoly`, `Epoly_coeff`, `Epoly_resid`, `Pv_bound`, `tail_bound`, `echoA_cont_le`, `pole_one`, `coeff_trunc_high`, `pole_consts_cont`, `Bpole_cont`, `pole_bound_at`, `pole_limit` | Dulac's normal form itself is not proved and not needed: the statement of step 3 is proved through the reference curve |
| 87 | proved in Lean | `EchoFreePole.lean`: `normalFormData_Cc`, `echoFree_zeros_center` (with `EchoFreeZero.echoFree_zeros`, `echoFree_rsq`) | the lift to x; the glue χ(y); E1–E4; that the plane solution's smoothness at the cone is the smoothness of the field (C = 0 is the plane statement of `center_curve_deviation`) |

Row 57's status: `NormalFormData` is no longer a hypothesis of the existence theorem for the center's constant: `normalFormData_Cc` proves it for C = `Cc n`
(1 < n < 4, k₀ ≥ 2), and `echoFree_zeros_center` is `echoFree_zeros` with it. Row 69's "Not in Lean" loses "the continuity of C in N" and "Dulac's normal form with a parameter".

## lean/README.md, table (columns: file | statement | FORMAL.md row | axioms)

| `DSS/EchoFreeCont.lean` | Theorem 1, step 2 (#1329, row 85): the built center series are continuous in the datum a (`coeff_cont_built`), their sums jointly continuous in (a, x) near a₀ (`ev_joint`, `center_ev_joint`), and the start of the center's curve in the cone (x < c, 0 < χ, y χ < 1, g > 0, dy/dx < 0, ContinuousAt of (y, χ)(x₁)) is uniform for \|a − a₀\| < δ (`center_start_unif`) | 85 | same |
| `DSS/EchoFreeFlow.lean` | Theorem 1, step 2 (#1329, row 85): `fld` is Lipschitz in (κ, N, y, χ) on a box (`fld_lip_joint`); two cone solutions of the plane system with parameters (κ, N), (κ′, N′) differ by at most `gronwallBound` (`flow_compare`, backward in y); cone solutions are Lipschitz in y (`chi_lip`); the solution at a fixed y₀ is continuous in N when the starts are (`flow_cont`) | 85 | same |
| `DSS/EchoFreeSlowCont.lean` | Theorem 1, step 2 (#1329, row 85): the coefficients of the slow series are continuous in N at a non-whole N₀ (`Rj_cont`, `echoA_cont`); one gap constant, one radius ρm and one bound of `slowB` near N₀, and ψ₀(w; N) continuous in N for w < ρm (`slow_unif`) | 85 | same |
| `DSS/EchoFreeUnif.lean` | Theorem 1, step 2 (#1329, row 85): the rate \|r(w) − C\| ≤ (L R/ε) w^ε (`rate_lemma`, `dev_explicit`, `H_bound_explicit`), ψ² ≤ T w^(1+ε) with T explicit (`s_decay_explicit`, `cone_s_decay_explicit`, `decay_unif`), the data of the center's curve and its independence of x₁ (`ValidCenter`, `valid_agree`), C(N) = `Cc n N` (`center_const_exists`, `Cc_spec`), and C continuous at every non-whole N₀ > max (1, n/2) (`Cc_continuousAt`, `cont_of_rate`) and on every (k, k + 1), k ≥ 2 (`Cc_continuousOn_gap`) | 85 | same |
| `DSS/EchoFreePole.lean` | Theorem 1, step 3 (#1329, rows 86, 87): the reference curve P + a_K (w^K − w^N) and its residual (`theta_*`, `Epoly_resid`, `EPhi_abstract`), the forced linear bound (`forced_bound`, `rderiv_forced`), \|C(N) + a_K(N)\| ≤ M near a whole K ≥ 2 (`pole_one`, `pole_bound_at`), C(N)(N − K) → −R_K/2 (`pole_limit`), `NormalFormData n (Cc n) k₀` (`normalFormData_Cc`) and the zeros of the center's constant (`echoFree_zeros_center`) | 86, 87 | same |

## lean/README.md, check list (after the last line of the list; run from lean/)

    cd lean && lake env lean review/Axioms_leannode.lean      # #1329 rows 85-87, the center's constant: propext, Classical.choice, Quot.sound (62 theorems)
    cd lean && lake env lean review/MustFail_leannode.lean    # #1329 row 85 (Cont, Flow, SlowCont): must fail (11 errors)
    cd lean && lake env lean review/MustFail_leannode_2.lean  # #1329 row 85 (Unif): must fail (23 errors)
    cd lean && lake env lean review/MustFail_leannode_3.lean  # #1329 rows 86-87 (Pole): must fail (44 errors)
    cd lean && python3 review/check_leannode.py               # #1329: center series in a, the uniform start, the flow in N, the rate, the pole numerically; exit 0 (`--mutate=eq3`, `jump`, `cone`, `dyc`, `ode_sign`, `Cjump`, `rate`, `pole`: exit 1)

(`review/check_leannode.py` needs mpmath, numpy and scipy; on the sprites run it with `~/venv/bin/python`; about 25 s.)

## proof/FORMAL.md §5, paragraphs per row (after "Row 69")

- Row 85, proved in #1329 (`lean/DSS/EchoFreeCont.lean`, `EchoFreeFlow.lean`, `EchoFreeSlowCont.lean`, `EchoFreeUnif.lean`), step 2 of the theorem, the
  continuity of C(N) between whole numbers. C(N) is the limit of r = (ψ_c − ψ₀)/w^N (`Cc n N`, defined as the limit along every `ValidCenter`; `valid_agree`: two
  starts x₂ ≤ x₁ give the same plane solution near y = 1, by Grönwall along the center's curve, y strictly decreasing in x). The proof is the route of the note:
  (i) `coeff_cont_built`: each coefficient of b, c, p, m is a polynomial in a (induction on the stages of `CentreExist`), `ev_joint`, `center_ev_joint`: the sums
  are jointly continuous on a box, so `center_start_unif`: the conditions of `center_start` at (a₀, 0) are open, one x₁ and one δ serve every a with
  \|a − a₀\| < δ. (ii) `flow_compare`: two cone solutions differ at y by `gronwallBound δ K (K (\|κ − κ′\| + \|N − N′\|)) (c − y)`, K a Lipschitz constant of `fld` on the box
  (`fld_lip_joint`, C¹ with the bracket positive); `flow_cont`: the starts differ, so both are compared at min (Y N, Y N₀). (iii) `slow_unif`: |N − j| ≥ c j with c = c₀/2
  for N within c₀ of N₀, `slowRho` and `slowB` continuous, and |a_j| w^j ≤ (B + 1) c (w/ρm)^j from `slow_bound`, so `continuousOn_tsum`. (iv) `dev_explicit`,
  `H_bound_explicit`: the proof of `center_curve_deviation` with every constant explicit (L = `Lf n N T`, T from `s_decay_explicit`, whose constant is
  max (ψ(w₁)²/w₁^(1+ε), Y²), so ≤ max (2/w₁^ε, Y²) since ψ² < 2 w by (S4)), `rate_lemma`: r′ = r h, \|h\| ≤ L w^(ε−1), \|r\| ≤ R give \|r − C\| ≤ (L R/ε) w^ε
  (monotone r ± A w^ε). (v) `Cc_continuousAt`: near N₀ the solutions χ_N from the uniform start x₁ are valid data, T, L, R are bounded by continuity at N₀,
  r_N(w) is continuous in N at each w < v₀ (`flow_cont`, `slow_unif`), so `cont_of_rate`. The constants are uniform on a neighborhood of each N₀, not on a compact interval; continuity is local.
  `review/check_leannode.py` redoes the center series, the start, the flow in N and C(N) numerically (`--mutate=eq3`, `jump`, `cone`, `dyc`, `ode_sign`, `Cjump`, `rate` exit 1).
- Row 86, proved in #1329 (`lean/DSS/EchoFreePole.lean`), step 3, the pole. Near a whole K the slow series is not a reference (a_K = R_K(N)/(2 (N − K)) is large, ρ shrinks), so ψ_c
  is compared with Φ = P + θ, P = Σ_(i<K) a_i w^i, θ = a_K (w^K − w^N), which is regular at N = K (`one_sub_rpow_bound`: \|1 − w^τ\| ≤ 4 \|τ\| w^(−1/2); `theta_bound`,
  `theta'_bound`; `theta_resonance`: R_K w^K + 2 w θ′ − 2 N θ = 0). The residual E(P) = (w (w + 2) + κ (w + P)²) P′ − 2N ((1 + w) P − w) of the polynomial is the polynomial
  `Epoly`; its coefficients are those of `Eser` of the cut sequence (`coe_Epoly`): zero below K (`Eser_trunc_low`, the recursion of `echoA`), R_K at K (`Eser_trunc_k`), zero from 3K on
  (`Eser_trunc_high`), so \|E(P) − R_K w^K\| ≤ M_res w^(K+1) (`Epoly_resid`, M_res = Σ over k < j < 3k of the absolute coefficients, continuous in N at K by `pole_consts_cont`).
  `EPhi_abstract`: \|E(Φ)\| ≤ M₅ w^(K+1) w^(−1/2). `rderiv_forced`: q = (ψ_c − Φ)/w^N has q′ = h q + f, h as in `pow_bound` (so \|h\| ≤ L w^(ε−1)), f = −E(Φ)/(D w^N), \|f\| ≤ (M₅/2) w^(−3/4);
  `forced_bound`: Y = (1 + q²) exp (2 (L/ε) w^ε + 4 M w^(1/4)) is nondecreasing, so q² is bounded by (1 + q(u)²) exp (…) for w < u. `tail_bound`: ψ₀ − P − a_K w^K = O(w^(K+1)) for fixed N
  (`slow_bound`), so q → C + a_K, `pole_one`: (C(N) + a_K(N))² ≤ `Bpole`, `pole_bound_at`: uniform near K (neighborhood and constants as in `Cc_continuousAt`, at N₀ = K), `pole_limit`:
  C(N) (N − K) = −R_K(N)/2 + (N − K)(C + a_K) → −R_K/2. Row 87: `normalFormData_Cc` (ξ₀ = 1, η = 0, ρ(N) = 2 (N − K) C(N), ρ(K) = −R_K), `echoFree_zeros_center`.
  `review/check_leannode.py` (e) prints C (N − 2) for N − 2 = ±0.1, ±0.03, ±0.01 at n = 2 (R_2 = 12, the limit −6; the error is about 7 \|N − 2\|, the O(1) term).
