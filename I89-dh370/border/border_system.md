# The bordered system (#89, step 2), by hand

Notation of 13.1/13.2. At order k of the horizon recurrence the unknown P_k = U_k + V_k solves
L_k P_k + r_k = 0, L_k = w D_o + diag(k alpha_i - beta_i) (3x3), r_k depends on the orders < k and on Q_k.
The recurrence divides by L_k. Unbordered: P_k = -L_k^-1 r_k.

**Splitting.** For k in a set B take two bases of R^3, fixed numbers (not functions of the unknowns):
Bv = [v | W] (v the right vector of sigma_min(L_k), W its two others) and Bu = [u | U2] (left vectors, L_k v = sigma u at the
point). Any invertible pair would do. Write P_k = s_k v + W y_k, s_k in R, y_k in R^2. Then L_k = Bu-side sum of
sigma_j u_j v_j^T, and in these bases Bu^T L_k Bv = [[a, b^T], [c, B2]] with B2 = U2^T L_k W (2x2), a = u^T L_k v (= sigma at the point).

**New unknown, new row.** s_k is a join unknown for each k in B. The 2 rows U2^T (L_k P_k + r_k) = 0 are solved for y_k,
the recurrence's own step, dividing by B2 only:
    y_k = -B2^-1 ( U2^T r_k + s_k U2^T L_k v ).
The row u^T (L_k P_k + r_k) = 0 is not solved: it is added to the join,
    R_k(z, s) := u^T (L_k P_k + r_k) = a s_k + b^T y_k + u^T r_k.
The bordered system is F_b(z, s) = (F(z, s), R_k(z, s), k in B) = 0, 10 + |B| rows in 10 + |B| unknowns. P_k enters the later orders
as s_k v + W y_k. Everything downstream divides by the same things as before (the divisors of 13.2 for k not in B, B2 for k in B).

**Zero of the bordered system = zero of 13.1's, D not D*.** If L_k is invertible for every k in B, B2 is invertible when sigma_min
is the only small value, and Bu is invertible, so the 3 rows U2^T(.) = 0 and u^T(.) = 0 together say L_k P_k + r_k = 0, i.e.
P_k = -L_k^-1 r_k: the series is the unbordered one, the F rows are 13.1's, and R_k = 0. Conversely a zero of 13.1's rows
has its series P_k = -L_k^-1 r_k, put s_k = the first coordinate of Bv^-1 P_k: the two rows hold by construction and R_k = 0.
The map zero -> bordered zero is s_k = e_1^T Bv^-1 P_k(z).
**At D* (det L_27 = 0).** The recurrence (the ODE system's formal solution) at order 27 reads L_27 P_27 = -r_27: solvable iff
u*^T r_27 = 0 (u* the left null vector: the "no logarithm" condition), with P_27 = P_part + t v* (one free number). A zero of the
bordered system is a series that satisfies the recurrence at every order (all 3 rows at each k in B hold), so it is a formal
solution of the ODE regular at t = 0, and its F rows are the join's: a zero of 13.1's rows with the regular series that has
the coefficient s_27. The unbordered F has a pole there (s = -u^T r / sigma with sigma = 0), the bordered F_b is analytic in
(z, s) as long as B2 is invertible: det J_b = sigma det J_unb, so the pole of J_unb is removed from det J_b, not from every entry
of its inverse. A zero of 13.1's at D* is the limit of the zeros at D near D*, since the branch is smooth (13.8.5).
**What a wrong vector does.** If u, v are not the singular pair, the equivalence is unchanged (only B2 invertible is used) but B2 contains the small
singular value: the recurrence still divides by it. So `--mutate=vec` gives the same zero and a larger norm.

**Scaling.** The unknown s_k is scaled as s_k rho^k and the row R_k as rho^k R_k (weighted-l1 coordinates of the order k), so that
dR_k/ds_k = a at weight 1, and a unit impulse of weighted norm at order k is 1/rho^k in absolute value (13.8.4's convention).
Green function of the bordered recurrence, G_b = (I - D_y T_b)^-1 at fixed (z, s): T_b is the recurrence with P_k = s_k v + W y_k for k in B.
