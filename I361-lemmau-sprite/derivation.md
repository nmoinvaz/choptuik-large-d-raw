# Blind derivation of a bound on sup_l |u_nu(l)| (#361 review, written before route3_super.py / proofs of 10.17.2, 10.18.1)

Disclosure: 10.17.2 and 10.18.1 are contiguous with the statements, so I had read their condensed text (one-line
proof sketches, the constants table) before writing this. I had NOT read `route3_super.py`, and I derived the formulas
below from 10.10 and `amp_flint.py` (pass_odd, pass_even) myself. So this is not blind to the *shape* of the argument.

## Model (what I take it to be)
x_{l+1} = a^nu_l x_l - b_l, a^k_l = (l+al_k)(l+be_k)/(l+1), al = (1+i k w)/2, be = (2+i k w)/2, T^k_l = (al)_l (be)_l/l!.
b_l = c_l Ss_l + Sd_{l+1}, c_l = (2l+2+i nu w)/(4(l+1)), Ss_l = sum_k sum_{i>=1} g^(k)_i s_{m-k,l-i},
Sd_{l+1} = sum_k sum_{i>=1} g^(k)_i x_{m-k,l+1-i}, s_{m,l} = (2l+1+i m w) x_{m,l} - Ss_{m,l}. (From pass_odd: d_{j+1} =
c_j s_j - Sd_{j+1}.) Tuning: u_nu(l) = x_nu,l / T^1_l -> q_nu, q_nu = -sum_{m<nu} E_{nu-m} q_m, q_1 = -i.

## Route
1. u_{l+1} = (a^nu/a^1) u_l - beta_l, beta_l = b_l/T^1_{l+1}. With r_l = a^1_l/a^nu_l = rho_{l+1}/rho_l:
   u_l = r_l (u_{l+1} + beta_l). Put delta = u - q_nu: delta_l = r_l delta_{l+1} + zeta_l, zeta_l = (r_l-1) q_nu + r_l beta_l.
   Finite iteration to J, then J -> infinity (delta_J -> 0, |rho_J/rho_l| <= 1 bounded): delta_l = sum_{j>=l} (rho_j/rho_l) zeta_j.
   No infinite double sum is interchanged; one needs only sum |zeta_j| < infinity, i.e. zeta_j = O(j^-2) (the 1/j parts cancel).
2. Split beta_j = (i = 1 terms of both convolutions) + (i >= 2 terms). The i >= 2 part: B8/B8s/B9 style, |.| <= Lambda/j^2
   for j >= j0 in the unit of T^1. I would take it from 10.10 unchanged (Lemma C, c_S, B_a, B_b).
3. The i = 1 part with u_m = q_m + delta_m (g_1 := g^(k)_1, m = nu-k):
   g_1 [ c_j (2j-1+i m w) T^1_{j-1} u_m(j-1) + T^1_j u_m(j) - c_j Ss_{m,j-1} ] / T^1_{j+1}.
   Use T^1_{j-1}/T^1_{j+1} = 1/(a^1_{j-1} a^1_j), a^1_{j-1} = (2j-1+iw)(2j+iw)/(4j), and 2j-1+imw = (2j-1+iw) + i(m-1)w.
   The q part of zeta_j is then (z = i w (nu-1), P_j := c_j(2j-1+iw)/a^1_{j-1} = j(2j+2+i nu w)/((j+1)(2j+iw)) = 1 + (zj - iw)/((j+1)(2j+iw)))
     (1/a^nu_j) { (a^1_j - a^nu_j) q_nu + (sum_k g_1 q_m)(1 + P_j) } + (1/a^nu_j) (i w c_j / a^1_{j-1}) sum_k g_1 (m-1) q_m.
   Tuning gives sum_k g_1 q_m = (z/2) q_nu (10.9.3 iii; I did not re-derive it). a^1_j - a^nu_j = -z + (nu-1) w ((nu+1) w + i)/(4(j+1)).
   The O(1) terms are -z + z/2 + z/2 = 0. What is left, as an identity in nu (degree 1 in the j-coefficient, 2 in the constant):
     q-part = q_nu * [ (nu-1) w (2w+i)/2 * j + (nu-1) w^2 (1 + i(nu+1) w)/4 ] / ((2j+iw)(j+al_nu)(j+be_nu)),
   so j^2 |.| <= ~ (nu-1) w sqrt(4w^2+1)/4 * (1+..) = O(nu): sup_{j>=max(2nu,10)} j^2 |q-part| / |q_nu| = 14.73, 29.46, 147.4, 722.5,
   2197 at nu = 3, 5, 21, 99, 301 (`psi_mine.py`; 7.30 nu at large nu; closed form equal to the unsimplified one to 3e-31).
   The m-weighted remainder is bounded by w c-bar f sum_k gamma_k (m-1) Q_m / j^2, f = j0^2/(j0^2 - 1/4),
   using |a^1_{j-1}| >= j - 1/2, |a^nu_j| >= j + 1/2. The delta_m(j-1), delta_m(j) terms give eps_m (1/(j)) * 2 c-bar..., the
   Ss part gives c-bar gamma_k vs_m / j^2, with eps_m = sup (l+1)|delta_m(l)| for l >= 2m+3, vs_m the Ss constant of B8s.
