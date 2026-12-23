# derivation.md: the growth factor of W along rays over R_out (part 1, written before the review branch was opened)

Sources used: B5_inner.md 1 to 5 (cited "B5 line"), B1_ustar.md 2 ("B1 line"), B1_ustar_M.md 1 to 3 ("M line"). Code:
`solver/proof/b1_ustar_M_second.py`. Shared with the first implementation: lemma S's series Y_N and its eta bounds
(`b5_bounds.inner_rep`, a rerun of lemma S, 0.4 s), and the chain constants and B5(1)'s arc amplitudes x_B from the stored
records `b1_ustar_X_b5_path.json`, `b1_ustar_X_j1_h2.json` (key x_b5). Nothing else.

## 1. What is bounded

R_out: s0 <= |z| <= g(theta) = u* e^{-c theta}, 0 <= theta <= alpha = pi/2 + kappa (M 22 to 23); s0 = Z cos kappa, Z = 0.0089
(M 36). Y_in is lemma S's solution, analytic on D = {rho <= r_p^2 sin(theta + pi/4)} (M 39). W = Y+ - Y_in has ten complex
components (P_mu, Phi_mu: mu = +-1; C_nu, vt_nu: nu in {0, +-2}; B5 70 to 71, 120 to 121). On the arc B5(1) gives
|W_j| <= x_j m_j / n, m_Phi = |z|, else 1, for every n >= e^{L0} (M 36, B5 381 to 393).

