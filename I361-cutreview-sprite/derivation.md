# Blind derivation of the group bound for cut tails (#361, Part 1)

Written before opening `proof/lemmaZ_cut_group.md` and `route3_cut_group.py`. Sources used: `notes/P6_route3.md` 10.10,
10.17 to 10.20 (not the link in 10.19's correction) and `proof/lemmaZ_review.md`.

## Setting

Orders m_i ≥ 101 (i = 1..n, n ≥ 2), Σm_i ≤ ν, ν ≥ 203, L < L0(ν). Write A = κ₀ν², K = κ₀e^γ, ε = 10^{-9.65},
slot_m(l) = u(Km²)^l/l!, target T(L) = uⁿ(Kν²)^L/L!. Kernel (10.10.4 and 10.20): a^1_l = (l+α)(l+β)/(l+1), α = ½+iω/2, β =
1+iω/2, so r_l² = ((l+½)²+q)((l+1)²+q)/(l+1)², q = ω²/4. Facts about r that I use, each elementary:
- F1: r_l ≥ l+½ (r_l² − (l+½)² = 2q − q/x + q(¼+q)/x², x = l+1, positive).
- F2: r_l ≤ l+1 for l ≥ 8.
- F3: r_l increases for l ≥ 1, so ln t is convex there and t_a t_b ≤ t_{a+b} for a ≥ 4.
- F4: (l+1)r_l ≤ κ₀ν² for L0(m) ≤ l < L0(ν) (the note's own claim, 10.19.1; true from (cν+1)² ≤ κ₀ν², ν ≥ 333, and
  by a finite check below).
From G, nothing but the first value: f_m(L0(m)) = U_m t_{L0}e^{γL0}/(Cq^{m/2}w_m) ≤ ε·slot_m(L0(m)). Everything later
in a cut tail follows from the recursion f(l+1) = r_l e^γ f(l).

## Step 0: the expansion

A term of the group has a cut set S (l_i ≥ L0(m_i)) and an uncut set T. S = ∅ is bounded by the multinomial identity:
Σ_{Σl=L}Πslot_{m_i}(l_i) = uⁿ(KΣm_i²)^L/L!. So the all-uncut part is at most T(L)·s^L with s = Σm_i²/ν². Since m_i ≥ 101
and Σm_i ≤ ν, s ≤ 1 − (202ν − 20402)/ν² < 1. For L < 183 = L0(101) no tail can be cut and the claim is done (s^L ≤ 1).
So the whole claim is: **for every nonempty S the cut contributions add to at most T(L)(1 − s^L)** for 183 ≤ L < L0(ν).
The right side is at least 1 − exp(−183·202(ν−101)/ν²) ≥ 0.036 for every ν (the minimum at ν → ∞ is about 3.7×10⁴/ν,
so it is not bounded away from 0 and the cut part must carry a factor that is small in ν; it does, see Step 2).

## Step 1: one cut tail, order m, the rest uncut with total order M ≤ ν − m (so b = M²/ν² ≤ (1−m/ν)²)

Let j = L − l be the index left to the uncut group (bounded by slot_M(j), by the identity). Then
term(l) = f_m(l)·slot_M(L−l), and stepping l → l−1:

  term(l−1)/term(l) = κ₀M² / ((L−l+1)·r_{l−1})   (e^γ cancels against K),

which by F1 is at most κ₀M²/((L−l+1)(l−½)). Since (L−l+1)(l−½) ≤ L²/4 + O(L), the ratio is ≥ 1 for all l when L ≤
2√κ₀M (regime A, M ≳ 0.55L). Then term(l) is largest at l = L0(m) and

  Σ_l term(l) ≤ (L−L0+1)·ε·slot_m(L0)·slot_M(L−L0) = ε(L−L0+1)·u²(K)^L/L!·C(L,L0)(m²)^{L0}(M²)^{L−L0},

so the ratio to T(L) is at most ε(L+1)·P with P = C(L,L0)(m/ν)^{2L0}(M/ν)^{2(L−L0)} ≤ 1 (multinomial, m² + M² ≤ ν²) and in
fact P ≤ (eLm²/(L0ν²))^{L0} → very small when m ≪ ν. This gives ε(L+1)P ≤ 1−s^L when ε(L+1) is below the right side;
at ν = 203 (m = 101, M = 102) P ≈ 10⁻¹¹⁰, so the step has about 10⁹⁸ of room. **Needs from G: one value, at L0.
Needs from r: F1 only.** I did not use F3 or F4 here.

Regime B (M < L/(2√κ₀)): the ratio is below 1 for l between two roots l_± of (L−l+1)(l−½) = κ₀M², so there are two
candidate maxima: l = L0 (the vertex above, same bound) and l ≈ l₊ = L − κ₀M²/L (cut index near L, a small uncut
remainder j₊ ≈ κ₀M²/L ≤ M/2). The second is the term ψ(l₊)·C(L,j₊)b^{j₊} with ψ(l) = f_m(l)l!/(u(Kν²)^l). By F4 each
step up in l multiplies ψ by r_l(l+1)/(κ₀ν²) ≤ 1, so ψ decreases from ψ(L0) = ε(m/ν)^{2L0}. Summing j ≤ L/2 by the term
ratio κ₀M²/(j(l−½)) ≤ 2κ₀M²/(j(L−1)) gives a factor exp(2κ₀M²/(L−1)) ≤ e^{2κ₀M²/L}. That is large when M²/L is
large, so regime B needs ψ(l) to be taken at its actual size, not at ψ(L0). In Stirling form (λ = l/ν, ℓ = L/ν, μ = m/ν,
β = M/ν, φ(y) = y ln(y/√κ₀) − y) the exponent per ν is

  E(λ, ℓ) = 2φ(λ) + 2√κ₀μ + [ℓ ln ℓ − λ ln λ − (ℓ−λ) ln(ℓ−λ)] + (ℓ−λ) ln β²  (+ O(ln ν / ν), and ε/ν terms),

where 2φ(λ) + 2√κ₀μ is ψ's log with F2 and F4 applied from L0 = √κ₀m. I scanned E on μ ∈ [0.005, 0.5] (100 values), λ, ℓ on 150-point grids over √κ₀μ ≤ λ ≤ ℓ ≤ √κ₀, and β ∈ {1−μ,
(1−μ)/2, (1−μ)/10}: the largest value is −0.054 (μ = 0.005, λ = 0.0091, ℓ = 0.905). As μ → 0 the largest value tends to
0 (like μ ln(1/μ)), so for fixed m the product νE ~ −m ln(ν/m) is what keeps it negative, and the Stirling form is not
uniform there. Boundary values: λ = ℓ gives 2√κ₀μ ln μ + 2(φ(ℓ) − φ(√κ₀μ)) < 0; λ = √κ₀μ is the entropy bound
e^{−cνH(μ)}. **This is where my proof stops:** I did not turn the
grid into a proof (the domain is three-dimensional, the O(ln ν) corrections need ν ≥ 203 explicitly, and Stirling must be
replaced by enclosures near the corners λ = ℓ and μ → 0). The author's "maximum over λ", "Lemma E in ranges of y" are
this step.

