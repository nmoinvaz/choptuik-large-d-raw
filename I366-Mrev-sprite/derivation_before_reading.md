# How I would prove (M), written before opening proof/B1_ustar_M.md

Read first: B1_ustar.md 2, B1_ustar_review.md 2, B5_inner.md 1-5, B8_constants.md 1-8, J1_lemma 3 (H2), the
definition of the path in b5_path_review.py (`path_pieces`: the ray arg z = alpha_z from |z| = z0 to r1, then the
spiral |z| = u* e^{-c theta} down to theta = 0). Nothing from B1_ustar_M.md.

## What (M) is, as a statement about analytic continuation

Y+ (centre regular, c(0) = c^K(0)) is analytic in x on D_n of B8, i.e. in z on |z| <= Z_B, 0 <= arg z <= alpha_z (alpha_z = pi/2 + kappa),
for every n >= e^62 (B8.b, simply connected, so single valued). B5(1) bounds W = Y+ - Z+_in on W+(Z_e): |z| <= Z = 0.0089,
arg in [0, alpha_z], and on the ray arg z = alpha_z only |z| <= s0 = Z cos kappa = 0.0085025. F' continues Y+ along gamma'
(ray from z0 to r1 > s0, spiral to u*) by a bootstrap that uses gamma' only. J1's H2 continues Y+ along the real axis
from s0 to u* (a Groenwall bound, stable direction: the fast kernel e^{1/(2z)} falls with z, growth e^{4.4}). Both start
from the same function, so the question is whether the two end values are one value.

