# Text for FORMAL.md (rows 97 to 99), lean/README.md (table and check list), lean/review/coverage.txt, by leanlift (#1329)

Nothing here has been pasted. Names are as in the files at the commit of this branch (wip/i1329-lean-lift, on wip/i1329-lean-node).

## lean/review/coverage.txt

No `target` lines: no theorem of the eleven files has a dot in its name, and every break is named `wrong_<name>` in the namespace of its theorem
(`DSS.EchoFreeLiftAlg`, `DSS.EchoFreeLiftX`, `DSS.EchoFreeLiftGlue`, `DSS.EchoFreeLiftSol`, `DSS.EchoFreeLift`, `DSS.EchoFreeLiftZero`,
`DSS.EchoFreeLiftSmooth`, `DSS.EchoFreeLiftCone`, `DSS.EchoFreeLiftFlat`, `DSS.EchoFreeLiftConv`, `DSS.EchoFreeLiftThm`).
`python3 ~/covstatic.py ~/wleanlift EchoFreeLiftAlg,EchoFreeLiftX,EchoFreeLiftGlue,EchoFreeLiftSol,EchoFreeLift,EchoFreeLiftZero,EchoFreeLiftSmooth,EchoFreeLiftCone,EchoFreeLiftFlat,EchoFreeLiftConv,EchoFreeLiftThm leanlift`:
65 theorems, 65 printed, 65 breaks, the four lists empty.

## proof/FORMAL.md §3, candidate table (columns: # | Result (where) | What the Lean statement would say | Present in Mathlib | Missing | Effort | Value)

| 97 | Theorem 1 of [notes/NEW_MATH.md](../notes/NEW_MATH.md), the lift: from the plane curve to a solution in x | for n > 1, N > n/2: fields b, c, p, m of x on (0, x_c), equal to the center's series on (0, x₁], that solve E1–E4 (`DSS.CssConstraint.Eqs`) and M = 0 (`Mc`) at every point, with c > x there and c − x → 0 at x_c (`exists_solution_to_cone`). The fields are, in w = c/x − 1, ψ = W p/β, β = a: q = 2a² (2w (1 − ψ) − ψ²)/(w (w + 2)), b = 1 + q/(n − 1), c = x (1 + w), p = a ψ/w, m = −a (2 − ψ)/(w + 2), with dw/dx = (1 + w)(q − 1)/x and dψ/dx = n (1 + w)(w − (1 + w) ψ)/(x w (w + 2)) (`lift_eqs`, `lift_M`: identities of rational functions in a, n; `hasDerivAt_lift`; `fld_dpx`: dψ/dx = the plane field times dw/dx). x(y) = x₁ exp (∫_y^{y₁} dη/(η (1 − q))): 1 − q ≥ 1 − 2a² (`hq_bounds`), x strictly decreasing in y, bounded, with a limit x_c at y → 1⁺ (`x_along_curve`), with a differentiable inverse (`inv_anti`); glued with the series at x₁ (`glue_solves`, `series_eq_formula`, `lift_core`) | `intervalIntegral.integral_hasDerivAt_left`, `AntitoneOn.tendsto_nhdsWithin_Ioo_right`, `strictAntiOn_of_deriv_neg`, `HasDerivAt.of_local_left_inverse`, `hasDerivWithinAt_Ici_of_tendsto_deriv` | the equations as the Einstein–scalar ones | M | medium |
| 98 | Theorem 1, the lift: C(N) = 0 gives a solution C^∞ at the cone, and the converse | for N > 1 not whole, N > n/2: if `Cc n N = 0`, the center's curve equals the slow curve ψ₀ = `ev (ser (echoA n N))` on (0, w₂) (`valid_zero`, from the two-sided bound of `deviation_pow` and r (w) → 0); then s = ψ₀/w is C^∞, q (w) = `qs a w (S w)` has q (0) = 2a² < 1, x̃ (w) = x_c exp (∫₀^w G), G = 1/((1 + w)(q − 1)), is C^∞ with x̃′ (0) ≠ 0 and equals x(1 + w) on (0, w₃) (`X_eq_Xt`), its inverse W̃ is C^∞ near x_c (`inverse_near`, `OpenPartialHomeomorph.contDiffAt_symm_deriv`), and the fields at (W̃ (x), ψ₀ (W̃ x)) solve E1–E4 and M = 0 for x ≠ x_c (`tilde_solvesAt_ne`) and at x_c by continuity (`solvesAt_limit`); they agree with the item-3 fields on the left of x_c; `solution_smooth_at_cone`: fields on (0, x_c + d), the center's series near 0, solving E1–E4 and M = 0 at every point, C^∞ on all of (0, x_c + d) (`solves_smooth` for (0, x_c): bootstrap through E1–E4), c (x_c) = x_c, c > x before and c < x after. Converse (`converse_smooth`): if p and c, on (x_c − ε, x_c), are restrictions of functions C^K at x_c (two-sided) for a whole K > N, then `Cc n N = 0`: w̃ = c̃/x − 1 is C^K with w̃′ (x_c) < 0 (`hq_bounds`), Ψ = (w̃ p̃/a)∘w̃⁻¹ is C^K at 0 and equals ψ_c, so z = ψ_c − ψ₀ is C^K at 0 and z/w^N → C(N); `flat_zero` (Taylor, Peano remainder) gives C(N) = 0. With `smooth_extension_of_Cc_zero` (C = 0 gives p̃, c̃ C^∞ at x_c extending p, c) this is `smooth_iff_Cc_zero`: C(N) = 0 exactly when p and c extend C^K at x_c for some whole K > N | `ContDiffAt.toOpenPartialHomeomorph`, `OpenPartialHomeomorph.contDiffAt_symm_deriv`, `contDiffOn_succ_iff_deriv_of_isOpen`, `taylor_isLittleO`, `IsOpen.exists_eq_add_of_deriv_eq` | analyticity (the fields are C^∞, not proved analytic); a one-sided (C^K from the left only) converse | L | large |
| 99 | Theorem 1 of notes/NEW_MATH.md in x | for 1 < n < 4, k₀ > 1, k₀ > 2/(4 − n): N_j in (k₀ + j, k₀ + j + 1), strictly increasing, unbounded, each with `ConeSolution n (N j)`: fields b, c, p, m on (0, x_c + d), equal to the center's series near 0, solving E1–E4 and M = 0 and C^∞ on all of (0, x_c + d), the cone c = x at x_c included (`theorem1_in_x`, from `echoFree_zeros_center` and `coneSolution_of_Cc_zero`) | row 87's `echoFree_zeros_center` | that E1–E4 and M = 0 are the Einstein–scalar equations; analytic in place of C^∞ | S | large |

