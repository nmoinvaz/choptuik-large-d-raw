# Blind read (before any code of b8m3_lc.py, b8m_lc.py, b8_gain.py was opened)

Read: B_chain.md 13.1-13.4, B3_scope.md 15 (all), 16.1 (statement; I also saw its table and the first lines
of 16.2 when printing the range), B8_constants.md 0-5 for the equations. No script was opened.

## The system (B8_constants 1.2)
Odd harmonics mu in {+-1,+-3} (p, m, S, V), even nu in {0,+-2,+-4} (b, c, beta). C f = [c f],
BB f = [[c beta] f] (convolutions truncated to the result's set), Omega = diag(i mu omega), D = x^2 - C^2.
    x V' = Omega S;   x D S' = A S - x^2 B V;   x beta' + (n-1) beta + [beta beta] = (1-e) H + e [beta H];
    x c' = [c beta]
with A = (n-1)C^2 + C BB - x^2 Omega - x^2 B, B = I - BB C^-1 + C Omega C^-1, Delta = x C^-1 (V+S),
H = ([SS]+[Delta Delta])/2, e = 1/n. Centre-regular: S(0) = beta(0) = 0, V(0) = [c(0) 2F]. c(0) is free (scaling
symmetry (x,c) -> (lam x, lam c)); one fixes it by a gauge.

## The formal series
Z^K = sum_{k<=K} e^k Z_k, Z_0 = (2F, 0, 0, 1), Z_k polynomial in x, c_k(1) = 0 (gauge c^K(1) = 1 on every
harmonic). Residuals tau_D, tau_b = O(e^K), tau_v, rho_4 = x c^K' - [c^K beta^K] = O(e^{K+1}).

## The light-cone gauge and Lemma LC
Gauge: c(1) = 1 on every harmonic (c_0(1) = 1, c_nu(1) = 0). R = Z - Z^K, R_c(1) = 0.
d := c(0) - c^K(0). From x R_c' = [R_c beta] + [c^K R_beta] - rho_4 (I4) and R_c(1) = 0:
    d = - int_0^1 F_c ds/s,   F_c = [R_c beta] + [c^K R_beta] - rho_4 .
So |d| <= (int of rho_4/s) + (terms linear in h_c, h_beta). Lemma: d0 with |d|_1 <= d0 n^-5.
The formal prediction is d ~ c_5(0) n^-5 (+ c_6(0) n^-6 ...); the bound d0 n^-5 must dominate it.

## L, the equation on L
L = {|x-1| <= delta/2, Im x >= 0}, delta = 0.05. x = 1 is a regular singular point of the S-equation:
D = (x-1) D~ with D~ = (x+1)(I - Gamma) at the centre series; the exponents of S at x = 1 are
(n-1)/2 + eig(1/2 (I-Gamma)^-1 eta)(1) (the section says 3.2 above (n-1)/2 with imaginary parts ~ omega, 3 omega).
Because R_c(1)=0, dD = D - D^K = -(C^K R_C + R_C C^K + R_C^2) vanishes at 1 and dD/(x-1) is bounded:
|dD/(x-1)| <= (2|c^K| + |R_c|) sup |R_c'| (segment [1,x] in L). So every D^-1 has the form D~^-1 (bounded; lower
bound of D~ is 1.975 at M=1). On L: x R_S' = Lambda (R_S + G), G = G_1 + G_2, W = 0.
Solved along the segment toward 1 from the radial projection x' on the arc Ac = {|x-1| = delta/2}:
    R_S(x) = -G(x) + E(x,x') u(x') + int_{x'}^x E(x,s) G'(s) ds,   u = R_S + G,
    |int| <= sup|G'| |x-1| / (N_L - 1).

## The kernel
E(x,s) = propagator of R' = (Lambda/x) R. Lambda/x = lambda(x)(I+H'), lambda = (n-1)/(x(x^2-1)).
Toward 1 along a segment: d/dr ln|1 - s^-2| >= 1/r - c1, c1 = 1/(2-delta/2) + 2/(1-delta/2); and
|lambda| |H'| <= eta_L / r. Result |E(x,s)| <= (|x-1|/|s-1|)^{N_L},
    N_L = (n0-1)(1 - c1 delta/2)/2 - eta_L   (5.8e31 at n0 = e^73.89, M=1; eta_L = 6.17 at M=1).
So N_L is huge for n >= e^15 (n0=3.3e6: ~1.5e6 per the table), and the integral/(N_L-1) term is O(1/n).

## The closure
Class K_h: per band (N0 |x|<=0.05; Na 0.05<=|x|<=1.5 off L; L; Nb 1.5..20; F |x|>=20, or in arc mode
|x| <= n^0.3 = n^gamma, gamma = 0.3) constants h_V, h_S, h_beta, h_c with |R_V| <= h rho^5, |R_S| <= h theta rho^5,
|R_beta - q R_S| <= h theta rho^5, |R_c| <= h rho^5 (rho = (1+|x|)^2/n, theta = |x|/(1+|x|)), K = 4;
R_c(1) = 0; derivative bounds (h_Sp on L); second derivative of R_c on L.
Closure: P(h) < h componentwise at n0 (ratio <= 0.99) and n-monotonicity (Lemma D: n enters as n^e, e <= 0;
rho_max(n) = (1+n^gamma)^2/n decreasing for gamma < 1/2); contraction in a norm with a 40 x 40 secant
matrix (values and derivatives x 4 components x 5 bands), Perron root < 1, weights from (I - M/lam)^-1 1.
Constants: rho_4's size r4 (rho_4 = O(e^5), enters d), c_5(0) (formal), d0 (from the bands N0, Na, L; the far
region does not enter), N_L, eta_L, c1, delta = 0.05, kappa = 0.3, alpha = pi/4 + kappa/2, x_F = 20, r1 = 0.05.
At M=1: d0 = 3.59e6, of which rho_4 gives 1.90e5 and |c_5(0)| = 1.23e5 formal. At M=3 (statement 15.1/16.1):
c_5(0)_1 = 7.46e5, d0 = 0 (B8 closes by itself) and up to 6.1e7 closes for B8 and (H8)(ii); LC(3) claims 2.43e7.

## The claim I test
(1) every n >= e^15; (2) d0 = 2.43e7 <= 6.1e7; (3) truth |d| n^5 ~ c_5 ~ 7.5e5 << d0.

## What I did not read: B3_scope 16.2 on (the M=3 argument), b8m3_lc.py, b8m_lc.py, b8_gain.py.
