# Step 2 on paper (written before reading mode_cut_ball.py / mode_tail.py; after seeing section 9's lemma text)

(a) Taylor step of Phi' = A(theta)Phi, A = (sum_nu C_nu e^{i nu theta} - D)/omega. At theta0 + t, a_l = sum_nu C_nu
e^{i nu theta0}(i nu)^l / (l! omega) (+ -D/omega at l = 0). (p+1) Phi_{p+1} = sum_{l<=p} a_l Phi_{p-l}. With alpha_l >= |a_l|,
q' = alpha q gives |Phi_p| <= q_p, q = exp(int alpha). q_p rho^p <= q(rho) =: Q(rho) (all terms >= 0). Remainder for 0<=t<=h<rho:
|sum_{p>m} Phi_p t^p| <= Q (h/rho)^{m+1}/(1-h/rho); alpha integrates to rho(|C_0|+|D|)/omega + sum |C_nu|(e^{|nu|rho}-1)/|nu|/omega.
A ball polynomial plus +-eps on every entry is valid (entry <= 2-norm). Needs: |C_nu| are upper bounds of norms (Frobenius
of ball upper ends), theta0 = k pi/K enters only as a phase (|.|=1), so pi as a ball is harmless.

(b) Verified Schur form. Q approx unitary (dyadic), G = Q^H Q - 1, delta = |G| < 1 => Q invertible, Q^-1 = (1+G)^-1 Q^H
(NOT Q^H). Q^-1 M Q = (1+G)^-1 B, B = Q^H M Q. T = B with B21 := 0. Then M = Q T Q^-1 + Q[(1+G)^-1 B - T]Q^-1 and
|(1+G)^-1 B - T| <= (|B - T| + delta |T|)/(1-delta). The defect is |Q||Q^-1| times that, |Q^-1| <= |Q^H|/(1-delta).
M^ = Q T Q^-1 is exactly block triangular: eigenvalues = those of T11 and T22. Count outside the circle |z|=r:
the eigenvalues of T11 (ball-isolated, |w_i| > r) and rho(T22) < r (|T22^K| r^-K < 1 for some K). Resolvent on |z| = r:
R(z) = Q [[R11, R11 X - X R22],[0, R22]] Q^-1, T11 X - X T22 = T12 (with residual: R11 Res R22 carried). Same count for M:
(z - M^ - t E)^-1 exists for t in [0,1] if |(z - M^)^-1 E| < 1 (in a block-weighted norm), E = M - M^ includes the whole
tail, the harmonics beyond N, the data slack and the numerical radius (|R| eps_num added). Every defect carried: eps_Q, ball radius
of M~, Res, residual of V^-1 and of the Neumann tail of R22, the factor |Q||Q^-1| when going back.

(c) lambda_max of a Hermitian ball H from approximate V: G = V^H V - 1, delta = |G|_F < 1, B = V^H H V. x = S y with S = V^-1... 
H = V^-H B V^-1; x^H x = y^H (1+G) y, (1-delta)|y|^2 <= |x|^2 <= (1+delta)|y|^2, y = V^-1 x. So
lambda_max(H) = max y^H B y/(y^H (1+G) y) <= lambda_B/(1-delta) if lambda_B >= 0, <= lambda_B/(1+delta) if lambda_B < 0.
lambda_B <= max_i B_ii + |B - diag B|_2 (Weyl), |.|_2 <= |.|_F of upper ends. B is a ball matrix containing a Hermitian B_true;
the diagonal uses the upper end of the real part. So a cell's mu needs: upper ball ends, delta strictly below 1,
and the allowance to the rest of the cell.

(d) Cells of theta: closed cells [s_k, s_{k+1}], s_k = k pi/K; with pi a ball, take the left ends from the lower end of the
ball, the right ends from the upper end, the first starts at <= 0, the last ends at >= pi; every bound is then a bound on the
union of closed intervals [lo_k, hi_k] with lo_{k+1} <= hi_k. For the resolvent's angle: if z = r e^{i phi} is gridded then
Lipschitz constant of R is |R(z)||R(z')||z - z'|, and the cells in phi must cover [0, 2 pi) closed with shared endpoints; by
conjugation symmetry [0, pi] if M is real. The program's Lemma 4 avoids z-cells (bounds hold for every z on the circle).

(e) What to look for that is not in Lemmas T, Q, L: (i) the change of basis Q^-1 vs Q^H; (ii) 2-norm vs Frobenius in
every use of delta, eps; (iii) that the same Q that makes M^ is the one the resolvent uses, and that M~'s *ball* (not
midpoint) feeds B; (iv) isolation of the five eigenvalues by acb_mat.eig: a ball that merely contains no other
eigenvalue; (v) Hermitian-ness of H is only up to the balls (the lemma needs B_true Hermitian: true H is, the ball is not);
(vi) log norm cells: derivative bound on |H''| (L2) includes the weights phi; (vii) the F-bound uses a (the profile slope
a_f) consistently between rows and head; (viii) the dependence of the head on omega and on harmonics >131.

Step 5 pre-derivation (omega). The head matrix is A = (-D + C(theta))/omega. If omega -> omega* = omega (1+e), explicit factor
1/omega only (fields are in theta; their change is Y* - Y within the certificate's radius if the certificate's ball includes
omega, to check in A_all_second_nk.md section 8). Head: M(omega*) - M(omega) = int Phi(pi,s) (1/omega* - 1/omega)(-D + C(s)) Phi(s,0) ds,
|.| <= pi |e|/(1+e) |A|_max e^{I_0} (Phi(pi,s) Phi(s,0) = M and mu is one function: |Phi(pi,s)||Phi(s,0)| <= e^{int mu}).
Log norm of the whole system: H(omega*) = s (H_bar/omega) + G with s = omega/omega*, and D commutes with the weights: 
sX+(1-s)Y with Y = G (diag phi a-dot >= 0) is convex, so mu* <= s mu + |1-s| max(G) i.e. relative change |e|. A few lines.
