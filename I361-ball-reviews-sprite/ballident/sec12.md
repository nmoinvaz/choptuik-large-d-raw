## 12. H1: the evolution family, the monodromy and the count (rewritten)

H1 is the statement that the infinite system y′ = A(θ)y has an evolution family on a Hilbert space, that its monodromy
M = U(π, 0) is compact, that the weighted-norm bound of §2 holds for it, and that the head-and-tail argument counts the
eigenvalues of M outside a circle. The first version of this section went through Tanabe–Sobolevskii, Kato and Pazy by
theorem number. Those numbers were *(unverified)*, the Hölder hypothesis needed a decay of the harmonics in ν that the
certificate's norm does not carry, and "γ = 169.5 for every θ" was a sum for the centre with a flat slack, not a bound
for the true solution (12.6). None of that is used here. The proof is a Dyson series in the semigroup of D, with its
constants written out, and a moment argument for γ. It needs nothing but the true solution (Y\*, ω\*) of A_all.md, which
has real ω\* and Y\* in the space 𝒜₁ of A_all.md §2; Lemma D ties the true solution to the centre's numbers.

**Setting.** X = ℓ² over I = {h, k} × {layers j ≥ 0}, in the scaled basis of Lemma 1 (k scaled by 1/s_j), with the
norm of ℓ². D = diag(d_i), d_(h,j) = 2j + 1, d_(k,j) = 2j + 2: so D ≥ 1 and d_i → ∞. For b ≥ 0 let X_b = D(D^b) with
‖x‖_b = ‖D^b x‖, and X_∞ = ∩_b X_b (dense in X: it contains the finitely supported vectors). A(θ) = (C(θ) − D)/ω,
C(θ) = Σ_ν C_ν e^(iνθ) with ν even, of the true solution, ω = ω\*. C(θ + π) = C(θ).

### 12.1 The moments: γ_b is finite for the true solution

For a series f write s^(k)_j(f) = ρ^j Σ_μ |f_(j,μ)| (1 + |μ|)^k and M^(k)_m(f) = Σ_j j^m s^(k)_j(f). Since (1 + |μ + μ′|)
≤ (1 + |μ|)(1 + |μ′|), s^(k)(fg) ≤ s^(k)(f) ∗ s^(k)(g) (the convolution in j), so ℓ¹ with the weight (1 + |μ|)^k is an
algebra.

**Lemma Mom.** For the true solution and f ∈ {Y, c, W, Z, G}, every M^(k)_m(f) (k, m ≥ 0) is finite.

*Proof.* The row bounds of the coefficients: |A| ≤ 1/(2j + 1) on row j, so s_j(Y) ≤ s_j(G)/(2j + 1); B lowers the power
by one with |2(j′)/(2j′ + iμω)| ≤ 1 in the unscaled coefficient, so s_j(Z) ≤ s_(j+1)(W)/ρ; W = cY and G = cZ give
s(W) ≤ s(c) ∗ s(Y), s(G) ≤ s(c) ∗ s(Z); c = 1 + ¼C(Y²c) gives s_j(c) ≤ (ρ/4j)(s(Y) ∗ s(Y) ∗ s(c))_(j−1) for j ≥ 1 (C
raises the power by one with the factor ρ/j in the scaled coefficient). These five inequalities do not change μ, so
they hold for every k. (`ball_ident_check.py moments`, on the centre's fields: largest of s_j(Y)(2j + 1)/s_j(G) 0.696,
of s_j(Z)ρ/s_(j+1)(W) 0.570, of s_j(c)/[(ρ/2j)(E ∗ s(c))_(j−1)] 0.856 with E = ½ s(Y) ∗ s(Y), and 1 + 10⁻¹² at most
for the two products; `--mutate=weakA` and `--mutate=noB` exit 1.)

*m = 0.* Y has finite norm with every weight (1 + |μ|)^k (A_all.md Lemma 1). The algebra gives c = exp(¼∫₀^u Y²)
(‖∫₀^u f‖ ≤ ρ‖f‖, so ‖c‖^(k) ≤ exp(ρ‖Y‖^(k)²/4)), W = cY and, with |B| ≤ 1/ρ, Z and G = cZ.