## proof/FORMAL.md, status table (columns: # | Status | Lean files and main theorems | Not in Lean)

| 97 | proved in Lean | `EchoFreeLiftAlg.lean`: `lift_M`, `lift_eqs`, `hasDerivAt_qw`, `hasDerivAt_lift`; `EchoFreeLiftX.lean`: `qw_bounds`, `hq_bounds`, `x_along_curve`, `inv_anti`; `EchoFreeLiftGlue.lean`: `eqs_solve`, `glue_solves`; `EchoFreeLiftSol.lean`: `fld_dpx`, `formula_solves`, `series_eq_formula`; `EchoFreeLift.lean`: `lift_core`, `exists_solution_to_cone` | that E1–E4 and M = 0 are the Einstein–scalar equations |
| 98 | proved in Lean | `EchoFreeLiftZero.lean`: `valid_zero`; `EchoFreeLiftSmooth.lean`: `contDiffOn_ev`, `solves_smooth`; `EchoFreeLiftCone.lean`: `psi0_eq`, `exists_r0`, `Xt_hasDerivAt`, `Xt_strictAnti`, `X_eq_Xt`, `inverse_near`, `psi0_dpx`, `solvesAt_limit`, `tilde_contDiffAt`, `tilde_solvesAt_ne`, `solution_smooth_at_cone`; `EchoFreeLiftFlat.lean`: `taylor_lim`, `flat_zero`; `EchoFreeLiftConv.lean`: `converse_smooth`, `smooth_extension_of_Cc_zero`, `smooth_iff_Cc_zero` | analyticity of the fields; the converse for C^K from the left only; the equation for s = ψ/w at w = 0 as a pointwise identity (the cone point is reached by continuity of the C^∞ fields) |
| 99 | proved in Lean | `EchoFreeLiftThm.lean`: `coneSolution_of_Cc_zero`, `theorem1_in_x` | that E1–E4 and M = 0 are the Einstein–scalar equations; analytic in place of C^∞ |

## lean/README.md, table (columns: file | statement | FORMAL.md row | axioms)