The claim to show, per chain: along every ray z = rho e^{i theta}, s0 <= rho <= g(theta), the solution of the exact
equation for W exists and stays in half the state ball (P 0.1, Phi |z|, C 0.005, vt 0.1: half of M 99 to 101's radii),
at every real n >= e^{L0}, with W bounded by e^G times the arc data and the forcing.

## 2. The rows

**The exact field** F_eps(z, Y) (state Y = (P, Phi, C, vt)), B5 Lemma 1 and 1.3 (lines 103 to 111, 123 to 131), with
eps = 1/n, eps' = eps (1 - eps), M = I - (eps/z) C^2, E = C (I - eps D) + eps' z B, Theta = vt + [PP]/2, D = diag(1 + i mu w),
D2 = diag(2 + i mu w), C X = [C X], B X = [[C Theta] X]:

- P' = Phi / (2 z)                                                                       (B5 188)
- Q = E^-1 (M Phi + D P - eps' C B P)                                                    (B5 103 to 104, 123)
- Phi' = M^-1 [ E (C Phi + A2) / (2 z^2) - M_z Phi + E_z Q - (D - eps' C B) Phi / (2 z) + eps' (C_z B + C B_z) P ],
  A2 = -z D2 Q + (1 - eps) z B P, C_z = (1 - eps)[C Theta]/2, eps' B_z = eps' [[C_z Theta]] + (1 - eps)[[C h]] / (2 z),
  h = E_eps - (1 + eps) Theta + eps z ([Theta E_eps] - (1 - eps)[Theta Theta])               (B5 128, 109 to 111)
- C' = (1 - eps) [C Theta] / 2                                                           (B5 108, 192)
- vt' = -(1 + eps) vt / (2 eps z) + Xi, Xi = (-E0 + z [QQ]/2 - [P Phi]) / (2 z) - ([E0 vt] + [vt vt]) / 2
  + (eps/2) ([Theta Theta] + (z/2) [Theta [QQ]]), E0 = [PP]/2                              (B5 131, 193)

The code checks this field, with every eps-term, against the primitive M-model of B5 1.1 (lines 75 to 79) at random states
for n = 10^3, 10^6, 10^12: relative difference 10^-26 to 10^-35 (the chain rule through x, p, m, b, c, step 10^-25, 60
digits). At eps = 0, vt = 0 it reproduces the derivative of lemma S's series Phi_N to 10^-34, and it does not depend on vt
(Lemma 2, B5 138 to 153).

**The difference equation.** Y_in solves the inner system, which is F_0 := F_eps at eps = 0, vt = 0 (B5 189 to 196, Lemma
2). So, along a ray, dW/drho = e^{i theta} [F_eps(Y_in + W) - F_eps(Y_in)] + e^{i theta} [F_eps(Y_in) - F_0(Y_in)]. The
first bracket is J W with J = integral_0^1 dF/dY (Y_in + s W) ds (mean value theorem: this is where every nonlinear term
goes; it is enclosed by the Jacobian over the whole ball Y_in(z) + half polydisc), the second is the forcing r.

**Variable.** t = 1/s0 - 1/rho (increasing along the ray; dt = d rho / rho^2). The scaled field K = z^2 dF_eps/dY is
formed algebraically (each term is multiplied by z^2 before it is built, so the stiff 1/(2 z^2) is the exact constant 1/2;
a ball for z never enters as 1/z^2). Then dW/dt = e^{-i theta} K W + rho^2 e^{i theta} r. Rows, with the sizes the code
finds (max over all cells of R_out, chain C; A in brackets; |K_jk| is the modulus of the enclosure, off-diagonal):

| row | dW_j/dt | entries (leading form) | max |K_jk| | source of the structure |
|---|---|---|---|---|
| P_mu | e^{-i th} (z/2) W_Phi_mu | K_P,Phi = z/2 | 6.5e-3 (5.3e-3) | B5 188 |
| Phi_mu | e^{-i th}[ (1/2 + k_F) W_Phi_mu + k_x W_Phi_-mu + K_Phi,P W_P + K_Phi,C W_C + K_Phi,vt W_vt ] + forcing | k_F 0.039 (0.033), k_x 0.029 (0.026); K_Phi,P 0.25 (0.21); K_Phi,C 1.35 (0.995); K_Phi,vt 9e-3 (7e-3) | | B5 128, 138 to 139; the 1/2 is 1/(2 z^2) of Phi_z = Phi/(2 z^2) + G^0 (B5 138); K_Phi,P ~ rho^2 |t dG0/dP|/rho, "14", K_Phi,C "34" (B5 524) |
| C_nu | e^{-i th}[ K_C,P W_P + K_C,C W_C + K_C,vt W_vt ] | 2.4e-4, 3.2e-4, 9e-5 | | B5 192, 108 |
| vt_nu | e^{-i th} [ -(n + 1) rho / 2 W_vt + K_vt,P W_P + K_vt,Phi W_Phi + K_vt,C W_C + K_vt,vt W_vt ] + forcing | 0.020, 0.016, 0.021, 3.3e-4 | | B5 193, 131; Lemma 5 b-mode (B5 289) |

The eps-part of B5 (the ell_j of line 323) is inside these entries: the Jacobian is that of the exact field over
eps in [0, e^{-L0}] (a ball), not of the eps = 0 limit plus a Schwarz estimate; the vt-column of the Phi row (9e-3 at most)
is the part that Lemma 2 says cancels at eps = 0.

**Forcing** (B5 217): r_Phi = F_eps,Phi(Y_in) - F_0,Phi(Y_in), r_C = -(eps/2)[C E0], and for vt the whole Xi(Y_in) (Y_in has
vt = 0 and vt' = 0, so nothing is subtracted; |z Xi| <= T_F). The code takes eps times the eps-derivative of z^2 F over
eps in [0, e^{-L0}] at Y_in (a mean value in eps), and the value of z^2 Xi for vt: |z^2 r_Phi| <= 84 eps (A: 53 eps), |z^2 r_C|
<= 5e-4 eps, |z^2 Xi| <= 0.02 (n-independent: it is balanced by the vt row's own rate, see 4).

## 3. Weights, and why they work

Norm: N = max_j |W_j| / w_j(rho), w_j = s_j rho^{a_j} exp(sigma S), S' = cos(theta)/2 in t, sigma in {0, 1} per slab of theta.
Row j: dN_j/dt <= mu_j N + F_j, mu_j = Re(e^{-i th}(K_jj - stiff_j)) - (d ln w_j / dt) + sum_{k != j} |K_jk| w_k / w_j.

- The stiff term. The Phi diagonal is +1/2 in t at theta = 0: cos(theta)/2 per unit t. Over the ray t_end = 1/s0 - 1/g(theta) =
  40.7 for C, 22.4 for A, 10.0 for D, so the factor e^{cos(theta) t_end / 2} = e^{20.3}, e^{11.2}, e^{5.0} is real
  (the solution Phi ~ e^{-1/(2z)}). It is not reduced by any weight: w_j for P, Phi, C, vt carries the same e^{sigma S}
  (sigma = 1 where cos theta > 0.05), so that all ratios w_k/w_j are free of it. For theta past pi/2 the stiff term
  decays and sigma = 0.
- Why a plain norm fails. With w = 1 for all components the Phi row has |K_Phi,C| + |K_Phi,P| ~ 1.4 in t; over t_end that is
  e^{57}: G = 42.5 (A), 89.7 (C) (all exponents 0, s = 1 in the code's own test). The couplings of Phi to P and C carry 1/rho^2
  when the weights are (1, rho, 1, 1) (the weights of B5, m_Phi = |z|): in rho units, J_Phi,P = K/rho^2 ~ 1.5e3. 
- The weights. a_Phi = 0, a_P = a_C = a_vt = 1 (P, C, vt proportional to rho, Phi constant). Then
  K_P,Phi w_Phi / w_P = 1/(2 s_P) (rho cancels), and K_Phi,P w_P/w_Phi = K_Phi,P s_P rho ~ 0.25 * 0.0085 s_P: both are O(1) in t
  or smaller, the P row is -(cos/2 + rho) + 1/(2 s_P) <= 0 for s_P >= 1, the C row has only entries below 10^-3, the Phi
  row's non-stiff part is k_F + k_x + K_Phi,P s_P rho + K_Phi,C s_C rho ~ 0.07 to 0.1: G - stiff = 2.0 (A), 2.8 (B), 2.5 (C), 1.1 (D).
  This is the physical growth of the Phi block, z^(Re Lambda) with Re Lambda ~ 3.5 (lemma L's exponents), plus the coupling.
  s_P, s_C, s_vt are chosen per chain by a search over a grid (s_P in 2 to 64, s_C in 0.01 to 10, s_vt in 0.01 to 100);
  any choice is rigorous, the search only picks the smallest bound.

## 4. The b-mode row (every n >= e^{L0})

Its diagonal is exactly -(n + 1) rho / 2 in t (rho^2 e^{i th} / z = rho; B5 193), at n = e^{L0} at least -(e^{L0} + 1) rho_lo / 2 =
-10^{26} or more. In the max norm a row that is active at N satisfies dN/dt <= -|mu_vt| N + F_vt, which is <= 0 once N >= M_vt :=
F_vt / |mu_vt|, so N~ = max(N, M_vt) obeys the inequality of the other rows (the vt rows leave the active set). M_vt is
2 * 0.02 / ((n+1) rho s_vt) ~ 10^-27, of the order of the arc data (x_vt = 30 / n); M_vt falls as 1/n for larger n.
Its coupling to the other rows (K_P,vt etc.) stays in their row sums as |K_jvt| w_vt / w_j N~.

## 5. The sums and the bound

Per slab of theta (a grid with g(theta_a) < r_p^2 min(sin(theta_a + pi/4), sin(theta_b + pi/4)), so that every polar cell
lies in D; about 120 slabs), cells in rho equal in t (8 per slab): m_c = max(0, max_{j != vt} mu_j over the cell), dt_c exact,
N <- e^{m_c dt_c} (N + F_c dt_c), F_c = max_j |z^2 r_j| / w_j (w_j without its e^{sigma S} >= 1), N(0) = max(max_j x_j m_j(s0) eps / w_j(s0),
M_vt). G is the sum of m_c dt_c plus sigma S_end. The bound for component j in the cell: w_j(rho_hi) e^{sigma S} N / (half-ball radius_j m_j(rho_lo)).
Every number is an arb ball over the cell and the parameter box of lemma S; every cell is tested for |C - 1| < 1/2 on the state ball
and for finite entries. All of it is proportional to eps except the stiff growth and G, so ln n1 = L0 + ln(bound / half ball) at e^{L0}
and the bound at n >= e^{L0} is ln(bound/half ball)(e^{L0}) - (ln n - L0).

## 6. Results (`b1_ustar_M_second.json`)

| chain | L0 | G | stiff | G - stiff | ln n1 | ln(bound/half ball) at e^{L0} | weights s_P, s_C, s_vt |
|---|---|---|---|---|---|---|---|
| A | 73 | 13.20 | 11.22 | 1.98 | 27.28 | -45.72 | 16, 1, 1 |
| B | 67 | 20.49 | 17.11 | 3.38 | 34.46 | -32.54 | 16, 1, 1 |
| C | 65 | 22.83 | 20.33 | 2.50 | 38.52 | -26.48 | 4, 0.1, 1 |
| D | 78.5 | 6.10 | 5.00 | 1.10 | 19.60 | -58.90 | 32, 1, 1 |

(S1 of M is therefore met with n1 = e^{27.3}, e^{34.5}, e^{38.5}, e^{19.6}, not e^{130}.) Control by integration: the exact difference
equation (my field, LSODA, data of the size x_j m_j / n at random phases, n = e^{L0}) along theta = 0 and theta = 1 stays below the bound
of its slab by 5 to 190 times (`--numeric`). With the stiff growth counted as decay (`--mutate=stiffacc`) the bound falls by e^{-40}
and the observed growth is above it: exit 1.
