# own.md: my derivations, written before I compared with each lemma's proof

Honest account of order: I read sections 1 to 12 of proof/A_all_modes_cut.md in one pass (the file comes in two blocks), so the
proofs of D, H2x, Omega, E and H1 were in front of me before I wrote anything here. What follows is what I re-derived from
the statements with the note closed on that part, step by step; "differs" marks where I did not reach the note's step.

## Lemma D (the true fields enter plainly)

Setting: scaled coefficients f[j,mu] = f_(j,mu) rho^j, so (fg)[p] = sum f[a] g[p-a] and s^0_p(fg) <= (s^0(f) * s^0(g))_p.
The head matrix entries (modes_second §1): h <- h: G I(Y .), h <- k: c, k <- h: c and W I(Y .); the scaling k/s_j changes
only constants. So every entry is linear in c or bilinear in (G, Y), (W, Y); sup_theta of a product of Fourier series <= product
of the sums of moduli.

Difference of the true head matrix and the centre's: P(S*) - P(S) with P bilinear = P(dG, Y) + P(G, dY) + P(dG, dY). Every
term has each difference with weight 1 (sigma = 0) and the centre's sums at sigma = 0. The only weights e^(sigma|mu|) are in
(centre) - (centre cut at N), i.e. on the centre's own coefficients. The harmonics of the true Y above 131 are in dY at weight 1.
For this to be true the premise is: sum_(mu) |Y* - Ybar|_(j,mu) rho^j <= r_t for every j. That is what the l1 norm of
`Fld.norm` (nk_fixed.py:53: total(moduli) + e) gives: no weight in mu, none in j beyond rho^j. I read the norm there and
in nk_second_nk note section 8. FINE as stated.

Where a weight on a product of two differences could appear: (i) the tail's Gershgorin row sums when the layer weights e^(a j)
are not flat (then e^(a j) = e^(a a1) e^(a a2) lands on both factors of dG dY). The weights of the profile are flat beyond
J_c = J + 1 (tail note Lemma 2: phi(j) = min(j, J+1)), so for the tail-tail block there is no ratio of weights at all.
(ii) delta c: c* - cbar = cbar (exp(1/4 int (Y*^2 - Ybar^2)) - 1): products of differences appear inside the exponential
series; in the plain algebra this is a nonnegative convolution series, no weight needed.
(iii) B_omega: |B_omega* - B_omega| per coefficient: 2j'/rho |mu| |dw| / (|2j' + i mu w*| |2j' + i mu wbar|)
<= |dw| / (2 rho w_lo) (AM-GM: a^2 + mu^2 w^2 >= 2 a |mu| w). The note's bound r_t/(rho w_lo) is twice mine: conservative.

Consequence for item 7: see `tailw`. The weight e^(0.2 (a+1)) of `ga` in tail_terms is on the sequence index of G only. The Y factor
carries none (Yw), and for a row jj and a column j' in the tail both layer weights are e^(a J_c): ratio 1. So `ga` needs no weight for
the tail-tail block: it is conservative, and the only reason for Lemma H2x (power weights on the true solution) disappears if the
weight is dropped (to be tested: d with and without).

## Lemma H2x (steps)

