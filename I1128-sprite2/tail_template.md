## 5. The check on the stored states

`python3 solver/lit_gaps_dss/slaving_bound.py ~/states/release_ls_h*_D*.npz --rows=1` reads the nine form-S states (D 250,
300, 519, 1000, 2000, 4000, 8000, 20000, 32000; M 32 up to D 519 and M 48 above; nodes x = 0.3, 0.4, 0.5, 0.6 and
0.7 to 0.707; eight-part numbers summed in float64; ω = 2π/Δ). For each node and the horizon it builds L by the state's
own folded collocation (`hp/form_s.py`'s `dmat_even`, in float64), so 54 solves in all. The state files are those named
in #1128; their raw-data folder is not recorded here. The run took about 13 minutes on one process and its log is
`@@LOG@@`. Every number below is from that log. All checks pass (exit 0); L is well conditioned
(σ_max/σ_min of the matrix ≤ @@COND@@ at every node), so a plain float64 inverse and SVD are used.

**Size of q and of B − 1.** (n − 1) q_max rises slowly from @@Q250@@ at D 250 to @@Q32k@@ at D 32000, so q = O(1/n) on this
family, and (n − 1)² max|B − 1| follows it. The lemma's hypothesis q_min > −(n − 1) holds with a margin of at least
@@MARGIN@@ at every node (q_min is the worst over the nodes and the horizon). From D 2000 up q ≥ 0 at every node.

@@A@@

**L².** Each measured value lies in [1/rms μ, 1/m₀] (scaled by n − 1), as Lemma 1(1) says. The gap to 1 is the mean of q
over n − 1.

@@L@@

**Weighted ℓ¹ (Lemma 3).** The measured norm of the grid matrix on the weighted coefficient space, and the bound
1/(μ̄ − ‖q̃‖_σ), both times n − 1. They agree to the digits shown because q̃ is small. σ = 0.5 is not shown: the
weighted norm of a float64 matrix carries rounding noise of order e^{σM} ε, which at M = 48 and σ = 0.5 is above the
bound's own distance from 1/(n − 1), and the script refuses the comparison there (it fails on `noise > 1e-6 bound`).

@@W@@

**Sup norm and B, continuous operator.** The slaved B is solved again from q's trigonometric interpolant by integrating
ωu′ = μu + q backward in θ (scipy Radau, rtol 10⁻¹²). max B is then (n − 1)‖L⁻¹‖_{∞→∞} by Lemma 1(2), and a random
f with max|f| = 1 never gives a larger max|L⁻¹f| (one f per solve, same tolerance as the bound). The last column of the
table is the difference of this B from the collocation B.

@@S@@

The **collocation matrix's own ∞-norm** is the third table's "collocation" column: **1.72/(n − 1) at D 250, 1.40 at D 519,
1.19 at D 2000, 1.02 at D 20000, 1.01 at D 32000.** Lemma 1(2) does not hold for the matrix: the kernel of L⁻¹ has width
ω/(n − 1), which the grid's spacing 2π/N overtakes as D grows, and the grid operator then smooths over a few points. No
estimate in the sup norm of the collocation matrix can use 1/(n − 1). The L² and ℓ¹_σ estimates do, and they hold on the matrix.

**Strip (Lemma 2), σ = 0.25.** The slaved equation is integrated along Im θ = 0.25 with the continued q (complex
Radau, split into real and imaginary parts), and the maximum of |u| is compared with sup|q|/m_σ, with m_σ from the
minimum of Re q over the lines Im θ = 0 and 0.25. The second column is (n − 1)/m_σ: the strip costs a factor of
at most @@STRIPM@@ in the constant at σ = 0.25.

@@T@@

**First and second derivatives (Lemma 4).** The L² norm of each Jacobian block L⁻¹ diag(B w) against ‖B w‖_∞/m₀ (a
bound that uses the measured grid B, not the a priori one), worst over the six solves per D; and for four random
directions per solve, the second derivative from the closed form against its bound λ‖B‖_∞[‖δ₁δ₂q‖ + λ(‖δ₁q‖_∞‖δ₂q‖ + ‖δ₂q‖_∞‖δ₁q‖)]
(ratio), and against central differences of the slaving solve (agreement 2×10⁻⁸ to 1.2×10⁻⁶, the differences' own error).
The bounds are not slack, because B − 1 is tiny. The last column is the c equation's derivative
(n − 1)‖diag(1/B²) L⁻¹ diag(B w_m)‖₂, which stays O(1) in n as section 3 says.

@@F@@

**The centre.** q₂ is the coefficient of x² from the formula of section 2, with p₁ the state's first M numbers
(odd on the half period) and p₁′ = ω∂_θp₁ from the full-grid spectral derivative. At the first node (x = 0.3) the
state's own q_max is within 0.7% of x² q₂,max at D 250 and 0.1% from D 1000: the series is the right size at 0.3. q₂
dips below zero at D ≤ 1000, by no more than the bound.

@@C@@

**The c equation (an independent state check).** x c_x/c = −(n − 1)(B − 1)/B, with B slaved and c(1) = 1. The check
integrates the Lagrange interpolant of the right side through the five nodes and the horizon from each node to x = 1
and compares with −ln c at the node, per θ. It uses the state's own p, m, c and ties q's sign of the c term to the
data, which the symbolic check does not. The bar is 10⁻⁵ of max|ln c|, fixed after D 250's first run (7×10⁻⁷) and before
the controls (3×10⁻² for the swapped q).

@@N@@

**Planted cases.** (1) q ≡ 0.37 at n − 1 = 247, ω = 3.7, M = 32: L is diagonal in Fourier, so (n − 1)‖L⁻¹‖₂ and the ℓ¹
norm are exactly (n − 1)/(n − 1 + q) and B is the constant (n − 1)/(n − 1 + q): the script reproduces them to 10⁻¹³
(L²) and 10⁻⁹ (ℓ¹ at σ = 0.25, rounding of the weights). (2) q = 0.2 + 0.9 cos 2θ: B from the Green formula
by `scipy.integrate.quad` agrees with the collocation B to 2×10⁻¹⁴, and max B/(n − 1)·(n − 1) = 1.00283875777 ≤ 1.00284206253,
the bound.

**Controls.** Each makes the script exit 1 (`--fast=1` skips the continuous solves).

| `--mutate=` | what it breaks | exit | checks that fire |
|---|---|---|---|
| `flux` | q's (x − c) and (x + c) swapped | 1 | `derive` (symbolic), `cnode` (0.033 of \|ln c\| at D 250, 0.008 at D 1000), and the second-derivative formula against differences |
| `nm1` | 1 in place of n − 1 | 1 | `cnode` (0.55). The bounds still hold, since they use the same n − 1 throughout |
| `bound` | the bounds use μ_max in place of μ_min | 1 | the L² interval, 12 checks |
| `planted` | the planted answers moved by 10⁻⁶ | 1 | planted constant and cosine, 4 checks |

The third `flux` check is partly an artifact: the mutant swaps q only in the slaving solve and not in the closed-form
derivatives. `derive` and `cnode` are the independent catches.

**The forecast, written before the first run** (`~/out1128/forecast.md`). I had printed q's range at every D, including
8000 and 32000, before writing it, so the forecast was blind in the norms only.

| item | forecast | result |
|---|---|---|
| (n − 1)‖L⁻¹‖₂ at D 8000, 32000 | 1 − value ≤ 10⁻⁷ and ≤ 10⁻⁸; none above 1 + 10⁻¹² | @@F1@@ |
| measured/bound at D 8000, 32000 in [1 − 10⁻⁶, 1] | yes | @@F2@@ |
| q_min/(n − 1) below 10⁻⁸ in size at every node and D | yes | @@F3@@ |
| ℓ¹ bound holds up to the grid's limit | yes | holds at σ ≤ 0.25 and wherever ‖q̃‖_σ < μ̄ (0.5 at least); the *measurement* is float64-noise-limited at σ = 0.5, which I did not foresee |
| run time under 30 s | yes | about 13 minutes, because the continuous solves were added after the forecast |

## 6. What this gives for a certificate, and what it does not

**Gives.** Form S has no a-equation, so the metric sector enters the Newton system only through the map
S : (p, m, c, ω) ↦ B at each x. Lemma 4 bounds its derivative and second derivative with explicit constants:

- ‖∂B‖ ≤ (n − 1)W₁/m₀² = O(n^{−3/2}) in the stored variables and O(n⁻²) in √n p, √n m, which the table above reaches
  (the ‖∂B/∂p‖₂ column is 9×10⁻⁴ at D 250 and 6×10⁻⁷ at D 32000);
- the c equation x c_x = −(n − 1)c(B − 1)/B loses its factor n − 1 in the derivative (the last column of that table);
- one hypothesis, q_min > −(n − 1), checkable by interval arithmetic at one D, and a ball version for the radius of a
  Newton–Kantorovich ball (section 2).

*For a certificate at one D* (PROOF.md §7, stage 7, the Reiterer–Trubowitz route of LIT_GAPS_DSS.md lead 5) the slaving
block of the Z₁ and Z₂ bounds is therefore explicit. It should be taken in L² or in the weighted ℓ¹ norm
(both hold for the Galerkin or collocation matrix) and not in the sup norm of a collocation matrix, whose ∞-norm is
1.7/(n − 1) at D 250. This note's numbers are float64 and are not enclosures: a certificate redoes q_min, ‖q̃‖_σ and
the three norms in interval arithmetic. Nothing here has been done in `solver/proof/`.

*For all large D* the constants depend on D only through n − 1 and q's extremes. They are uniform in D provided
q_min ≥ −Q with Q < n − 1 for all x, which follows from p, m = O(n^{−1/2}) and c ≤ 1 by the second fact of section 2.
That is not proved here: p, m = O(n^{−1/2}) is numerical evidence on nine D (max (n − 1)q_max = 12.5 to 13.3), and it
is the content of Theorem B's outer region, not of this lemma.

**Does not give.** The rest of form S's linearization stays unbounded:

1. *The scalar's fast mode.* The O(n) terms of the p and m equations are nS_x and (n/2)c(p + m); the fast mode
   grows like e^{nS₀} = ((1 − z)/z)^{n/2}, z = x² (FACTORED_FORM_S.md §1–2). The slaving has no part in it.
2. *The horizon element.* The regular singular point at x = 1 has the exponent σ = (N − 1 + g − iλ)/(1 − g) and the
   series needs about 1.5n + 20 orders in the Möbius variable. Lemma 4 bounds L_h⁻¹, which is the operator at every
   order, but not the growth of the right side Σ q_{k−j}B_j with k.
3. *The centre.* The exponents are 1 and 1 − n; the singular solution grows like x^{1−n}. The slaving gives
   B = 1 + O(x²) there and does not control p, m, c.
4. *Δ and the near-null directions.* The p, m, c Jacobian has near-null directions through which the Newton step grows
   by 10³⁰ to 10⁴⁰ (FORM_S_NK.md §1). The lemma gives ∂B/∂ω = −L⁻¹B_θ only, norm ≤ ‖B_θ‖/m₀.
5. *The θ-truncation.* Lemma 3 handles weights in a fixed strip, and says nothing on the tail beyond M harmonics of
   the p, m, c unknowns.
6. *Between the nodes.* The check covers five nodes and the horizon. The hypothesis for every x ∈ (0, 1) follows from the
   second fact of section 2 once (p + m)/x is bounded, but that bound is the solution's, not the lemma's.
7. *Perturbations.* For δ ∝ e^{λτ} the slaving operator is L_λ = ω∂_θ + λ − (n − 1) − q. The energy estimate gives
   ‖L_λ⁻¹‖₂ ≤ 1/(n − 1 + q_min − Re λ), uniform in D for Re λ ≤ n − 1 − δ. The pole at Re λ ≈ n − 1 of LIT_GAPS_DSS.md G3
   is where this bound ends.

## 7. Reproduction

```
python3 solver/lit_gaps_dss/slaving_bound.py ~/states/release_ls_h*_D*.npz --rows=1              # exit 0, 13 min
python3 solver/lit_gaps_dss/slaving_bound.py ~/states/release_ls_h31_D250.0000.npz --fast=1 --einstein=1   # exit 0
python3 solver/lit_gaps_dss/slaving_bound.py ~/states/release_ls_h31_D250.0000.npz ~/states/release_ls_h31_D1000.0000.npz --fast=1 --mutate=flux      # exit 1
```

`--mutate=nm1`, `bound` and `planted` also exit 1. The script needs numpy, scipy and sympy; no hpkernel.
