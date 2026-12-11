# derivations.md — my own derivations, written before reading any function of implosion_r_enclose.py

Written 2026-12-11 (UTC), from solver/harmony/implosion/shoot_mp.py and the claim in the file's docstring (lines 1-56:
names and conventions only: S = (W-Z)/2, T = (W+Z)/2, q = S², p = 1/q, dψ = p dσ, the matching function G(r, s),
u = the slow-curve parameter, s = the P_0 stable-curve parameter). The bounds below are mine. The code is compared in
a later section (section 8, written after reading it).

Checks: REVIEW_OUT/scratch/chk_a.py (sympy), d3.py (sympy, P_s), chk_c.py (mpmath, my own series; library mylib.py).

## 1. (W, Z) → (q, T) → (p, T)

shoot_mp: with α = (γ-1)/2 = 1/5, the ψ-flow is (W, Z)' = (N_W D_Z, N_Z D_W) (shoot_mp.F, lines 34-37).
Put W = T + S, Z = T − S. sympy gives (d1.py)

    S' = α² S³ + S c(T),   c(T) = −(2α+1) T² + ((α−1) r − 3α − 1) T − r
    T' = S² (3α² T + α (r−1)) − T (T+1) (T+r)

With q = S²: q' = 2 S S' = 2 q (α² q + c(T)). So

    q' = 2 q (α² q + c(T)),    T' = q (3α² T + α (r−1)) − T (T+1)(T+r)               (cubic, ψ time)

