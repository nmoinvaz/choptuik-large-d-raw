## 14. The second circle: where the two multipliers that are not exact modes lie

The count of §9 to §12 says: five multipliers of M with |ν| > r₁ = e^(−0.1π/ω) = 0.927928, that is Re λ > −0.1. Three
are exact: ν = −1, −e^(π/ω) = −2.1128 and −e^(2π/ω) = −4.4639 (λ = 0, 1, 2, §13.4). The count alone does not say where
the other two lie: two real multipliers with 0.928 < |ν| ≤ 1 would give the same five. One more application of (★★) at a
radius r₂ between 1 and 2.1128 closes this. The radius is r₂ = e^(0.5π/ω) = 1.453545 (Re λ = 0.5; ω = 4.19993), at
distance 0.4535 from the exact multiplier −1 and 0.6593 from −2.1128.

### 14.1 Every place where r enters

(★★) and its lemmas are stated for a general radius r. Going through §2 to §12 and the code (`mode_cut_ball.py`, the
class `BallResolvent`, `assemble`), r enters in the following places and nowhere else.

| where | what r does | at r₂ |
|---|---|---|
| Lemma 3, a₂₁ = ε_th/r, a₂₂ = ε_tt/r | the tail block of z − M₀ is z·1, its inverse has norm 1/r on \|z\| = r | both fall by r₁/r₂ = 0.638; a₂₂ < 1 is easier; ε_th = F(π) does not depend on r |
| Lemma 3, the continuation z − M₀ − tE for t ∈ [0, 1] | uses only the block norms on \|z\| = r | none |
| Lemma 4, the Schur order | the eigenvalues with \|w\| > r go to T₁₁: sd changes | 4 instead of 5: the exact multiplier −1 (\|ν\| = 1 < r₂) goes to T₂₂ |
| Lemma 4, \|R₁₁ y\| ≤ Σ \|v_i\|\|(V⁻¹y)_i\|/(\|w_i\| − r) | the distance of the poles to the circle | nearest pole 2.1128: distance 0.6593 (at r₁: 1.0 at distance 0.0721) |
| Lemma 4, T₂₂ Neumann series, θ = \|T₂₂^(K₀)\| r^(−K₀) < ½ | the rate r⁻¹ρ(T₂₂) | ρ(T₂₂) = 1 now (it was 0.4343): 1/r₂ = 0.688 against 0.462; K₀ grows (the float64 pilot: 36 → 50), the program stops at K₀max = 400 |
| Lemma 4, \|R22\| and \|X R22\|, the column bounds cb of R Ψ(s) | sums of z^(−(k+1)) T₂₂^k | smaller: \|R\| 6.5×10¹⁰ against 1.46×10¹² (float64 pilot) |
| Lemmas 5, 6, a₁, a_Δ, a_dat, a_Ω, a_num | linear in cb, or in \|R\| (a_num = \|R\| ε_num) | fall with \|R\| |
| η, the rows ρ̃, the profile μ, F, I₀J, Lemmas D, Ω, H2x, E, TRUNC | none: they bound the system, not the resolvent | the same numbers |
| H1.f (12.4) | the contour \|z\| = r and the big circle | any r < R_big with Lemma 3 true on \|z\| = r |

So the proof of (★★) at r₂ is the same proof; Lemma 3 needs the criterion on the circle of r₂, and the program's
`BallResolvent` takes r as an argument and computes sd, K₀, θ and the distances itself. Two things are not assumed
anywhere: that sd is the same (it is read from the Schur form), and that K₀ stays below 400 (the program raises an error
when it does not close). Neither limit is a restriction of the lemmas.

### 14.2 What the run is

`mode_cut_ball.py run … --circle=0.5 --want=4` (t5's branch wip/i361-ball-close, b3f89ff5b) on the stored steps of the
J = 80, N = 101 run: the steps and M do not depend on r; the Schur form, `BallResolvent`, the column bounds and the assembly
are made again with r₂. *Reviewed here:* the table of 14.1, not the program's `--circle` option (b3f89ff5b is not in this
repository; the controls of that option at r₂, for example `plant` with the multiplier moved across r₂, are not reviewed).