Let R_out = (region between gamma' and [0, u*]) intersected with |z| >= s0. R_out is a closed topological disc, with
boundary: the arc |z| = s0, 0 <= arg <= alpha_z (B5(1)/B8 data); the ray piece s0 e^{i alpha} .. r1 e^{i alpha}; the spiral
(F'); the real segment [s0, u*] (H2). The ODE is analytic where the state is in the polydisc (|C-1| < 1/2, z != 0, and the
Jacobian sups' polydisc 0.01). So Y+ continues from the arc into R_out along each path as long as W stays in that ball.
(M) <=> Y+ exists on all of R_out with W in the ball. Then single-valuedness is free (R_out simply connected, analytic
ODE) and the two end values coincide. The only content is the existence of the continuation, i.e. no escape of W from
the ball somewhere in the interior. A point that matters: simple connectivity alone gives nothing, because the
singularities of Y+ are movable (poles/blow up of the state, loss of invertibility of C or D).

## Why the obvious routes fail (from the reviews)

1. Groenwall along rays from the arc: the fast kernel grows along a spiral by e^{(1/s0 - 1/u*)/2} = e^{5..20} (ordered
   pairs), and conjugating the fast and slow rows by z^Lambda costs e^{2 theta Im lambda}: G ~ 10^3 and the budget
   ln(0.01/(x_B5 eps)) is 47..55 at L0. So at L0 a crude Groenwall bound is not enough for the real n range. But it IS
   enough once n is large: G x eps <= radius needs only n >= n1 with G finite and n-free.
2. Maximum principle on the transfer matrix over R_out^2: fails (unordered pairs, growth e^{75}).
3. A family of F' flows on a grid of spirals c: order 100 flows; too expensive.

## How I would do it: descend in n, hold with the maximum principle

For a fixed n the outer ODE has an analytic dependence on n. Let T be the set of n in [n0, n1] such that, for every
parameter p in the compact box K, Y+(.; p, n) continues analytically to a neighbourhood of R_out with
n|W_j| <= 2 x_j m_j (the ball, radius 2x; the polydisc condition is 2 x eps <= 0.01-ish).
 (a) n1 in T. A crude Groenwall bound along rays from the arc, with the nonlinear terms inside the ball: |W| <= G x_arc eps,
     G finite and independent of n >= n0 (monotone in eps, tau). Choose n1 with G x eps <= x.
 (b) Improvement: if n in T, each scalar component g_j = W_j / m_j (m_Phi = z, others 1; z != 0 on R_out, so g_j is
     analytic) satisfies the maximum principle on R_out. Its boundary is arc + ray piece + spiral + real segment, and on
     each the bound is proved without (M): arc and ray piece up to s0 by B5(1); spiral and ray by F' (Lemma C: bootstrap
     along gamma' only, in the ball where the field is analytic); real segment by H2 (Groenwall along the real axis).
     So |g_j| <= max(boundary bounds)/n < 2x_j/n: strict. The boundary bounds must be for the same Y+ and for every n in
     [n0, n1] with the same constants, and must not pass through R_out.
 (c) T open in [n0, n1]: at n_c in T the bound is strict (<= x, ball is 2x), and Y+ depends continuously on (z, n), so
     for n near n_c the continuation exists on R_out with |W| < 2x. Needs joint continuity of Y+ in (z, n) on a
     neighbourhood of R_out, uniformly in p in K (K compact). The ODE has a stiff row (rate ~ n); continuity at a fixed n
     is nonetheless a finite-time statement, so stiffness enters only through constants at the n_c.
 (d) T closed: n_k -> n_c, n_k in T: the Y+(.; n_k) are uniformly bounded (inside 2x), so a limit continuation exists
     (continuation theorem along every path; analytic functions with uniform bound form a normal family).
 (e) Connectedness of [n0, n1]: T = [n0, n1].

What I would need to hold as inputs: (N) joint continuity of Y+ in (x, n) up to the arc (this follows from analytic
dependence of the ODE solution on (n) once the starting data at x = 0 — a regular singular point — are analytic in 1/n,
or from B8's contraction, which is uniform in n); (S1) the crude G.

## What I would check specially (my attack list)

- Is the boundary a closed curve with each piece covered? Specifically the ray piece s0..r1 on arg z = alpha_z: B5(1)'s
  W+(Z_e) has only |z| <= Z cos kappa on that ray, so the part beyond s0 must be covered by F'.
- Do F' and H2 each bound W for every n in [n0, n1] with a bootstrap start at the arc/ray start that does not itself
  assume the continuation inside R_out? And is each x the same for all n (monotone-in-eps constants)?
- The weight m_Phi = |z|: g = W_Phi/z, analytic as long as z != 0. Fine on R_out (|z| >= s0). Also weights per harmonic:
  the maximum principle is per scalar.
- Continuity up to the real segment: the real segment is on the edge of the B8 sector (arg x = 0) and of lemma S's D.
  The ODE and Y+ are analytic across the real axis for z > 0 (the light-cone disc is at z = 1/n), so only the data
  (Z_in on D) matter: D's edge on the real axis is |z| <= R+ = r_p^2 (> u*). Z_in is lemma S's analytic function on D
  (open set), D contains the real axis up to R+; so W is analytic on a neighbourhood. Check: u* < R_+/sqrt2 = 0.01366
  (lemma S's edge) in the chains.
- The b-mode: theta slaved, rate n: along a spiral going OUTWARD |z| grows, (t/z)^{(n+1)/2} decays. But the spiral
  has |z| decreasing along parts of gamma' read from z0 to u*? gamma' is monotone in |z| in the direction of travel
  (r1 -> u*, |z| = u* e^{-c theta} grows as theta falls). Also the ray z0 -> r1 grows. OK. For a crude Groenwall along
  RAYS from the arc to points of R_out the radial direction is outward: stable for the b-mode, as well. But a point
  of R_out reached by a ray from the arc has to be reached by a path along which |z| does not decrease: radial rays.
- Does the bound on R_out hold for the Phi component with the fast kernel along rays? A ray at angle phi has
  Re(-1/(2z)) increasing: growth e^{cos(phi)(1/s0 - 1/|z|)/2}. For phi >= pi/2 it decays (cos<0). Fine as an estimate.
- In (c)/(d), p-uniformity and n as a real parameter: the ODE is analytic in n, but "Y+ = centre regular, c(0) = c^K(0)"
  where c^K depends on n through the truncated series (K = 4): the normalisation c(0) = c^K(0) is analytic in 1/n.
- The cut at the end: T defined with the strict improvement. If F'/H2 hold only for n >= n0, T must be a subset of [n0, n1].
  n0 itself is in T if closedness gives it. OK.
- Hypothesis of the max principle: g_j continuous on the closure, analytic inside. Inside the ball the field is analytic
  in z where |C-1| < 1/2: the continuation exists by the ODE theorem, not by the bound.

## What I would compute for (S1)

Along each ray from the arc point s0 e^{i phi} (phi in [0, alpha_z]) to the outer edge of R_out, the linear estimate of W
with the Jacobian of the P, Phi, C rows over the ball, row sums of its block form: kernel for Phi: e^{(1/t - 1/z)/2} (growth
as above), P: Phi/(2t) integrated, C: [C(E0 + theta)]/2. b-mode by its kernel (t/z)^{(n+1)/2} <= 1 radially, so its row
contributes only 2/(n+1) sup |t g| (Lemma 5). G = the largest of the resolvent over the ball for n >= n0; to be certified
in arb with the nonlinear terms in the ball (the Jacobian sup over the ball covers the nonlinear difference by the mean
value theorem).
