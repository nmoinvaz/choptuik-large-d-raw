# Derivation of the jump bound from CAPD's flow (written before opening jump.py)

Sources read: `proof/A_lemmas_M.md` §1, §3, §4 (lemma S, lemma 6a, §6.2's table and controls but not the paragraph "Lemma
6a(7)'s backward flow"), `proof/A_certify.md` §11.5 (the flat estimate's formulas, which A_lemmas_M.md §4.2 cites), and
the header of `capd_flow.cpp`. Nothing else. What the header and the notes do not say is listed at the end.

## 1. Variables

Labels: P, V, D, S on odd mu in {-M..M} (M + 1 = 8 at M = 7); C, c on even nu in {-(M+1)..(M+1)} (M + 2 = 9). That is
NC = 25 complex unknowns, and the real state of capd_flow has 2 NC + 1 = 51 entries (Re, Im per unknown, then w).

capd_flow state y_cap = (P, V, c, w), with z = xi^2, s_mu = i mu w, Q = V + (1 + s_mu) P, c = C - delta_{nu 0}.

Proof state y = (D, S, C, w), from `lemma6_usys_M` (§1, §4.2): D = xi P, S = z Q = xi^2 Q, C = c + delta_{nu 0}.
The map T_xi : y_cap -> y is

    D_mu = xi P_mu,  S_mu = xi^2 (V_mu + (1 + i mu w) P_mu),  C_nu = c_nu + delta_{nu 0},  w = w.