(a) T(Y) = A c B(c Y), c = 1 + (1/4) C(Y^2 c). In the norm ||f||_x = sum |f[j,mu]| x^j (an algebra): ||Bf|| <= ||f||/(rho x),
||(Af)_(rows >= p)|| <= ||f||/(2p+1), ||(Cf)_(rows >= p)|| <= rho x ||f||/p, and for any f: ||C f||_x <= rho x ||f||_x
(monotone majorant). c - c' = e: (1 - L_Y') e = (1/4) C((Y + Y') d c) -> rows >= J + 1 for d in rows >= J; q_L = rho x N_Y^2/(4(J+2)),
kappa_h = (1 - q_L)^-1 (rho x/(4(J+1))) 2 N_Y N_c. Z - Z' = B(e Y + c' d), cZ - c'Z' = e Z + c'(Z - Z'), and A gains 1/(2J+1) on rows >= J:
theta_hh = [kappa_h N_Z + N_c (kappa_h N_Y + N_c)/(rho x)]/(2J+1). Same as the note. (I get the same formula.)
For d in the low rows, e has no gain: the resolvent (1 - L)^-1 has norm <= exp(rho/4 int_0^x Y_maj^2) because f_maj(s) <= f_maj(x) for s <= x:
the same as the note.
(b) N_Y = ||Ybar||_x + s_b + s_l, N_c = ||cbar||_x + eps_c with eps_c = Cm (rho x/4) 2 N_Y Cm s_b' (s_b' = s_b + s_l: the difference to the centre has low rows too),
N_Z = ||Zbar||_x + (eps_c N_Y + ||cbar|| s_b')/(rho x). The note says the same. One point to look at: Cm for ball elements Y' must use the
majorant of Y' = Ybar + (ball), so exp(rho/4 (int Ybar_maj^2 + 2 s_b' int Ybar_maj + s_b'^2 x)); the code does (h2x_constants, Cm).
(c) self map: Theta(Ybar_h) - Ybar_h = [Theta_{Y*low} - Theta_{Ybar low}](Ybar_h) + (T_w* - T_wbar)(Ybar)_(>= J) + (T_wbar(Ybar) - Ybar)_(>= J)
<= theta_low s_l + F_w + F_J. Same.
(d) uniqueness: both Y*_h and Yhat_h are fixed points in the plain ball (a convex set where Theta is a theta_hh(1)-contraction): equal.
Differs: nothing found. Open: F_J uses the stored harmonic arrays and the rounding allowance 1e-10 of a float64 majorant. The rows 110..128
exact residual |Ybar - A Gbar| in balls is my ball check.

Ball plan (review_ball_close.py `fields`, `h2x`): all fields of the centre in balls to power JE with harmonics |mu| <= M kept and the
rest carried as an l1 remainder in every coefficient (c_j = rho/(2j) sum_a E_a c_(j-1-a); W = c Y; Z_j = B W_(j+1); G = c Z), the tail
beyond JE by a majorant at y = x x0 (Chernoff in the power). Then theta, s, the self-map inequality at one s, J*.

## Lemma Omega

M(u) = Phi_u(pi, 0), Phi' = u (C - D) Phi, u = 1/omega, fields fixed. d/du Phi(pi) = int_0^pi Phi(pi, s)(C - D)(s) Phi(s, 0) ds. With the
perturbation delta A = du (C - D) the formula of Lemma 6 (M_true - M_J = int Phi~_J(pi, s) dA Phi_hh(s, 0) ds) applies with dA = du (C - D)
entrywise majorized by du (Bmaj + diag D). |du| = |dw|/(w* wbar) <= dw/w_lo^2: the note's `omega_matrix` (dom/om_lo^2 (Bmaj + D)). The
constant: a_Omega = sum over cells of h c^T (Omega) (rho~ + eta) with the same c, rho~, eta as a_dat: it uses the same machinery,
so the unit check is that Bmaj + D is in the units of the head matrix times omega (the slack matrices are divided by om_lo as well:
check this in the code: `slo_J`). The remark "head block convex in u, d moves the other way" is only used to say why the first
version's omega - 1e-4 shift was wrong: the profile now uses omega(1 - 5e-16) with Omega in the allowance (Weyl) and d at omega_hi.
Convexity is not needed for that. See `omega` for the numbers.

## Lemma E

c_j = (rho/(2j)) sum_a E_a c_(j-1-a) with E = Y^2/2 (exact series of the polynomial Y), so the sums of moduli (at any weight e^(sigma |mu|),
an algebra) satisfy the same recursion with <=; W = cY; Z_j = B W_(j+1), |B| <= 1/rho; G = cZ. The start is the window of stored sums
(upper bounds). The recursion needs, for j > lim = 128, the c sums for j' < j: all in the window or already bounded. Fine on paper.
The question is the units and the powers 129 to 130 where Y_j is nonzero (Y is a polynomial of degree 130) and W_j = (cY)_j has Y up to 130,
so W_(j) for j > lim needs c_a Y_(j-a) with a down to j - 130 < lim: the window values are used. See `lemmaE`.

## H1, tail weight, identification: see the review note.

## H1 (my route, before reading §12's proof in detail)

X = l2, D = diag(2j+1, 2j+2) >= 1, C(theta) with ||C(theta) y|| <= gamma ||D^(1/2) y|| uniformly in theta. U0(t) = e^(-tD/omega) is a contraction
semigroup (spectral theorem), ||D^a U0(t)|| <= (a/(e t/omega))^a. Dyson series U = sum U_n, U_(n+1)(t,s) = int_s^t U0(t-r) (C(r)/omega) U_n(r,s) dr.
Put ||D^(1/2) U_n(t,s)|| <= K_n (t-s)^(n/2 - 1/2): the kernel is (t-r)^0 (r-s)^(n/2-1/2) times ||C D^(-1/2)|| ... wait the order matters: the product
U0(t-r) C(r) U_n(r,s) needs ||U0(t-r)|| <= 1 and ||C(r) U_n(r,s)|| <= gamma ||D^(1/2) U_n(r,s)||, and then D^(1/2) of the result costs (t-r)^(-1/2). All
integrals are Beta functions, the series converges for every t - s (Gamma(1/2)^n / Gamma(n/2 + 1/2) growth), with only strong measurability of theta -> C(theta).
No Hoelder condition, no constant-domain theorem: the family exists as a mild evolution family; M = U(pi,0) maps X into D(D^(1/2)) boundedly, and D^(1/2) has
compact resolvent, so M is compact. The log-norm bound passes from the finite sections (compressions P_L C P_L, same bound mu) by strong convergence of Dyson series.
Against the Hoelder route (AT / Pazy 5.6.1): (P1) D(A(t)) = D(D) holds, (P2) from the parabola, (P3) needs sum |nu|^alpha gamma_nu < inf: true for the true
solution by A_all.md Lemma 1 (all weights (1+|mu|)^k), but not from the certificate's plain radius alone.

## Identification (item 8), my route

Antiperiodic X-valued functions y(theta + pi) = -y(theta) <-> odd harmonics. L = -D + C(theta) - omega d/dtheta. (L - lambda) y = 0 iff y' = (A - lambda/omega) y iff y(theta) =
e^(-lambda theta/omega) U(theta, 0) y0 with y(pi) = -y(0) iff M y0 = -e^(lambda pi/omega) y0. A Jordan chain (L - lambda) v_k = v_(k-1) is y_k' = (A - lambda/omega) y_k - y_(k-1)/omega,
so y_k(theta) = Phi_lambda(theta)[z_k - (1/omega) int_0^theta Phi_lambda^-1 y_(k-1)] and the antiperiodicity is (M~ - 1) z_k = (known from z_1 .. z_(k-1)), M~ = -e^(-lambda pi/omega) M:
the chains are in bijection with chains of M~ at 1. Same dimensions: algebraic multiplicity of lambda for L equals that of nu = -e^(lambda pi/omega) for M.
(Domain: y0 = nu^-1 M y0 is in D(D), so y in H^1 with values in X and in L2(D(D)): the domain of L.)
