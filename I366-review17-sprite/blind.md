# Blind notes (written before opening the proofs of 17.2 and 17.3)

Disclosure: while grepping 17.x for bold lines I printed lines 1250-1262 of B_chain.md, which hold the full proof of
Theorem F' (not only its statement), and the first three sentences of Lemma L' proof (steps (1) and the start of (2)).
So the F' items below are not fully blind. I wrote them from B5_inner.md 1.3 and Lemma 5 and from 16.2 first and checked
afterwards against what I had seen; where I only repeat what I saw I say so. I have not read the code or the rest of 17.

## The system on the path

State Y = (P, Phi = 2 z P_z, C, theta). W = Y+_out - Z+_in, Z_in the inner solution (theta_in = 0). eps = 1/n.
Exactly (16.2 (1)): W' = F_eps(Y_in + W) - F_0(Y_in), split as
 - fast row: Phi' = Phi/(2 z^2) + G0(z,P,Phi,C) + (eps-parts) + residual forcing r_Phi = O(eps/z);
 - slow rows P' = Phi/(2z), C' = [C (E0 + theta)]/2 - (inner rate);
 - b-mode: theta' = -(1+eps) theta/(2 eps z) + Xi, Xi = principal remainder, |z Xi(Y_in)| <= T_F.
Linearize W' = DF_0(Y_in) W + (second order) + forcing. The first-order operator at Y_in is, up to 1e-9,
DF_0 at the formal series Y_N.

## The b-mode kernel

theta' = -((n+1)/(2z)) theta + Xi. Along a path z(t), the homogeneous solution is
K(source t -> end s) = exp(-((n+1)/2) int_t^s Re dz/z) = (rho_t/rho_s)^{(n+1)/2}, rho = |z|: it is small for a source
where |z| is smaller than at the end, so it needs |z| nondecreasing, and it is 1 on an arc |z| = const. The forcing integral is
int K(t,s) Xi dz with |Xi| |dz| <= T_F |dz|/rho. On a radial path |dz| = d rho and the integral is
T_F int_0^rho (r/rho)^{(n+1)/2} dr/r = 2 T_F/(n+1): small. On an arc |dz| = rho dtheta, K = 1, the integral is
T_F * (arc angle), not small, not O(1/n). On a general path with |z| nondecreasing and d rho/ds = sin(phi)|dz/ds|
(phi the angle between the path and the circle), the same substitution gives 2T_F/((n+1) sin phi), for a path that is
monotone in rho and has a lower bound sin phi > 0. (This part I derived myself, then it matched the statement.)

## What a bootstrap in s needs

1. W exists (is analytic) on the whole path for the finite n: Y+_out is defined by B8/(H8) on a domain, and the path
   must lie in it; otherwise "sup s with |W| <= 2x/n" does not stop at an existing endpoint of a maximal solution.
2. A strict gain: the linear operator's bound maps ball 2x to at most x (+ eps) so the ball is not reached. Needs the
   constants (R_Phi, R_C, T_F, ell, J_max, vt_lip) over a region containing the ball's image of the path, and the
   second-order terms over the ball (2x of size 1/n) to be small.
3. Start data at z0 below x (strictly), from B5(1) at the edge z0.
4. Continuity of the ball norm in s so s* is a sup of a closed set and, at s*, the bound x < 2x contradicts maximality.

## Facts Lemma L' (label by the exact flow) must rest on

 a. Lemma L on (0, z1]: the fast-type solution with label k; error eps1 of the label by z1.
 b. psi = Y+ - Y- solves the secant equation with Jacobian averaged over the real segment, and the enclosure of lemma S
    contains the segment between Y+ and Y- at every real z in [z1, u*] and at every p in K_f (complex box, with p-bar
    also in the domain).
 c. A validated linear transport of the 7x7 system from z1 to u* (the stiff term -1/(2z^2) on the slow rows decays
    exponentially; the Phi row is not stiff), with the formal series in the generator and a bound for the difference
    J_secant - A_N.
 d. u* lies in the region where lemma S gives the enclosure (u* <= 0.0092 inside the domain).
 e. B7 needs the derivative in p, which the flow bound (only on K_f) does not give; it keeps the Lemma L bound on the
    wide box for Cauchy.

## Facts Theorem F' must rest on

 1. Lemma S on every disc used (the discs along gamma', including crossing arg z = 0 at the end of the spiral).
 2. B5(1)'s constants over |z| <= Z_B >= u*, as constants (not super-solution).
 3. (H8)(i) (the outer solution exists, bounded, on {|z| <= Z_B, 0 <= arg z <= alpha}); (H8)(ii) through B5(1) at z0.
 4. W analytic along the whole path (the bootstrap).
 5. The path has |z| nondecreasing with a lower bound on sin(phi); K bound; ray and spiral junction at r1.
 6. The window: n * 1e-30 / 2 large enough to kill (1-1e-30)^{n/2}.
 7. XBALL bound on the second-order terms: 2x/m <= 2e7.
 8. "every n >= e^{L0}": monotone dependence of all the constants on n (the n-dependence of the constants is only via
    eps and via the window).