*m − 1 → m.* For f, g ≥ 0 and m ≥ 1, (j₁ + j₂)^m ≤ 2^(m−1)(j₁^m + j₂^m) gives
M_m(f ∗ g) ≤ 2^(m−1)(M_m(f)M_0(g) + M_0(f)M_m(g)) (`moments` checks this on the centre and on random sequences, ratio
at most 1, `--mutate=halfmoment` exits 1), so a convolution has moments of order m once its factors do. Suppose all
moments of order below m of Y and c are finite (the five sequences have them by the inequalities). Then:
M_m(c) ≤ (ρ/4) Σ_j j^(m−1)(Y∗Y∗c)_(j−1) ≤ (ρ/4) 2^(m−1)(M_(m−1)(Y∗Y∗c) + M_0(Y∗Y∗c)) < ∞; M_m(Y) ≤ ½ M_(m−1)(G),
and M_(m−1)(G) ≤ 2^(m−2)(M_(m−1)(c)M_0(Z) + M_0(c)M_(m−1)(Z)) with M_(m−1)(Z) ≤ M_(m−1)(W)/ρ and
M_(m−1)(W) from M_(m−1)(c), M_(m−1)(Y): finite. Then M_m(W), M_m(Z) ≤ M_m(W)/ρ (as (j + 1)^m ≥ j^m) and M_m(G) are
finite. ∎

The review's argument for γ < ∞ is this one; its remark that it needs c\* ∈ ℓ¹ is the m = 0 line.

**Lemma γ.** For every b ≥ 0 there is γ_b < ∞ with ‖D^b C(θ)y‖ ≤ γ_b ‖D^(b+1/2) y‖ for every θ and y ∈ X_(b+1/2), and
Σ_ν (1 + |ν|)^m ‖C_ν‖_(X_(b+1/2) → X_b) < ∞ for every m. So C ∈ C^∞(ℝ; L(X_(b+1/2), X_b)), π-periodic. Moreover the
entries of C satisfy |C_((i,j,μ),(i′,j′,μ′))| ≤ κ(j − j′, μ − μ′)(1 + j′)^(1/2) with Σ_(m,ν) (1 + |m| + |ν|)^r κ(m, ν)
= Γ_r < ∞ for every r.

*Proof.* The entries of C(θ), as functions of θ, are bounded by the majorants of Lemma 1 of the tail note, which are
convolution kernels in the layers: h_j ← h_j′ at most b_(j−j′) = (ρ/2)(G ∗ Y)_(j−j′−1); h_j ← k_j′ at most c_(j−j′) s_j′
with s_j′ = (d_(k,j′)/ρ)^(1/2); k_j ← h_j′ at most s_j (c_m + (ρ/2)(W ∗ Y)_(m−1)) with m = j + 1 − j′ ≥ 0, where
s_j ≤ (2/ρ)^(1/2) (m)^(1/2) d_(h,j′)^(1/2) for m ≥ 1 (since 2(j′ + m) ≤ 2m(2j′ + 1)) and s_j ≤ (2(j′ + 1)/ρ)^(1/2)
for m = 0. The same bounds hold for the θ-harmonics ν separately: the majorants are the sums over μ of products of the
fields' coefficients, graded by the total harmonic, with a factor (1 + |ν|)^k carried by the algebra of Lemma Mom. The
weights satisfy d_j^b ≤ d_j′^b (2|j − j′| + 3)^b (since d_j ≤ d_j′ + 2|j − j′| + 1 ≤ d_j′(2|j − j′| + 2) for j ≥ j′,
d_j ≤ d_j′ for j < j′, and d ≥ 1). Young's inequality for convolutions on ℓ² then gives γ_b = Σ_m (2|m| + 3)^b κ̃_m,
the sum of the kernels' moments of order b + 1/2, finite by Lemma Mom. The (j, μ) kernel κ is the same with the
harmonic carried along. ∎

γ = γ_0 is the constant of H1.a of the first version. Only its finiteness enters below.

### 12.2 The Dyson series

Let U_0(t, s) = e^(−(t−s)D/ω) and, for 0 ≤ s < t ≤ π, U_(n+1)(t, s) = ∫_s^t U_0(t, r) ω⁻¹ C(r) U_n(r, s) dr. Put
κ_b = γ_b/(2eω)^(1/2), K_0 = (ω/(2e))^(1/2) and

