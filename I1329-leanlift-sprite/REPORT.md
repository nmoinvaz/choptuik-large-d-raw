# leanlift REPORT (#1329, FORMAL.md rows 97 to 99): from the plane curve to a solution in x, smooth at the light cone

Branch `wip/i1329-lean-lift` (on `wip/i1329-lean-node`), commits `lean: ...`. Start 2026-12-26 07:59 UTC (`start.txt`), done 10:50 UTC.
New: lean/DSS/EchoFreeLiftAlg, LiftX, LiftGlue, LiftSol, Lift, LiftZero, LiftSmooth, LiftCone, LiftFlat, LiftConv, LiftThm (11 import lines at the end of DSS.lean);
review/Axioms_leanlift.lean, MustFail_leanlift.lean, _2, check_leanlift.py. Paste text (rows 97 to 99, README, check list): ~/outleanlift/rows.md.

## Proved (no sorry, no new axiom, warningAsError on; `lake build` of the 11 modules exit 0, 8951 jobs)
Items 1 to 6 are done. Every statement is a theorem of the file named; `Solves n b c p m s` = at every x of s the fields have derivatives with
`Eqs` (E1 to E4) and `Mc = 0`.
1. **Row 97, inverse algebra** (`EchoFreeLiftAlg`): with q = 2a²(2w(1−ψ)−ψ²)/(w(w+2)), b = 1+q/(n−1), c = x(1+w), p = aψ/w, m = −a(2−ψ)/(w+2),
   `lift_eqs`, `lift_M`: Eqs and Mc = 0 hold for n ≠ 1, x ≠ 0, w ≠ 0, w+2 ≠ 0 with the derivatives `jb jc jp jm`; `hasDerivAt_lift`: they are the derivatives when
   dw/dx = (1+w)(q−1)/x and dψ/dx = n(1+w)(w−(1+w)ψ)/(x w (w+2)). `fld_dpx`: this dψ/dx is −fld · dw/dx (the plane system, with κ = 2a²/(1−2a²), N = n/(2(1−2a²))).
2. **x along the curve** (`EchoFreeLiftX`): `hq_bounds` 0 < q ≤ 2a² (so 1−q ≥ 1−2a²), `x_along_curve`: x(y) = x₁ exp(∫_y^{y₁} 1/(η(1−q))) is continuous, strictly decreasing,
   has derivative x/(y(q−1)), X y < x_c, limit x_c at y → 1⁺; `inv_anti`: the inverse Y on [x₁, x_c) with derivative 1/X′(Y x), limits y₁ at x₁ and 1 at x_c.
3. **One solution from the center to the cone** (`EchoFreeLift`): `exists_solution_to_cone`: for n > 1, N > n/2 there are a > 0 (2a² = 1−n/(2N)), 0 < x₁ < x_c and b c p m on (0, x_c),
   equal to the center's series on (0, x₁], with `Solves` on (0, x_c), c > x, and c − x → 0 at x_c. `lift_core` also gives that on (x₁, x_c) they are the formula fields at (Y x −1, 1−χ(Y x)).
   (`EchoFreeLiftGlue`: `glue_solves`, a local `hasDerivAt_of_hasDerivAt_of_ne`; `EchoFreeLiftSol`: `formula_solves`, `series_eq_formula`.)
4. **Row 98, C = 0** (`EchoFreeLiftCone`, `...Zero`, `...Smooth`): `solution_smooth_at_cone`: for n > 1, N > n/2, N > 1 not whole, `Cc n N = 0`: a, x₁ < x_c, d > 0 and b c p m on (0, x_c+d), equal to the
   center's series on (0, x₁], with `Solves` on all of (0, x_c+d), `ContDiffOn ℝ ∞` of each on (0, x_c+d), c x_c = x_c, c > x on (0, x_c), c < x on (x_c, x_c+d). Steps: `valid_zero` (C = 0 gives ψ_c = ψ₀ on (0, w₂)
   by the two-sided bound of `deviation_pow`), `X_eq_Xt` (x(1+w) = x_c exp ∫₀^w G), `inverse_near` (C^∞ inverse at every point of an interval, `OpenPartialHomeomorph.contDiffAt_symm_deriv`),
   `tilde_solvesAt_ne` (x ≠ x_c, from `psi0_dpx` and `slow_curve`), `solvesAt_limit` (x_c, by continuity of the C^∞ derivatives), `solves_smooth` (bootstrap on (0, x_c)).
