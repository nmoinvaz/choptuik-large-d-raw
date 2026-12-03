**Scope: Proposition 4 step (v) and the assembly of eq:prop4 (row 8's last gap).**

Goal, in a new file `lean/DSS/Proposition4Product.lean`. Take 0 < x < 1 with |Φ| < (√3/2)π, and s with Im s ≠ 0 and
−1 < Re s < 1. These are the paper's conditions: s = iμω, with μω ≠ 0. Let y(ε) = x ₂F₁(α, β; κ(ε); x²). Then:
- there are y_k with y(ε) = Σ_{k<N} y_kε^k + O(ε^N) as ε → 0⁺, for every N, and they are unique;
- with M_k = x²(1 − x²)^(−1−s) Γ(k + s + ½)(K τ₀^(−(k+s+½)) + K′ τ₋₁^(−(k+s+½))), there is a C with
  ‖y_k − M_k‖ ≤ C‖M_k‖/k for every k ≥ 1.

This is eq:prop4 with K and K′ as the paper defines them (`Kc s ℓ`/(Γ(α)Γ(β))). With it row 8 has no gap.

Route. Each step uses statements already in Lean.
1. *The product (step (v)).* `y_watson` gives y = x P(κ)(2Σ_{m<N} H_mΓ(m + β)ε^(m+β) + O(ε^(N+Re β))).
   - P(κ) = Q(ε)(2ε)^(−β)(1 + ε)^β/Γ(β), so the powers ε^(±β) cancel.
   - `binet` gives Q's series b to every order. (1 + ε)^β is analytic for |ε| < 1, so its coefficients are at most
     M·2^j by Cauchy's estimate. `wsum_mul` then bounds their product: ‖c_j‖ ≤ D j!/r^j for every r < π.
   - The product of two asymptotic series is their Cauchy product. So y_k = (x2^(1−β)/Γ(β)) Σ_{j≤k} c_j a_(k−j), with
     a_m = H_mΓ(m + β).
2. *Exact factorial growth of a.* `step_iii_paper` writes H_m as the τ₀ term plus the τ₋₁ term, each times
   1 + O(1/m).
   - |τ₀| = |τ₋₁|. `K_identity` and `weight` at k = 0 give |h₋₁| = W|h₀|, with W = e^(−2 Im s(π − arg τ₋₁)) ≠ 1.
   - So the two terms cannot cancel.
   - With `R_tendsto` for Γ(m + α)Γ(m + β)/m!, this gives c·gfac(m) ≤ |a_m| ≤ C·gfac(m) for m ≥ m₀, with
     ρ_A = |τ₀| and p = Re s − ½. The upper bound holds for every m.
3. *Lemma product.* `product_lemma` asks for the lower bound at every k, but a_m may vanish at small m.
   - I split its proof into a bound that needs only the upper bound, |(ab)_k − b₀a_k| ≤ E·gfac(k)/k, and the step
     that uses the lower bound at k.
   - `product_lemma`'s statement is unchanged.
   - With ρ_A = |τ₀| < r < π, this gives y_k = (x2^(1−β)/Γ(β)) a_k (1 + O(1/k)).
4. *Step (vi).*
   - `ratio_isBigO` gives Γ(k + α)Γ(k + β)/k! = Γ(k + s + ½)(1 + O(1/k)).
   - `term_identity` turns each term into the term of eq:prop4.
   - `weight` gives |T₋₁| = W|T₀| for each k. So |T₀ + T₋₁| ≥ |1 − W||T₀|, and the factors 1 + O(1/k) of the two terms
     combine into one.

Controls (false statements proved false). The closing post will name the final list:
- eq:prop4 without the ℓ = −1 term, at one x and s;
- eq:prop4 with K and K′ both multiplied by 2^(s/2) (the factor 2^(1−β) dropped), at one x and s;
- the combining step with W = 1, where T₀ = −T₋₁ makes it fail.

The review files follow the usual rules.

The independent check is mpmath, numerical evidence.
- It computes y_k from the hypergeometric sum. Each order is a finite sum over n ≤ k of (α)_n(β)_n x^(2n)/n! times the
  ε-series of 1/(κ)_n. It uses 300 digits or more, set by the cancellation that `row8/loss_yk.py` measured.
- It computes a_m from H's Taylor series by power-series arithmetic, and c_j from DLMF 5.11.8 times the binomial
  series.
- (a) y_k = (x2^(1−β)/Γ(β))(c * a)_k to the working precision for k ≤ 150. This tests step (v)'s identity.
- (b) k·|y_k/((x2^(1−β)/Γ(β))a_k) − 1| stays bounded. This tests the product's rate.
- (c) k·|y_k/M_k − 1| stays bounded.
- These run at x = 0.5, 0.8 and 0.9, and at s = 0.5i and s = −0.3 − 0.8i.
- Mutations that must fail: 2^(1−β) dropped (a), ε^β left uncancelled (a), and the ℓ = −1 term dropped (c).
- `I1135-mac/row8/check_p4.py` (D) already checked eq:prop4 against y_k from the same hypergeometric sum. This check
  adds the factorization of step (v) and the product's rate. It is new code and shares none with check_p4.py.
- Raw output goes to `I1135-mac/stepv/`.

Not in this item:
- the case |Φ| > (√3/2)π, where ±iπ govern the late orders. The paper states no formula there.
- Proposition 3's uniformity in n.

Size L. ETA 2026-12-05 18:00 UTC. Branch `wip/i1135-stepv`, on `wip/i1135-binet`.