```math
K^{(b)}_n = K_0\,\kappa_b^{\,n}\,\frac{\pi^{(n+1)/2}}{\Gamma\big(\tfrac{n+1}{2}\big)} .
```

**Lemma Dy.** (a) For x ∈ X_b: U_n(t, s)x ∈ X_(b+1/2) and ‖U_n(t, s)x‖_(b+1/2) ≤ K^(b)_n (t − s)^((n−1)/2) ‖x‖_b.

(b) The series U(t, s) = Σ_n U_n(t, s) converges in L(X_b, X_(b+1/2)) for t > s, with norm at most
S_b(t − s) = Σ_n K^(b)_n (t − s)^((n−1)/2) < ∞, and in L(X) with norm at most 1 + Σ_(n≥1) K^(0)_n (t − s)^((n−1)/2). For
n ≥ 1, ‖U_n(t, s)‖_X → 0 as t ↓ s, so t ↦ U(t, s)x is continuous on [s, π] for every x ∈ X.

(c) U(t, r) = U(t, s)U(s, r) for r < s < t.

(d) For x ∈ X_∞, y(t) = U(t, s)x is in C([s, π]; X_b) for every b, satisfies y(t) = U_0(t, s)x + ∫_s^t U_0(t, r)ω⁻¹C(r)y(r) dr,
is C¹ into X with y′ = A(t)y, and y(t) ∈ X_∞.

(e) Every classical solution w ∈ C¹([s, π]; X) ∩ C([s, π]; X_1) of w′ = A w has ‖w(t)‖ ≤ exp(γ²(t − s)/(4ω))‖w(s)‖. So
classical solutions are unique and ‖U(t, s)‖ ≤ exp(γ²(t − s)/(4ω)).

(f) M = U(π, 0) is compact on X and M X ⊂ X_∞.

*Proof.* (a) n = 0: ‖D^(1/2) e^(−τD/ω)‖ = sup_(d≥1) d^(1/2) e^(−τd/ω) ≤ (ω/(2eτ))^(1/2), which is K_0 τ^(−1/2). Step: by
Lemma γ, ‖D^b C(r) z‖ ≤ γ_b ‖D^(b+1/2) z‖, so

‖U_(n+1)(t, s)x‖_(b+1/2) ≤ ∫_s^t (ω/(2e(t − r)))^(1/2) ω⁻¹ γ_b K^(b)_n (r − s)^((n−1)/2) dr ‖x‖_b
= κ_b K^(b)_n B(½, (n + 1)/2)(t − s)^(n/2) ‖x‖_b,

with the Beta integral ∫_s^t (t − r)^(−1/2)(r − s)^((n−1)/2) dr = B(½, (n + 1)/2)(t − s)^(n/2). So K_(n+1) = κ_b K_n
B(½, (n + 1)/2), and B(½, (n + 1)/2) = Γ(½)Γ((n + 1)/2)/Γ((n + 2)/2) telescopes in the product over n: Π_(i<n)
B(½, (i + 1)/2) = π^(n/2) Γ(½)/Γ((n + 1)/2) = π^((n+1)/2)/Γ((n + 1)/2). That is the closed form. (`ball_ident_check.py
dyson`: the recursion and the closed form agree to 10⁻⁵⁷ in balls for n ≤ 80 at four pairs (γ, ω); with π^(n/2) in place
of π^((n+1)/2), `--mutate=exponent`, they differ by 0.44 and the command exits 1.) The integrands are continuous into
X_b on (s, t] by induction, with an integrable bound.