| `DSS/EchoFreeLiftAlg.lean` | Theorem 1 in x (#1329, row 97): the fields b, c, p, m of the plane curve (w, ψ) solve E1–E4 and M = 0 when dw/dx = (1 + w)(q − 1)/x and dψ/dx = n (1 + w)(w − (1 + w) ψ)/(x w (w + 2)) (`lift_eqs`, `lift_M`, `hasDerivAt_lift`) | 97 | same |
| `DSS/EchoFreeLiftX.lean` | Theorem 1 in x (row 97): 0 < q ≤ 2a² < 1 on the plane solution, x (y) = x₁ exp (∫ 1/(y (1 − q))) is decreasing with a limit x_c (`x_along_curve`), and its inverse (`inv_anti`) | 97 | same |
| `DSS/EchoFreeLiftGlue.lean` | Theorem 1 in x (row 97): E1–E4 determine the derivatives (`eqs_solve`); fields continuous at x₀ that solve E1–E4 on both sides solve them at x₀ (`glue_solves`) | 97 | same |
| `DSS/EchoFreeLiftSol.lean` | Theorem 1 in x (row 97): the plane solution's fields of x solve E1–E4 (`formula_solves`, `fld_dpx`); the center's series are those fields (`series_eq_formula`) | 97 | same |
| `DSS/EchoFreeLift.lean` | Theorem 1 in x (row 97): one solution from the center to the cone, c > x, c − x → 0 at x_c (`lift_core`, `exists_solution_to_cone`) | 97 | same |
| `DSS/EchoFreeLiftZero.lean` | Theorem 1 in x (row 98): `Cc n N = 0` gives ψ_c = ψ₀ on (0, w₂) (`valid_zero`) | 98 | same |
| `DSS/EchoFreeLiftSmooth.lean` | Theorem 1 in x (row 98): sums of series are C^∞ (`contDiffOn_ev`); fields that solve E1–E4 on an open set are C^∞ there (`solves_smooth`) | 98 | same |
| `DSS/EchoFreeLiftCone.lean` | Theorem 1 in x (row 98): the analytic curve through the cone: x̃ = x_c exp (∫ G), its C^∞ inverse, the fields beyond the cone, `solution_smooth_at_cone` | 98 | same |
| `DSS/EchoFreeLiftFlat.lean` | Theorem 1 in x (row 98): a C^M function with z/w^N → C, N < M not whole, has C = 0 (`flat_zero`) | 98 | same |
| `DSS/EchoFreeLiftConv.lean` | Theorem 1 in x (row 98): C^K at x_c for p and c, K > N whole, forces `Cc n N = 0` (`converse_smooth`); `Cc n N = 0` gives C^∞ extensions (`smooth_extension_of_Cc_zero`); so smooth at the cone exactly when C = 0 (`smooth_iff_Cc_zero`) | 98 | same |
| `DSS/EchoFreeLiftThm.lean` | Theorem 1 in x (row 99): N_j in (k₀ + j, k₀ + j + 1) with a C^∞ solution of E1–E4 and M = 0 through the cone (`theorem1_in_x`) | 99 | same |

## lean/README.md, check list (after the last line of the list; run from lean/)

    cd lean && lake env lean review/Axioms_leanlift.lean       # #1329 rows 97-99, the lift to x: propext, Classical.choice, Quot.sound (65 theorems)
    cd lean && lake env lean review/MustFail_leanlift.lean     # #1329 rows 97-98 (Alg, X, Glue, Sol, Lift, Zero, Smooth): must fail (45 errors)
    cd lean && lake env lean review/MustFail_leanlift_2.lean   # #1329 rows 98-99 (Cone, Flat, Conv, Thm): must fail (44 errors)
    cd lean && python3 review/check_leanlift.py                # #1329: the lift identities (sympy), the lifted slow curve through the cone (mpmath), flatness; exit 0 (`--mutate=e3`, `psi_sign`, `G_sign`, `kappa`, `cone`, `integerN`, `M_sign`: exit 1)

(`review/check_leanlift.py` needs sympy and mpmath; on the sprites run it with `~/venv/bin/python`; about 15 s.)

## proof/FORMAL.md §5, paragraphs per row

- Row 97, proved in #1329 (`lean/DSS/EchoFreeLiftAlg.lean`, `EchoFreeLiftX.lean`, `EchoFreeLiftGlue.lean`, `EchoFreeLiftSol.lean`, `EchoFreeLift.lean`), the lift. In w = y − 1,
  ψ = 1 − χ: q = 2a² (2w (1 − ψ) − ψ²)/(w (w + 2)), b = 1 + q/(n − 1), c = x (1 + w), p = a ψ/w, m = −a (2 − ψ)/(w + 2) satisfy E1–E4 and M = 0 as an identity of rational
  functions of (x, w, ψ, a, n) when w′ = (1 + w)(q − 1)/x and ψ′ = n (1 + w)(w − (1 + w) ψ)/(x w (w + 2)); the plane system's ψ′ = planeField · w′ is this ψ′
  (`fld_dpx`; no division by the bracket is needed in `psi0_dpx`). 1 − q ≥ 1 − 2a² (`hq_bounds`: 0 < q ≤ 2a²), so x(y) = x₁ exp (∫_y^{y₁} 1/(η (1 − q))) is strictly decreasing, bounded
  by x₁ y₁^(1/(1 − 2a²)) and has a limit x_c (`x_along_curve`, antitone and bounded); `inv_anti` gives the inverse Y and its derivative, its limits y₁ at x₁ and 1 at x_c.
  `lift_core`: the series fields on (0, x₁] and the formula fields on (x₁, x_c) are glued at x₁ with `glue_solves` (continuous there, E1–E4 on both sides, the nonzero denominators
  x, x ± c); `series_eq_formula` gives equal values from β = a (`center_beta`) and M = 0. Not in Lean: that E1–E4 are the Einstein–scalar equations.
- Row 98, proved in #1329 (`EchoFreeLiftZero.lean`, `EchoFreeLiftSmooth.lean`, `EchoFreeLiftCone.lean`, `EchoFreeLiftFlat.lean`, `EchoFreeLiftConv.lean`). `valid_zero`: with C = 0,
  r (v)² e^(−2 (L/ε) v^ε) ≤ r (w)² → 0 (`deviation_pow`), so r = 0 on (0, w₂). With ψ₀ = w S (w), S = `ev (sh (ser (echoA n N)))`, G = 1/((1 + w)(q − 1)) is C^∞ near 0 (q (0) = 2a² < 1),
  X̃ = x_c exp (∫₀^w G) is C^∞, X̃′ (0) = x_c G (0) ≠ 0, and X (1 + w) = X̃ (w) on (0, w₃) (the log has the same derivative and the same limit at 0⁺). The inverse W̃ is C^∞ at every
  point of an interval around x_c (`OpenPartialHomeomorph.contDiffAt_symm_deriv`). For x ≠ x_c the fields at (W̃ x, ψ₀ (W̃ x)) solve E1–E4 and M = 0 by `hasDerivAt_lift`, `psi0_dpx` and the
  plane relation of `slow_curve`; at x_c, the derivatives are continuous, so E1–E4 and M = 0 pass to the limit (`solvesAt_limit`; E3 at the cone says (q − 1) p + (n/2)(p + m) = 0, that is
  s (0) = N/(N − 1)). They agree with the item-3 fields on the left of x_c (`X` is strictly decreasing, so the inverses agree). On (0, x_c) the fields are C^∞ because E1–E4 give each derivative
  as a rational function of the fields (`solves_smooth`: induction on the order). The class of the smoothness is C^∞ (`ContDiffOn ℝ ∞`), not analytic.
  The converse (`converse_smooth`) takes the class "p and c are restrictions of functions C^K at x_c, two-sided, for a whole K > N" (the two-sided class is that of a solution smooth at the cone;
  one-sided C^K from the left is not treated). `flat_zero`: Taylor with Peano's remainder, the coefficients of order i < N vanish since z/w^i = (z/w^N) w^(N − i) → 0, and z/w^M → d_M/M!, M = ⌊N⌋ + 1.
  `review/check_leanlift.py` redoes the lift identities, the lifted slow curve through the cone and flatness (`--mutate=e3`, `psi_sign`, `G_sign`, `kappa`, `cone`, `integerN`, `M_sign` exit 1).
- Row 99, proved in #1329 (`EchoFreeLiftThm.lean`): `theorem1_in_x`, `echoFree_zeros_center` (row 87) and `coneSolution_of_Cc_zero` (row 98) together: for 1 < n < 4, k₀ > 1, k₀ > 2/(4 − n), the
  N_j in (k₀ + j, k₀ + j + 1) with `Cc n (N j) = 0` are non-whole, > n/2 (> 2), and each has a `ConeSolution`. Not in Lean: that E1–E4 and M = 0 are the Einstein–scalar equations for the ansatz.