| quantity | r₁ (ball run, `go2.log`) | r₂ (ball run) | r₂ (float64 forecast) |
|---|---|---|---|
| multipliers outside | 5: 5.2114, 5.2114, 4.4639, 2.1128, 1.0 | TODO(t5) | 4: 5.2114, 5.2114, 4.4639, 2.1128 |
| \|R\| | 1.457×10¹² | TODO(t5) | 6.505×10¹⁰ |
| K₀ and θ | 36, 0.301 | TODO(t5) | 50, 0.365 |
| a₁ | 1.696×10⁻³ | TODO(t5) | 7.836×10⁻⁴ |
| a_Δ | 1.462×10⁻⁴ | TODO(t5) | 4.134×10⁻⁶ |
| a_dat | 1.303×10⁻³ | TODO(t5) | 5.136×10⁻⁵ |
| a_Ω | 5.712×10⁻⁶ | TODO(t5) | 2.389×10⁻⁷ |
| a_num | 1.434×10⁻⁷ | TODO(t5) | (not in float64) |
| ε_th | 9.294×10⁻⁴ | TODO(t5) | 9.335×10⁻⁴ |
| left side of (★★) | 3.154×10⁻³ | TODO(t5) | 8.399×10⁻⁴ |

The float64 forecast (`ball_ident_check.py circle_run`, J = 80, N = 101, K = 400, the reviewer's flat cache
`flat.npz`: the certificate's flat r_t at every power, the weight of §10.4 dropped; float64 *numerical evidence*, not a
bound) at r₁ gives the author's flat row, left side 2.463×10⁻³ with 5 outside (the same as in §9), and at r₂ 8.399×10⁻⁴
with 4 outside: −65.9% of the left side. The float64 resolvent at r₂ (`circle_pilot`, heads J = 56, N = 61 and J = 80,
N = 101, Magnus K = 200 and 256) gives sd = 4, K₀ = 50 and |R| = 6.5×10¹⁰ for both heads.

### 14.3 The conclusion from the two counts

Let m(λ) be the algebraic multiplicity of ν(λ) = −e^(λπ/ω) as an eigenvalue of M, for λ in the strip −ω < Im λ ≤ ω; by
Lemma I it is the multiplicity of the mode at λ. Suppose (★★) closes at r₁ with count 5 (§9, t5's run) and at r₂ with
count 4 (§14.2, TODO(t5)). Then, with H1 (§12) for the true M:

1. M has exactly 5 eigenvalues, with multiplicity, in |ν| > r₁ and exactly 4 in |ν| > r₂. So exactly one, with
   multiplicity, in r₁ < |ν| ≤ r₂, that is in −0.1 < Re λ ≤ 0.5.
2. The exact multiplier ν = −1 (λ = 0, §13.4) lies in r₁ < |ν| ≤ r₂ and has multiplicity m(0) ≥ 1. So m(0) = 1, and
   there is no other mode with −0.1 < Re λ ≤ 0.5, in particular none with 0 < Re λ ≤ 0.5 and none with −0.1 < Re λ < 0.
3. The four multipliers in |ν| > r₂ have Re λ > 0.5. They include the exact modes λ = 1 and λ = 2, so m(1) + m(2) +
   m(others) = 4 with m(1), m(2) ≥ 1: the others number 4 − m(1) − m(2) ≤ 2, with multiplicity, all with Re λ > 0.5.
   The float64 spectrum has the pair 2.2070 ± 1.1874 i (A_all_modes_second.md §4); the count does not need it.
4. So the growing modes (Re λ > 0) are exactly the modes with Re λ > 0.5, and counted with multiplicity there are
   **four**: one at λ = 1 (at least), one at λ = 2 (at least), and the rest.
5. The two shifts, λ = 0 and λ = 1, change only the coordinates (A_all_modes_second.md §2: the shift of θ is the
   rescaling of the coordinates, the shift of t translates the origin of time). λ = 0 is not growing (Re λ = 0, simple by
   item 2). Their root spaces' eigenvectors are one-dimensional each. Removing the eigenvector of λ = 1 from the
   four leaves **three growing modes**, with multiplicity: λ = 2 and two more. If m(1) = m(2) = 1, which the count does
   not decide and the float64 spectrum says, the three are λ = 2 and the two others.

What the count does not decide is the individual multiplicities m(1), m(2). The statement "exactly three growing modes
besides the two shifts" is the count of the quotient: 4 − 1 = 3, which does not depend on them. What is not covered:
Theorem M carries it to finite D; completeness is not claimed (§13.4).

### 14.4 If the run at r₂ fails

If (★★) fails at r₂ (left side ≥ 1) the count of 5 still stands and the word "growing" does not apply to the two
multipliers: the possible places are Re λ ∈ (−0.1, 0] (none, if the two were real with |ν| ≤ 1). If sd ≠ 4 at r₂, the
float64 spectrum is contradicted, and the run is reported before anything is concluded.