4. Head j < j0 = max(2nu, 10): |zeta_j| <= |r_j - 1| |q| + |r_j||beta_j|, |beta_j| from the same B8-type finite sums
   (these have no cancellation: sup over j < 2nu of j-th terms). Weights |rho_j/rho_l| <= 1 (B2) hold; better, |r_j| < 1 gives a
   geometric factor (theta) that avoids a 2nu loss per order.
5. Tail: for l <= j0, |delta_l| <= |rho_j0/rho_l| C_2/(j0-1); for l >= j0, |delta_l| <= C_2/(l-1).
   X_nu = max(sup_l <= j0 [|q| + head sum + tail], ...) <= Q_nu + head + C_2/(j0-1).
6. Uniform growth: the right-hand side of X_nu is a polynomially weighted convolution (G_k, gamma_k are X*X and X*X*X
   convolutions). A closed-form induction x_h K^nu / nu^2 needs the pair sums sum_{k+m=nu} k^-2 m^-b (~ c/nu^b) and
   a K above the radius of the majorant system.

## Where I differ / what I expect
* My Psi (the q-part constant) is 7.3 nu, not (what I later saw quoted) 18.1 nu: I cancel the common factor (2j-1+iw) and keep
  the quotient. A cruder cubic over a quartic costs a factor ~2.5; harmless but loose.
* I expect the same structure (Q, vs, eps, Lambda) and a K between 3 and 6, since the loss is in G_k = tau gamma/(1 - c_S tau Gamma),
  Lambda (true j^2|rest| is 1e-3 of it) and the head, not in the cancellation. I cannot say 4.2 from first principles.
* Points I will test in Part 2/3: (i) the threshold of eps_m (l >= 2m+3 needs j-1 >= 2(nu-2)+3 at j >= 2nu: exactly tight);
  (ii) tuning identity sum g_1 q_m = (z/2) q_nu holds for the *true* values only, the bound uses |q_m| <= Q_m and |g_1| <= gamma_k separately;
  (iii) the polynomial claims (nu^2 absent in n_2) are identities, provable by the closed form above (n_2 = (nu-1)w(2w+i)/2 .. linear in nu).

## Scored after Part 2 (added after the code was run; the sections above are unchanged)
* My Psi: 7.3 nu true sup, 10.88 nu as a provable closed form (`psi1_mine`), against the note's 18.10 nu. Same structure otherwise.
* My guess "K between 3 and 6": the note's constants close down to K = 4.189 and mine to 4.033 (`--closing`). I could not have said 4.2.
* Wrong in my sketch: I expected the head to need its own geometric weights theta; that is item 3 of the note, and it is needed
  (without it the head costs 2 nu per order). Right: no interchange of sums is needed in L1, and the j^3 cancellation is an identity.