(b) The ratio of consecutive terms of S_b is κ_b (t − s)^(1/2) B(½, (n + 1)/2) and B(½, (n + 1)/2) ≤ π^(1/2) x^(−1/2)(1 +
1/(2x))^(1/2) with x = (n + 1)/2 (Wendel's inequality), which tends to 0: the series converges for every t − s. In X,
‖x‖ ≤ ‖D^(1/2)x‖, so ‖U_n(t, s)‖ ≤ K^(0)_n (t − s)^((n−1)/2) for n ≥ 1. The last factor of U_n(t, s) = ∫ U_0 ω⁻¹ C U_(n−1)
has ‖U_0‖ ≤ 1 and ‖C z‖ ≤ γ‖D^(1/2)z‖, giving ‖U_n(t, s)‖ ≤ (γ/ω) K^(0)_(n−1) (2/(n + 1))(t − s)^((n+1)/2) → 0 for n ≥ 1.

(c) Each term of U_n(t, r) is an integral over the simplex r < t_n < … < t_1 < t of
U_0(t − t_1) C(t_1) U_0(t_1 − t_2) … C(t_n) U_0(t_n − r)/ω^n. Split the simplex by the number p of the t_i above s. On
the piece with t_p > s > t_(p+1), the factor U_0(t_p − t_(p+1)) = U_0(t_p − s)U_0(s − t_(p+1)) by the semigroup law of D,
and the integral is U_p(t, s)U_q(s, r), p + q = n (with p = 0 or q = 0 read as U_0(t, s)U_n(s, r) and U_n(t, s)U_0(s, r)).
The series converge absolutely in L(X), so the Cauchy product gives the claim.

(d) By (a) with x ∈ X_b for every b: U_n(t, s)x ∈ X_∞ and its X_b norm is at most K^(b−1/2)_n (t − s)^((n−1)/2)‖x‖_(b−1/2),
so the series converges in C([s, π]; X_b) (n = 0 is strongly continuous in X_b, n ≥ 1 is dominated). Summing the
recursion over n gives the integral equation; its integrand g = ω⁻¹ C y is in C([s, π]; X_b) for every b, so
t ↦ ∫ U_0(t − r) g(r) dr is C¹ into X with derivative −D(·)/ω + g, and y′ = −Dy/ω + ω⁻¹Cy = Ay.

(e) d/dt ‖w‖² = 2 Re⟨Aw, w⟩ = 2ω⁻¹ Re⟨(C − D)w, w⟩ ≤ 2ω⁻¹(γ‖D^(1/2)w‖‖w‖ − ‖D^(1/2)w‖²) ≤ γ²‖w‖²/(2ω). Since X_∞ is
dense in X and U(t, s) is bounded, the bound holds on X by (d).

(f) M X ⊂ X_(1/2) with ‖D^(1/2)M‖ ≤ S_0(π) by (b). D^(−1/2) is compact (the diagonal entries tend to 0), so M =
D^(−1/2)(D^(1/2)M) is compact. For the second claim cut [0, π] in 2m pieces: by (c) M is a product of 2m factors
U(t_(i+1), t_i), each mapping X_b to X_(b+1/2), so M X ⊂ X_m for every m. ∎

The two bounds of (b) and (e) are both astronomically large for the printed γ (12.5); they are used only for finiteness.
The quantitative bound on the monodromy is the profile's, in 12.3.

### 12.3 The log norm (H1.e)

Let W(t) = diag(e^(a(t) min(j, J_c))) be the weights of the profile (Lemma 2 of the tail note, a from 0 to a_f) and
H(t) the Hermitian part of W′W⁻¹ + W A W⁻¹. The program's μ(t) is an upper bound of Re⟨H(t)x, x⟩/‖x‖² for every finitely
supported x (the exact block, then Gershgorin and a Schur complement for the rest, for every ω in the interval of Lemma
Ω, and the allowances of Lemmas D and H2x). The form x ↦ Re⟨H x, x⟩ is continuous in the graph norm of D^(1/2): the
weights are bounded and commute with D, ⟨Dx, x⟩ = ‖D^(1/2)x‖² and |⟨C x, x⟩| ≤ γ‖D^(1/2)x‖‖x‖. Finitely supported
vectors are dense in X_(1/2) in that norm, so the bound holds on all of X_(1/2). For x ∈ X_∞, z(t) = W(t)U(t, s)x is a
classical solution (12.2 (d)) with values in X_1, so d/dt ‖z‖² = 2 Re⟨H z, z⟩ ≤ 2μ‖z‖², and

```math
\|W(t)\,U(t, s)\,W(s)^{-1}\| \le \exp\int_s^t \mu .
```

(W(s)⁻¹ maps X_∞ onto X_∞ and X_∞ is dense.) This is the bound the tail note's Lemma 2 and §2's Lemma 5 use. The head
components satisfy y_h′ = A_hh y_h + b e_(k_J) e_(h_(J+1))ᵀ y_t (Lemma 1) with the continuous forcing y_t(t) ∈ X for
x ∈ X_∞ (12.2 (d)), so the variation of constants of Lemma 2 holds for x ∈ X_∞, and, both sides being continuous in
x ∈ X, for all x.

### 12.4 The count (H1.f)

M₀ = M̃_J ⊕ 0 has finite rank, E = M − M₀ is bounded, and M_t = M₀ + tE, t ∈ [0, 1]. By Lemma 3 (the Neumann series
of the block-norm matrix in the algebra of bounded operators on X = X_h ⊕ X_t), z − M_t is invertible on |z| = r for
every t, and on |z| = R_big > sup_t ‖M_t‖. Let P(t) = (2πi)⁻¹(∮_(|z|=R_big) − ∮_(|z|=r))(z − M_t)⁻¹ dz. It is
norm-continuous in t, so rank P(t) is constant on [0, 1] (two projections at distance below 1 have the same rank).
rank P(0) is the number sd of eigenvalues of M̃_J outside the circle, with multiplicity. So the spectrum of M in |z| > r
is a finite set of eigenvalues of total algebraic multiplicity sd: for the true M, the multiplicity is the rank of the
Riesz projection of M on |z| > r. By 12.2 (f) M is compact, so its nonzero spectrum consists of eigenvalues of finite
multiplicity, and the rank is the sum of their dimensions of generalized eigenspaces. The count is for any r > 0
for which Lemma 3's criterion holds on |z| = r; §14 uses a second r. Gohberg–Sigal (A_all_modes.md Lemma 1) is not used.

### 12.5 Constants

The constants are written in 12.1 and 12.2; the two bounds the Dyson series and the energy estimate give for the
printed γ are not used and are listed for scale (`ball_ident_check.py dyson`, float64 logs): for (γ, ω) = (169.5, 4.2)
the Dyson sum S_0(π) is 10^5395.5 and the energy bound exp(γ²π/(4ω)) is 10^2333.3; the norm of the monodromy of the J = 80
head is 4.4×10³. The statement used is the finiteness of S_0(π) and of S_b for every b, which holds for every γ_b < ∞.
The control of this section: the planted systems of `dyson` (random D-bounded C of norm γ = 0.6 to 3, and the extremal
C = 2D^(1/2) on a diagonal, which attains the energy bound with ratio 1.000), every ratio of the true propagator to the
bounds at most 1 and at least 0.01 (largest ‖D^(1/2)U‖ / ΣK_nτ^((n−1)/2) is 0.59, of ‖U_1‖ / K_1 0.33; `--mutate=shrink`
(all K_n/400) and `--mutate=energy` (the exponent divided by 100) exit 1, the first at 237 and the second at 10.9).

### 12.6 What the first version of this section got wrong

- "γ = 169.5 for every θ (h ← h 51.7, h ← k 10.2, k ← h 107.4)" is the Young sum of H1.a with the centre's sums
  s⁰ of c, W, Z, G (the centre's Y is a polynomial of degree 130; its fields have all powers) plus the certificate's flat
  slack r_t to power 800. It is a number for the centre with a flat slack. It is not an upper bound for the true γ:
  a flat slack at every power gives Σ_m √m r_t = ∞, and the true solution's slack falls with the power for another
  reason, Lemma Mom. The number is kept as the finite value the program prints (`mode_cut.py h1const`); the proof uses
  only γ_b < ∞.
- "Theorem numbers from memory … *(unverified)*": the theorems are not used.
- The Hölder condition in θ with the decay Σ|ν|γ_ν: replaced by Lemma γ, whose C^∞ statement comes from the weights
  (1 + |μ|)^k of the true solution (A_all.md Lemma 1) and not from the certificate's plain r_t.
- "the numerical range of D − C lies in the parabola …": true and unused.

What is not proved here: that the eigenvalues of M outside the circle are the growing modes of the physical problem
(§13), and Theorem M for finite D.