## Step 2: |S| = k ≥ 2

All cut tails together (index Λ = Σ_S l_i, uncut remainder in T). By F3, ln f_i is convex in l_i, so Π_S f_i(l_i) is log-convex
on the integer simplex {l_i ≥ L0(m_i), Σ = Λ} and is largest at a vertex: all tails but one (the carrier j) at exactly
L0(m_i), the carrier at Λ − Σ_{i≠j}L0(m_i). The sum over the simplex is at most (number of points) × (vertex value), the
number being at most C(Λ + k, k − 1). At a vertex the k−1 tails at L0 each cost a factor ε (G) and are slots at a fixed
index, so the vertex is a term of a multinomial expansion of (K(Σ_S m_i² + M²))^L times ε^{k−1}·ε·(carrier excess
Θ(l_j)), which is Step 1's quantity with m replaced by the carrier's order and M by (Σ_{i≠j}m_i with its uncut partners).
So the proof reduces to Step 1 plus the count. **Stops:** the count C(Λ+k,k−1) is polynomial of degree k − 1 ≤ ν/101 in
Λ; for large k I do not have a uniform bound. ε^k = 10^{−9.65k} does not beat Λ^{k−1} for k ≳ 20 and Λ ≈ 1.8ν unless
the (m_i/ν)^{2L0(m_i)} factors are used, which they are: each of the k−1 tails at its L0 carries (m_i/ν)^{2L0(m_i)} ≤
(1/2)^{366}. I believe this closes for every k (each extra tail has a factor ≤ 2^{-366} against a factor ≤ 1.81ν), but I
did not write it with constants.

## What the claim needs from G and from r

| input | what is used |
|---|---|
| G at L0(m) | only f_m(L0) ≤ ε·slot_m(L0), with ε(L+1) ≤ 1 − s^L. My step has room; my own scan finds the group bound true for a gate up to about 10⁸⁸ at ν = 203 (see Part 2), so the exponent −9.65 is far from what the group claim needs |
| F1 r_l ≥ l+½ | term ratio ≥ 1 in regime A (the vertex is the maximum) |
| F2 r_l ≤ l+1 | the growth of a cut tail past L0 is at most l!/L0! (used in the Stirling form) |
| F3 r increasing | log-convex tails: vertex of a simplex; t_a t_b ≤ t_{a+b} |
| F4 (l+1)r_l ≤ κ₀ν² | ψ decreasing in l on [L0(m), L0(ν)); without it the cut tail is not below the order-ν slot and 2^L comes back |
| Σm_i ≤ ν, m_i ≥ 101 | s^L < 1 for the uncut part and the multinomial P ≤ 1 |

## What my proof does not cover

(1) Regime B for every (μ, ℓ) and every ν ≥ 203 (a grid, not a proof). (2) The count for k ≥ 2 (Step 2). (3) F4 for
ν < 333 (a finite check, which my code in Part 2 does). (4) e^{γl}: it enters both K and the cut tail with the same γ,
so it cancels in every term ratio of Step 1. Dropping it from the slots but not from the tails multiplies the cut part by
e^{γ(l−L0)} at most e^{γ·1.81ν} = e^{3.62ν/(νω+1)} < e^{0.95}: I predict this control does **not** fail.
