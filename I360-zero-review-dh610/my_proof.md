# My own proof sketch, written before reading proof/A_simple_zero.md (2026-12-24, from the task statement and A_stokes_link.md)

Setting. M odd, p = (F, ω) the data (M+1 real numbers for F plus ω, minus the phase: M+1 real unknowns). Z-hat(p) the formal series
of u²Z' = H(u, Z), a(p) = Z(0). S(p) = the multipliers = (a linear image of) the coefficient c(p) of the first exponential of the
jump Δ(u;p) = Z+ − Z−. A_stokes_link: S(p) = 0 iff Z-hat(p) converges (Thm 1, Thm 2, Lemma C, all conditional on H1).

Claim: DS(p*) v = 0 (v not along the phase) is impossible at a zero p* where the program closes.

1. Differentiate the family. W = ∂_v Z-hat solves the variational equation u²W' = H_Z(u, Z) W + H_p v. Its formal series is the
   p-derivative of Z-hat. The lateral sums W± := ∂_v Z±. Need (G1): Z±(u;p) analytic in complex p near p*, with the Gevrey
   bounds uniform; then W± has expansion W-hat on the same sectors (Cauchy estimates). Alternative without G1: apply H1 to the
   doubled system (Z, W) and identify its sums with ∂_p Z± by uniqueness (opening > π).
2. At the zero Δ(·;p*) ≡ 0, so δΔ := W+ − W− solves the homogeneous linear equation u²δΔ' = A(u) δΔ, A = H_Z(u, Z(u)),
   with A0 = H_Z(0,a) of the single system (spectra {0}, {1/2}, diagonalizable). Lemma C applies to δΔ with no change.
3. The first exponential of δΔ is ∂_v c = (DS v)·(constant matrix): by differentiating Δ = e^(−1/2u) u^B (c + o(1)) in p at c = 0,
   where the o(1) must be uniform under p-differentiation (G1 again). So DS v = 0 ⇒ the first exponential of δΔ is absent ⇒
   (Prop. 3 / Lemma C) δΔ ≡ 0 ⇒ W+ = W− ⇒ (Thm 2 for the linear equation: glue, periodic, bounded, removable) W-hat converges.
4. W-hat = ∂_v Z-hat converges with radius ≥ radius of Z. (The linear equation has coefficients analytic in |u| < ρ_Z, W is
   single valued near 0, so single valued on the punctured disc, bounded, removable.)
5. The program (all-harmonics closing at radius ρ ≤ ρ_Z) certifies the Jacobian L of the series system (unknowns all
   coefficients and ω, F fixed by the gauge) as injective on a weighted space at ρ. W-hat is a nonzero kernel vector of L
   (L W-hat = 0, because the series system's residual is the equation for Z-hat's coefficients and the variation
   keeps it zero). Contradiction if W-hat is in the space of injectivity. It is in the ρ'-space for every ρ' < ρ_Z; it is in
   the ρ-space if ρ < ρ_Z strictly or if the radius is > ρ. Point to test: injectivity at ρ implies injectivity at ρ' < ρ?
6. Phase: translation θ → θ + c acts on F_μ by e^(iμc), is a symmetry of the equations; it gives a kernel vector of L and of
   DS (S is covariant). Both sides lose it by fixing a gauge; modulo the phase means the quotient of both by the same line.
7. Dimension count: DS nonsingular on a quotient of dim M+1 needs the kernel of L, the series Jacobian, to be exactly the phase
   line (plus whatever frequency freedom is removed). "L stands for DS" is not needed: only the implication kernel(DS) ⊂
   converging variations ⊂ kernel(L). The converse (a kernel vector of L gives one of DS) is needed only for equality of dimensions,
   which the claim does not use.

Points I expect to be weak:
(a) step 5: radius of W-hat versus the radius at which the program's operator is shown injective;
(b) step 1: parameter dependence of the lateral sums (G1) and step 3: uniformity of o(1); the doubled system's leading matrix is
    not diagonalizable in general (coupling from Z to W), so H1 as used for the single system does not literally apply to it
    and the Puiseux/level question (a Jordan block ½ + N gives exponents ½ ± c·u^(1/2): a second level) must be answered;
(c) step 6: the phase;
(d) step 7 and the large-order relation: not needed if the claim is only nonsingularity.
