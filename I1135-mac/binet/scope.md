**Scope: Proposition 4 step (iv), Binet's series of the prefactor (row 8; queue items 8–12 are done).**

Goal, in `lean/DSS/Proposition4Binet.lean`. Take Im β ≠ 0 and the prefactor Q(ε) = P(κ)(2ε)^β(1 + ε)^(−β)Γ(β), which is `Q` in `Proposition4Rate.lean`. Then:
- Q(ε) has an asymptotic series 1 + Σ_{j≥1} p_j ε^j as ε → 0⁺, to every order;
- for every r < π there is a D with |p_j| ≤ D j!/r^j.

This is the bound that Lemma product (`product_lemma`) needs for b, for every |τ₀| < π. Lean has step (iv) only to 1 + O(ε) now.

Route. Every step uses Mathlib pieces or what is in Lean already.
1. *The Laplace density.* F(t) = [(e^{βt} − 1) − β(1 − e^{−t})]/(t(1 − e^{−t})), with F(0) = β(β + 1)/2.
   - F is analytic except at t = 2πim, m ≠ 0, where it is unbounded (by `dslope`, as for `q` in `Proposition4.lean`).
   - It is bounded by C e^{ct} on t ≥ 0.
2. *Binet's representation.* g(κ) = Γ(κ)/(Γ(κ − β)κ^β) = exp(−∫₀^∞ e^{−κt}F(t) dt) for real κ large.
   - Both sides follow `g_step`'s recursion, because ∫₀^∞ e^{−κt}(e^{ct} − 1)/t dt = −log(1 − c/κ) by termwise integration.
   - Both tend to 1 (`g_tendsto`).
   - Stated with exp, no branch of log enters.
3. *Watson.* With κ = (1 + 1/ε)/2 and t = 2τ, log Q is a Laplace integral in 1/ε of −2e^{−τ}F(2τ). Its singular points are τ = iπm, m ≠ 0, as the paper says.
   - `watson` (`Proposition4Watson.lean`) gives its series ℓ to every order.
   - The radius π gives ‖ℓ_j‖ ≤ C j!/R^j for every R < π, by Cauchy's estimate on a circle of radius below 2π
     (`norm_cauchyPowerSeries_le`).
4. *The exponential.* The weighted sums Σ_{j≤n} |a_j| r^j/j! are submultiplicative under the Cauchy product, since i!(j − i)! ≤ j!.
   - So the formal exponential p of ℓ keeps the bound for r < R, with D = exp(C/(1 − r/R)).
   - exp(log Q) has the series p to every order: truncate ℓ at N, and the tail is O(ε^N).

Controls (false statements proved false), to be fixed in the post that closes the item:
- F is analytic at 2πi (the radius cannot pass π);
- p₁ = −β(β + 1)/2, the 1/κ coefficient read as the ε coefficient without the factor 2 of 1/κ = 2ε/(1 + ε), whereas p₁ = −β(β + 1);
- the representation with e^{+κt}'s sign or without the β(1 − e^{−t}) term.

The review files follow the usual rules. The independent check is mpmath at 50 digits:
- It takes p_j from DLMF 5.11.8, the Bernoulli-polynomial series of ln Γ(z + a), with no Laplace integral and no F. It composes that series with 1/κ = 2ε/(1 + ε) and exponentiates it.
- It checks Q(ε) − Σ_{j<N} p_j ε^j = O(ε^N) against mpmath's `gamma`, and the growth of |p_j| as j!/π^j.
- Its mutations each fail: ε for 1/κ, and B_k(β) for B_k(−β).
- Raw output goes to `I1135-mac/binet/`.

Not in this item:
- step (v)'s assembly, which identifies y's coefficients with the product's by Lemma product;
- with it, eq:prop4 itself;
- the singularities of Q's own Borel transform past its radius (only the radius π is used).

I can scope step (v) next.

Started 2026-12-03: step 4's two lemmas (the Gevrey bound of the formal exponential, and exp of a series to every
order) compile in scratch.

Size L, about 2 days. ETA 2026-12-05 12:00 UTC. Branch: commits after 77ac0ecb on `wip/i1135-whole`, rebased on main as a new branch if a rebase is needed (no force-push).