5. **The converse** (`EchoFreeLiftFlat`, `...Conv`): `converse_smooth`: for a `ValidCenter` datum with the fields of `IsLift` (the conclusion of `lift_core`), N > 1 not whole, whole K > N: if p and c, on (x_c−ε, x_c),
   are restrictions of functions `ContDiffAt ℝ K` at x_c, then `Cc n N = 0`. `flat_zero`: a C^M function with z/w^N → C, N < M not whole, has C = 0 (Taylor with Peano remainder).
   `smooth_extension_of_Cc_zero`, `smooth_iff_Cc_zero`: C(N) = 0 if and only if p and c extend C^K at x_c for some whole K > N. **The class is C^K two-sided at x_c** (not C^K from the left only).
6. **Row 99, Theorem 1 in x** (`EchoFreeLiftThm`): `theorem1_in_x`: for 1 < n < 4, k₀ > 1, k₀ > 2/(4−n) there are N_j in (k₀+j, k₀+j+1), strictly increasing, unbounded, each with `ConeSolution n (N j)`
   (the conclusion of item 4: fields on (0, x_c+d), the center's series near 0, `Solves`, C^∞, the cone included). Uses `echoFree_zeros_center` and `coneSolution_of_Cc_zero`.

## Hypotheses / not in Lean
- No hypothesis stands for an unproved fact. Not in Lean: that E1 to E4 and M = 0 are the Einstein–scalar equations for the ansatz (the note's transcription).
- **Smoothness is C^∞ (`ContDiffOn ℝ ∞`), not analytic.** ψ₀ is a convergent power series (`slow_ok`) but `ev f` is only proved C^∞ (`contDiffOn_ev`), the primitive Φ = ∫G and the bootstrap on (0, x_c) are C^∞ arguments.
  Analytic would need: sums of series are `AnalyticAt`, a primitive of an analytic function is analytic, an analytic ODE solution is analytic. The inverse function theorem in Mathlib already takes n = ω.
- Item 1's form at w = 0 is not a theorem: at w = 0, E1, E2, E4 do not involve s′ and E3 reduces to s(0) = N/(N−1); the cone point is reached by continuity (`solvesAt_limit`), so no s-equation was needed (docstring of `EchoFreeLiftAlg`).
- The converse needs the two-sided class and the fields of `IsLift`; a statement for any solution of E1 to E4 with the center's series (uniqueness) is not proved.

## Checks (exit codes)
| check | result |
|---|---|
| `lake build` of the 11 modules (real `import Mathlib`) | exit 0, "Build completed successfully (8951 jobs)" |
| `review/Axioms_leanlift.lean` (`import DSS` replaced by the 11 imports) | exit 0, 65 declarations, only propext, Classical.choice, Quot.sound |
| `review/MustFail_leanlift.lean`, `_2` (same replacement) | exit 1 each, 45 and 44 errors (headers); every `wrong_*` (31 and 34) has at least one error, no unknown-name error |
| `python3 ~/covstatic.py ~/wleanlift <11 files> leanlift` | 65 theorems, 65 printed, 65 breaks, the four lists empty |
| `~/venv/bin/python review/check_leanlift.py` | exit 0 (15 s); `--mutate=` e3, psi_sign, G_sign, kappa, cone, integerN, M_sign: exit 1 each |
The python check shares only the statements: sympy (the identities of item 1, exact), mpmath (the slow series, x(w) = x_c exp ∫G, E1 to E4, M = 0, β = a at w = −0.01…0.01 including w = 0, residual ≤ 2e-22), flatness (|z‴| of w^2.5).

## What failed / findings
- The earlier plan "state with sorry first" was done in the head, not in the file: each statement was written in its final form before its proof.
- `MustFail` breaks copy the true proof scripts with one statement changed (generated by ~/outleanlift/gen_mustfail.py from the files), so they are as strong as the earlier agents'.
- A rebuild of the chain after an edit of an upstream file costs 8 to 13 min (cold page cache), 1 to 4 min warm; `Pole` was not built in the shared `.lake` and took about 13 min the first time.
- Not a defect of the note: Theorem 1's "analytic" holds here as C^∞ (above). No statement of the note turned out wrong.
- Item 4's route differs from the brief's in one place: smoothness at x_c is shown through the C^∞ inverse of x̃ and continuity of derivatives, not through a pointwise identity at w = 0.

## Next
1. Analytic in place of C^∞ (the three facts above), if Theorem 1 should say analytic.
2. The converse for C^K from the left only (one-sided inverse function theorem, `ContDiffWithinAt` on `Iic x_c`), and for any solution of E1 to E4 equal to the series near 0 (uniqueness of the continuation).
3. The pointwise equation for s = ψ/w at w = 0 (a lemma `lift_eqs_s`), if a proof without the continuity step is wanted.