(chk_a.py: both residuals are 0 symbolically in α, r.) The map (S, T) → (q, T) is 2:1 and singular on S = 0. The line
S = 0 is invariant (q' ∝ q), so an orbit with q > 0 keeps q > 0 and lifts continuously to S = +√q.

At large q the vector field is cubic (q' ~ 2α² q²). Divide by q: p = 1/q, p' = −q'/q² = −2(α² + c(T) p). Choose
dψ = p dσ, i.e. d/dσ = p d/dψ:

    dp/dσ = −2α² p − 2 c(T) p²,    dT/dσ = 3α² T + α (r−1) − p T (T+1)(T+r)           (degree 4, σ time)

(chk_a.py: residual 0.) The map is orientation-preserving in time for p > 0. The chart at infinity is the half-line
p = 0, which is invariant (dp/dσ ∝ p). The equilibrium on it:

    P_0: p = 0, T_* = (1 − r)/(3α)       (for α = 1/5: T_* = −(r−1)·5/3 = −0.1323)
    J(P_0) = [[−2α², 0], [J21, 3α²]],   J21 = −T_*(T_*+1)(T_*+r)

eigenvalues −2α² (stable, eigenvector (1, J21/(−2α² − 3α²)) = (1, −J21/(5α²))) and 3α² (unstable, along T).
The stable manifold of P_0 is a curve through P_0, tangent to the first eigenvector; p > 0 is the physical half.

Consequence for the time scale. A solution of the σ-system with p ~ e^{−2α²σ} has ψ = ∫ p dσ finite. So "reaching
P_0" is blow-up of S in finite ψ-time. This is what the cubic field does (q' ~ 2α² q²).

## 2. P_s and the eigenvalues

P_s is the sonic point D_Z = 0 = N_Z, which makes F = (N_W D_Z, N_Z D_W) = 0. D_Z = 0 is linear: W = −(1 + c_Zz Z)/c_Zw,
and N_Z = 0 on it is a quadratic in Z:

    −2 (γ−1)² Z² + B Z − 4 (γ−1) = 0,    B = γ² r − 3γ² − 6γ r + 6γ + 9r − 7  (up to the factor (γ−3)^−2)

    Z = [B ± (γ−3) R1] / (4 (γ−1)²),   (γ−3)² R1² = B² − 32 (γ−1)³,
    R1² = γ²(r−3)² − 2γ(3r² − 6r + 7) + (9r² − 14r + 9)           (shoot_mp.P_s)

sympy (d3.py) confirms D_Z and N_Z vanish identically in (γ, r) at shoot_mp's W0, Z0. The sign + of R1 selects one of
the two roots. At r = 1.0794044, γ = 7/5, the roots are (S, T, q) = (3.955, −0.2090, 15.64) and (0.2510, −0.9498, 0.0630).
shoot_mp's P_s is the first, and it is the one with a large S. The choice is part of the model (A4), not derived.

At P_s: J = [[N_W c_Zw, N_W c_Zz], [D_W ∂_W N_Z, D_W ∂_Z N_Z]] in (W, Z) (since D_Z = N_Z = 0), and in the (q, T) chart
(a diffeomorphism near S ≠ 0 with the same time ψ) the eigenvalues are the same:
at r = 1.07940439331455691979589243735: μ = 0.64471492613708851216 (slow, > 0), λ_f = 2.1424273194517572805,
λ_f/μ = 3.32306. The slow eigenvalue is positive, so the u > 0 half-branch leaves P_s, as required. Resonance (j μ = λ_f
for an integer j ≥ 2) needs λ_f/μ ∈ {2, 3, ...}: the ratio 3.323 is 0.32 away from 3, so none, over the whole box (the
ratio moves by ~1e-14·O(1) over it). det(jμ − J) = (j−1)μ (jμ − λ_f): |jμ − λ_f| ≥ |3μ − λ_f| = 0.208 for all j ≥ 2.
At P_0: det(jμ − J) = 2α⁴ (j−1)(2j+3), nonzero for j ≥ 2 (chk_a.py). No resonance on that side for any r.

## 3. Invariance equation and recursion

A curve y(u) = x − x_eq, y(0) = 0, y'(0) = a_1 = eigenvector of μ, with F(x_eq + y(u)) = μ u y'(u). Then z(ψ) =
y(u_0 e^{μψ}) solves z' = F(x_eq + z) for every ψ, so the curve is an orbit (no need for y' ≠ 0). Write F(x_eq + y) =
J y + N(y) with N having no terms of order < 2. Order j of the equation:

    j μ a_j = J a_j + [N(y)]_j       i.e.       (j μ − J) a_j = [N(y)]_j

where [N(y)]_j depends on a_1, ..., a_{j−1} only (N is at least quadratic, y has no constant term). The solves are
nonsingular for j ≥ 2 by section 2. The series has a positive radius of convergence (Poincaré / Sternberg: nonresonant,
analytic). mylib.py checks the recursion on both curves: invariance residual 1.2e-60 at u = 1 and 5e-61 (series to
order 160, dps 60), radii of convergence from the root test: 6.88 (slow curve, a_1 = (1, 0.0103), max-norm) and 0.0489
(P_0 curve, a_1 = (1, −0.5437)).

For the (p, T) side with s as parameter and μ = −2α²: same equation with J(P_0) and N from the degree-4 field.

## 4. Tail bound, Lipschitz, contraction

Algebra A_R = { h = Σ_{j≥0} h_j u^j : ‖h‖ = Σ |h_j| R^j < ∞ }: Banach algebra, ‖f g‖ ≤ ‖f‖ ‖g‖. On pairs
‖(h_1, h_2)‖_θ = ‖h_1‖ + θ ‖h_2‖. The map x → J x acts on coefficients, with induced norm (column sums)

    ‖J‖_θ = max( |J11| + θ |J21|, |J12|/θ + |J22| ).

Let P be the polynomial of degree NT from the recursion, y = P + h with h in the tail space H = {h_j = 0, j ≤ NT}.
For j ≤ NT, [N(P)]_j = [N(y)]_j, so (Lt P)_j = [N(P)]_j for j ≤ NT, with Lt = μ u d/du − J, and Lt P is a polynomial of
degree NT. So Lt P = N(P) − E with E := [N(P)]_{>NT} (this has degrees NT+1..3 NT for the cubic N).
y solves Lt y = N(y) iff

    Lt h = N(P + h) − Lt P = E + N(P + h) − N(P)         (RHS ∈ H, because DN(P) = O(u))

i.e. h = Φ(h) := Lt^{-1}[E + N(P + h) − N(P)].

(i) Inverse on H. (Lt h)_j = (jμ − J) h_j. Neumann: jμ − J = jμ (1 − J/(jμ)), so
    ‖(jμ − J)^{-1}‖_θ ≤ 1/(j|μ| − ‖J‖_θ) ≤ M := 1/((NT+1)|μ| − ‖J‖_θ), valid when (NT+1)|μ| > ‖J‖_θ,
and ‖Lt^{-1} h‖ ≤ M ‖h‖ coefficient by coefficient. It uses only the coefficientwise action; no property of J except its norm.
With μ = 0.6447, NT = 600, ‖J‖_θ ~ 5 (for θ ~ 1): M ~ 1/(387 − 5) ~ 2.6e-3. For P_0: |μ| = 0.08, NT = 500: M ~ 1/40.

(ii) Lipschitz constant of N. N_i = Σ n_{i,ab} y_1^a y_2^b with a + b ∈ {2, 3}. For ‖h_1‖ ≤ δ, ‖h_2‖ ≤ δ/θ put
Y_1 = ‖P_1‖ + δ, Y_2 = ‖P_2‖ + δ/θ. Telescoping the product, using the algebra inequality and ‖Δ_1‖ ≤ ‖Δ‖_θ,
‖Δ_2‖ ≤ ‖Δ‖_θ/θ:

    ‖N(P+h) − N(P+h')‖_θ ≤ L_δ ‖h − h'‖_θ,
    L_δ = Σ_i w_i Σ_{ab} |n_{i,ab}| ( a Y_1^{a−1} Y_2^b + (b/θ) Y_1^a Y_2^{b−1} ),    w_1 = 1, w_2 = θ.

The |n_{i,ab}| are the coefficients of the shifted polynomial N (in the variable y = x − x_eq), over the r-ball.

(iii) Contraction. For ‖h‖, ‖h'‖ ≤ δ: ‖Φ(h) − Φ(h')‖ ≤ M L_δ ‖h − h'‖ = κ ‖h − h'‖, and ‖Φ(h)‖ ≤ ‖Φ(0)‖ + κ ‖h‖ ≤
M ‖E‖ + κ δ. With κ ≤ 1/2 and δ = 2 M ‖E‖: ‖Φ(h)‖ ≤ δ/2 + δ/2 = δ. So Φ maps the closed ball of radius δ into itself, is a
contraction, and has a unique fixed point h, ‖h‖ ≤ δ. Note κ is evaluated at the ball radius δ, which depends on E:
the test "κ(δ) ≤ 1/2 with δ = 2 M E" is not circular.
The fixed point is in A_R, so y = P + h is analytic on |u| < R and continuous on |u| ≤ R, and solves the invariance
equation as an identity of coefficients (so the identity F(x_eq + y(u)) = μ u y'(u) holds on |u| < R). On |u| = R the
identity holds for F(x_eq + y) but y' may not converge in A_R. The orbit argument still passes (section 6): the solution
z(ψ) = y(u_0 e^{μψ}), u_0 < R, converges to y(R) as u_0 e^{μψ} ↑ R, and a solution with a limit extends.

(iv) Dependence on r. All data (P, E, μ, J, M, L) are continuous in r; the constants are computed over the r-ball. A uniform
contraction family has a fixed point continuous in the parameter: h(r) ∈ A_R is continuous in r. (Even analytic in
complex r on a complex ball on which the same bounds hold, which is not claimed by the code.)

## 5. The perturbation B on G, with the 1/q term

G(r, s) = (p_0(s; r) − 1/q_1(u_m; r), T_0(s; r) − T_1(u_m; r)), with
  q_1 = q_P + h^{(1)}_1(u_m),  T_1 = T_P + h^{(1)}_2(u_m)   (slow curve, tail norm ≤ δ_1: ‖h_1‖ ≤ δ_1, ‖h_2‖ ≤ δ_1/θ_1),
  p_0 = p_P + h^{(0)}_1(s),     T_0 = T_{0P} + h^{(0)}_2(s)  (P_0 curve, ‖h_1‖ ≤ δ_0, ‖h_2‖ ≤ δ_0/θ_0).
Evaluation: |h(v)| ≤ Σ_{j>NT} |h_j| |v|^j ≤ ‖h‖_R for |v| ≤ R (a loss of the factor (|v|/R)^{NT+1}, harmless).
G = G0 + ε, G0 built from P only. Then
  ε_2 = h^{(0)}_2(s) − h^{(1)}_2(u_m)                 →  |ε_2| ≤ δ_0/θ_0 + δ_1/θ_1 =: B_2
  ε_1 = h^{(0)}_1(s) − (1/(q_P + h) − 1/q_P),  h = h^{(1)}_1(u_m)
      1/(q_P + h) − 1/q_P = −h/(q_P (q_P + h)),   so |.| ≤ δ_1/(q_P (q_P − δ_1))   (needs q_P − δ_1 > 0)
                                                  →  |ε_1| ≤ δ_0 + δ_1/(q_P (q_P − δ_1)) =: B_1,
with q_P the smallest value of q_P(u_m; r) over the r-box. Numerically q_1(u_m) ~ 1/p ≥ 1/0.036 = 28, so the 1/q term
is δ_1/800 and nearly irrelevant: the second component (δ_1/θ_1 + δ_0/θ_0) dominates unless θ_1 is large.
G is continuous in (r, s) on the box: h(r) is continuous in r (4.iv), evaluation at (s, u_m) is continuous in s, and 1/q is continuous
since q > 0. ε itself is only known to be bounded, not differentiable.

## 6. Why x_1(u_m) = x_0(s) is a connection

Slow curve in the (q, T) chart: z(ψ) = y(u_0 e^{μψ}) solves the (q, T)-system, μ > 0. As ψ → −∞, z → x_eq = P_s;
at ψ = ψ_m, z = x_1(u_m). (u_m < R or = R, see 4.iii.) q > 0 along z, since q = 0 is invariant and q(P_s) > 0.
P_0 curve in the (p, T) chart: z_0(σ) = y_0(s_0 e^{−2α²σ}) solves the (p, T)-system and → P_0 as σ → ∞.
If x_1(u_m) = x_0(s_*) in the (p, T) coordinates (p = 1/q), i.e. G(r, s_*) = 0: by the uniqueness of solutions of the
(q, T)-system at q > 0, which is the same system as the (p, T)-system in another time, the two solutions are the same
orbit. So the orbit through x_1(u_m) leaves P_s (backward in time) and tends to P_0 (forward). Lifting to the (W, Z)-plane
by S = +√q > 0 (P_s has S > 0): an orbit of shoot_mp's F from P_s on its slow branch, with S increasing (q grows from q_s;
u > 0 is q growing, and shoot_mp's u > 0 is S growing: same since S_s > 0), blowing up along W = −Z with T → T_*.

## 7. Krawczyk with a perturbation, Brouwer

Z = X × S a box (r, s), z_c its centre, G = G0 + ε with G0 ∈ C¹, G continuous, ε bounded: |ε_i| ≤ B_i on Z.
Let A be a matrix (a ball matrix for an approximate inverse is fine: the argument is for each matrix in it).
For z ∈ Z: Φ(z) := z − A G(z) = z − A G0(z) − A ε(z). Mean value form for G0 (Z convex, G0 ∈ C¹, DG0(Z) ⊇ DG0(ξ)
for ξ ∈ Z): G0(z) ∈ G0(z_c) + DG0(Z)(z − z_c). So
    Φ(z) ∈ z_c − A G0(z_c) + (I − A DG0(Z))(z − z_c) + A [−B, B]²  =: K(Z).
(The interval product (I − A DG0(Z))(Z − z_c) and A[−B, B]² are each enclosures.) If K(Z) ⊂ int Z then Φ maps Z into
int Z; Φ is continuous (A fixed, G continuous); Brouwer ⇒ a fixed point z_*: A G(z_*) = 0.
A is invertible: K(Z) ⊂ int Z gives |I − A DG0(Z)| rad(Z) < rad(Z) componentwise, so the spectral radius of
|I − A DG0| is < 1, A DG0(ξ) is invertible for every ξ, hence A is. Then G(z_*) = 0. Every zero z of G in Z satisfies
z = Φ(z) ∈ K(Z). The perturbation needs only that G (not G0) is continuous, which is where A2 enters, and ε bounded.
The projection of K(Z) on the r-axis encloses r for every zero. It is NOT a uniqueness statement: uniqueness would
need the Jacobian of G, so a bound on Dε (see A3 in the report).
Shrinking: the same B is valid on any sub-box Z' ⊂ Z, so the test can be repeated on Z' re-centred at the middle of K(Z).

## 8. Comparison with the code (written after sections 1-7; line numbers of the file with sha256 21fd4163...46346)

Marks: OK = matches my derivation and is justified; GAP = true but not justified as written; ERROR = false or a bound that can fail.
No ERROR found. Six GAPs (rows 4, 5, 11, 15, 17, 18): justification, documentation and test coverage; none changes the enclosure.

| # | Piece | Where in the code | Mark | Note |
|---|---|---|---|---|
| 1 | (W,Z) -> (q,T) -> (p,T), time change dψ = p dσ | `Model.cT` 254-261, `F_q` 263-274, `F_p` 276-283; docstring lines 10-13 | OK | Same polynomials as chk_a.py. Checked against shoot_mp.F at 40 points (`chk_pushforward` 847) and symbolically for S', T' (`chk_sympy` 896); q' = 2 S S' and the σ-time factor are checked only numerically (S1a), which is enough for a polynomial identity of this degree. |
| 2 | T_* and J(P_0) | `Model.Tinf` 285-287, `side_0` 516-519; J from the P2 polynomial | OK | J(P_0) printed by the code (0.108748 at J21) equals mine. Eigenvalues -2α², 3α²: `Manifold.__init__` 351-358 takes the smaller one for P_0. |
| 3 | P_s closed form | `Model.Ps_closed` 289-298 | OK | Same formula as shoot_mp.P_s lines 59-61 (compared term by term). N_Z = D_Z = 0 holds identically in (γ, r) (my d3.py; `chk_sympy` does it at α = 1/5 modulo R1²). The sign of R1 selects one of the two roots; that is the model (A4), not derived. |
| 4 | Eigenvalues at P_s, slow choice | `Manifold.__init__` 351-358 (`slow` = lower root) | GAP | "Slow" = the algebraically smaller eigenvalue. That is the slow one only because both are positive here (0.6447, 2.1424). Nothing in `enclose` tests 0 < μ < ν over the box; the non-resonance and the den > 0 test (461) cover what the proof uses. |
| 5 | F(x_eq(r)) = 0 over the whole box | `run_enclose` 716-722 (centre only, 1e-150) | GAP | `Manifold.build` ignores `res0`. The identity is algebraic and true (my d3.py), and `chk_sympy` proves it at α = 1/5, but `enclose` itself only tests it at the centre in ball arithmetic, and not its r-derivative. The docstring says so (A6). |
| 6 | Recursion (jμ - J) a_j = [N(y)]_j and non-resonance | `Manifold.build` 375-410, singular test 407-408 | OK | Same formula; the 2x2 inverse (409-410) is the adjugate formula. My own series (mylib.py) agrees: a_j match the code's printed a_1, a_2, a_3, a_10, a_100 (see REPORT table). The singularity test is on balls over the box for every 2 <= j <= NT. |
| 7 | Inverse on the tail, M | `compute_bounds` 451-461 | OK | M = 1/((NT+1)|μ| - ||J||_θ) with ||J||_θ the column-sum norm (454), as I derived. The true max_j ||(jμ - J)^{-1}|| is 0.0025953634 against the bound 0.0025953641. |
| 8 | E_norm | `compute_bounds` 426-442 | OK | Sum over j > NT of (|E1_j| + θ|E2_j|) R^j with upper bounds of balls. Equals my 9.0343311e-54 to 8 digits. |
| 9 | Lipschitz constant | `compute_bounds` 465-475 | OK | Uses `max(A, B/θ)` where I had a sum, so it is tighter and still valid (A‖Δ1‖ + B‖Δ2‖ <= max(A, B/θ)‖Δ‖_θ). Majorant radii m1 = n1 + δ, m2 = n2 + δ/θ as in mine. True derivative norm at h = 0: 5.902 against 6.526 (P_s); equal on P_0 (0.4793924). |
| 10 | Contraction, δ = 2 M E, κ <= 1/2 | 462-476 | OK | Identical to my §4(iii). True κ = 0.0153 (P_s), 0.012 (P_0): far below 1/2. |
| 11 | l1_R element evaluated at |u| = R | `at` 481-488, `remainder_B` 628-639, R = |u_m| (line 623) | GAP | The matching point is on the circle of the norm: u_m = R = 5.6. The bound |h(u)| <= ||h||_R is fine there. But the orbit argument needs y' on the circle, where it may not converge in l1_R; the extension argument of my §4(iii) fixes it (a solution with a limit extends), and the docstring does not state it. Cheap fix: take R a hair above u_m, at the cost of a factor (R/u_m)^NT in E. Also: here the tail of q(u) at u_m has one sign, so |h(u_m)| = ||h||_R exactly (my tail value 2.3508e-56 for both): there is nothing to gain from a smaller R. |
| 12 | B_1 with the 1/q term, B_2 | `remainder_B` 628-639 | OK | B_1 = δ_0 + δ_1/(q_min (q_min - δ_1)), q_min = q.lower - δ_1: looser than mine (q_P (q_P - δ_1)) and valid. B_2 = δ_0/θ_0 + δ_1/θ_1 as mine. The true ε_1 = 1.0627e-59 against B_1 = 2.12e-59 (factor 1.995); ε_2 = -6.0e-70 against B_2 = 4.69e-58. |
| 13 | Krawczyk with perturbation | `krawczyk_step` 642-654, `inside` 657, rounds 750-775 | OK | K = z_c - A G0(z_c) + (I - A DG0(Z))(Z - z_c) + A[-B,B], strict interior test, same B on sub-boxes: as my §7. A is a ball matrix (`Jc.inv()`); the argument holds for every matrix in it. |
| 14 | DG0 over Z by dual numbers + polynomial s-derivative | `D` 134-195, `G0` 522-535, `jac` 538-539, `chk_jacobian` 997-1019 | OK | `chk_jacobian` compares with central differences at one point (r = RC, s = 0.0357...), 1e-76 relative. My own finite difference of my own series gives the same four entries to 8 digits (-0.97173393, 0.35809463, -17.078231, -0.28319826; det 6.3908161, the code prints 6.3908). |
| 15 | Continuity of G (A2) | not in the code | GAP | Documented as an assumed fact; the argument is now in the file's docstring (A2). |
| 16 | The final enclosure and the rounding | `outward` 546-561, 776-779 | OK | Endpoints rounded outward to 60 digits from exact rationals. |
| 17 | The sentence "for the r in the printed interval, the orbit … is a connection" and the title "enclosure of r⁽³⁾" | docstring lines 2, 31-32 | GAP | What is proved: there is an (r, s) in the final box with G(r, s) = 0, and every zero of G in the first box lies in the final box (the boxes are nested: K_i ⊂ Z_{i+1} by the choice ws = 1.5 rad, lines 755-758). It is an enclosure of a connection value, not yet of r⁽³⁾ (A1, A3), and not "every r in the interval". |
| 18 | Test coverage of the bounds | `run_selftest` 1083-1132; `run_enclose` 733-747 | GAP | Only S7 (at NT = 150) and the `--plant` run (at r = 1.0790, B/\|eps\| = 4.5 and 14.2) compare δ and B with a measured truncation error. Nothing does it at NT 600/500 at the enclosed r, where the margin is only 2.0 (δ and B_1). Shrinking E, M, δ or B by 10 passes `enclose` silently, and at θ_s = 1000 or with R below u_m the printed enclosure then excludes the true zero. |

## 9. Corrections to my own estimates, written after the numbers (nothing above was edited)

- Section 4(i): I wrote "‖J‖_θ ~ 5 (for θ ~ 1)" as a rough guess. At the code's θ_s = 100 the two column sums are 2.171 and 2.123 (so ‖J‖_θ = 2.171) and M = 2.595×10⁻³.
- Section 5: I estimated q_1(u_m) ≥ 1/0.036 = 28 and "δ_1/800". The true q_1(u_m) is 47.03 (p_0(s_c) = 0.02126), so the 1/q term of B_1 is δ_1/q² = δ_1/2212; B_2 = δ_1/θ_1 + … = δ_1/100 is the larger of the two, as I said.
- Section 3: the invariance residuals of my series (order 160, 60 digits) are 1.2×10⁻⁶⁰ at u = 1 and 1.5×10⁻⁵⁶ at u = 3 (chk_c.py); the 5×10⁻⁶¹ I quoted is the T-component at u = 3.
- Section 2: the ratio λ_f/μ is 3.32306 at r*, 3.0000 at r_3 and 4.0000 at r_4 (the table's r_n and r_n1), increasing at the six points I sampled in between (3.02 at 1.071 to 3.95 at 1.094): the slow manifold is non-resonant on (r_3, r_4) for every order j ≥ 2 (the ratio stays in (3, 4)).