Inverse (the "change of variables" into capd's coordinates):

    P_mu = D_mu / xi,  V_mu = S_mu / xi^2 - (1 + i mu w) D_mu / xi,  c_nu = C_nu - delta_{nu 0}.

The flat estimate's (p, v, c) at xi_a are (P, V, C) (A_certify 11.5: p = D/xi, v = S/xi^2 - (1 + i mu w) D/xi): so
(p, v) = (P, V) exactly, and c differs from C by the constant delta, which cancels in every difference psi.

Not linear: V contains the product w D. A box in (D, S, C, w) maps to a set that is not a box in capd's coordinates.
The map is affine in (D, S, C) for fixed w and is the identity on S/xi^2 for D = 0.

The independent variable: u = 1/z, tau = log u, so xi = 0.15 is u = 1/0.15^2 = 44.44 and xi_a = 0.0625 is u = 256 (the
`real` leg, a ray with phi0 = 0). The flow runs in increasing u.

## 2. The change of variables on the Jacobian

The proof's Jacobian is B = D Phi_proof, Phi_proof = T_{xi_a} o Phi_cap o T_{xi_1}^{-1}. Lemma 6a only needs B on the
vectors psi(xi_1) = (0, u_S, u_C, 0): psi_D = 0 is the hypothesis J_D = 0 for all mu of both signs (conjugation
symmetry), and psi_w = 0 because y+ and y- share w. Acting on such a vector, (T_{xi_1}')^{-1} gives

    dP = 0,  dV_mu = u_{S,mu} / xi_1^2,  dc_nu = u_{C,nu},  dw = 0     (the term -(1 + i mu w) dD/xi vanishes with dD = 0,
                                                                          and dw = 0 kills the w-derivative of V).

This holds at every point of the segment, so it does not depend on where in the hull the Jacobian is taken. At the
other end T_{xi_a}' is read off: (p, v, c)(xi_a) are P, V, c at the end of the flow. Hence

    G = [ D Phi_cap restricted to the columns V_mu (scaled by 1/xi_1^2) and c_nu (scaled by 1) ],

with rows P_mu, c_nu at xi_a (slow) and V_mu at xi_a (fast). No D-columns, no w-column, no S-to-V mixing term is
needed. If one starts from the stored B in (D, S, C, w), the same G is T_{xi_a} B restricted to the S and C columns.

G_slow: rows (P_mu, mu odd: 8) + (c_nu: 9) = 17, columns (V_mu: 8, scaled 1/xi_1^2) + (c_nu: 9) = 17. Square, 2M + 3.
G_fast: rows V_mu (8), same 17 columns. 8 x 17. H = G_fast G_slow^{-1}.

## 3. Why one real direction per complex column suffices

The right-hand side is a polynomial in the complex unknowns P, V, c (products projected onto harmonics, no complex
conjugates) at fixed real w and real u, so Phi_cap is holomorphic in the complex initial state. For a holomorphic map
the derivative along Re y_k is the complex derivative d/dy_k, and along Im y_k it is i d/dy_k (Cauchy-Riemann). So the
column along Re y_k (two real numbers per complex output entry: Re, Im) gives the complex column
d Phi_j / d y_k = (d Re Phi_j + i d Im Phi_j) / d Re y_k. The column along Im y_k adds nothing. This halves the
columns (17 real directions rather than 34) and halves the cost of the variational equation. It needs the field to be
holomorphic: the `m3/` check of the raw folder tests exactly that, and a mutation that conjugates something would
break it. Whether the log's entries are (Re, Im) of the Re-direction columns, I assume from the header's "JAC (the
derivative columns)" and "--cols=m"; it is read off the log's format in Part 2.

## 4. rho_6a

Flat estimate (A_certify 11.5 step 1, A_lemmas_M 4.2 step 1): psi = b + T_0 psi, b = (0, e^{1/(2Z) - 1/(2z)} beta, 0),
beta = v_psi(Z), Z = xi_a^2 = 0.00390625, ||T_0|| <= Lambda < 1, weighted norms with Perron weights w. Then
eps := ||psi - b|| <= Lambda/(1 - Lambda) ||b||, ||b|| = Z^{-k} max_mu w_{v,mu} |beta_mu|, and

    |p_mu(Z)| <= Z^k eps / w_{p,mu},   |c_nu(Z)| <= Z^{k+1} eps / w_{c,nu}.

With G_slow invertible over the whole ball: beta = H (p, c)(Z), H = G_fast G_slow^{-1}. Then

    rho_6a = Lambda/(1 - Lambda) * max_mu  w_{v,mu} * sum_j |H_{mu j}| Z^{k_j - k} / w_j,

where j runs over the 17 slow rows (p_mu: k_j - k = 0, weight w_{p,mu}; c_nu: k_j - k = 1, weight w_{c,nu}), |H_{mu j}| is
the modulus of the complex entry, bounded above over the whole ball. The weights are symmetric under mu -> -mu (lemma S).
rho_6a < 1 gives beta = 0, then b = 0, psi = T_0 psi, psi = 0, y+ = y-.

Every step has to round the right way: |H| upward, Z^{k_j - k}/w_j upward (w_j from below), w_v upward, Lambda upward
(Lambda/(1 - Lambda) is increasing).

G_slow^{-1}: with R a point matrix near mid(G_slow)^{-1} and E = I - R G_slow (interval), if ||E||_inf <= delta < 1
then G_slow is invertible for every member of the ball and G_slow^{-1} = (I - E)^{-1} R, (I - E)^{-1} = I + E + E^2 ...

## 5. What the start set must contain

The hull is the box (coordinatewise hull) of B_1 (the state box of y+(xi_1) over the hull of X, in (D, S, C, w)) and
sigma(B_1), over the whole parameter range of w. It contains y+, y-, and so the segment between them (a convex
combination of points of two sets in a box is in the box).

sigma: y_{mu} -> conj(y_{-mu}) for D, S, C. It commutes with the change of variables when w is real:
V~_mu := S~_mu/xi^2 - (1 + i mu w) D~_mu/xi with D~_mu = conj(D_{-mu}), S~_mu = conj(S_{-mu}) gives conj(V_{-mu}),
because conj(1 + s_{-mu}) = 1 + i mu w. So sigma can be applied in either coordinates.

The start set X_0 (centre + C r0 + remainder, capd's doubleton) must contain

    T_{xi_1}^{-1}(hull) = { (D/xi, S/xi^2 - (1 + i mu w) D/xi, C - delta, w) : (D, S, C, w) in the box hull },

in all 51 real coordinates. The product w D needs an enclosure by interval arithmetic of the formula over the box (the image of a box under a
bilinear map is a bilinear image, not a box, so the set must contain it, not equal it).
Without sigma(B_1) (control `swap`), y- is outside the start set, the mean-value statement is false, and the flow has
no reason to stay small (README: radius 2.7e7 at step 52).

The start set is over w's whole range in X, not at a point, since the lemma is for every x in X.

## 6. What I could not get from these sources

- Whether capd's w is omega or omega / omega_inf, and so what w is in s_mu = i mu w in the stored hull. The proof says
  s_mu = i mu omega, with x_2 = omega / omega_inf. The conversion factor omega_inf must be read from the code.
- The order of labels inside a vector, the column order and the exact layout of JAC, and the file formats of the
  start set and the weights record.
- The values of k (weight exponent), Lambda and the weights w (Perron), the radius R_+ and the lemma S weights.
- The Perron-weight construction inside `lemma6_sector_M.py` (A_certify only names it).
