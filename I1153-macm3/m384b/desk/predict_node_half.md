# #1153 node-halving remedy: predictions and rules (written before any computation)

Order: t5, 2026-12-10 07:46 UTC. Desk work, no solve, nice 10, stop by 10:30 UTC.

## Definitions
- Series of the M 320 states: Solver.series(zh, zl, 0, True), scaled coefficients S[k] (field p m a c, theta), t = x0/sigma, x0 = nodes[0].
- term_k = S[k] t^k. tail(t) = max over field, theta of |term_kc| / |sum|, kc = 100, sum = Horner(S, t) (per point).
  Also tail_n = max |term_kc| / max_theta |sum| of the same field (no division by a near-zero sum).
- ratio = (max_{k in 91..100} |term_k| / max_{k in 81..90} |term_k|)^(1/10) at the argmax (field, theta) (envelope, since terms oscillate).
- (b) is the same sum with t -> t/2.

## Predictions
(a) The M 320 states carry a tail that grows toward low D. Tail at x0 below 1e-10 at 3.028, rising monotonically as D falls; ratio rises with it.
    No number for 3.0155 beyond: ratio at 3.0155 above 0.8.
(b) Ratio at x0/2 = half the ratio at x0, within 10%, at every D. Tail at order 100 at x0/2 below 1e-20 at every D.
    REJECT the halved node as the remedy if the ratio at x0/2 is above 0.6 at 3.0155.
(c) Seed at M 384 for 3.016 and 3.0155 with a node added at x0/2: the idx-18 residual falls to 3.028's level, 1e-9 or below.
    REJECT if it stays above 1e-6.

## Controls (each can fail)
- C-a: Horner at t reproduces the stored state's node-0 block to the 3.028 residual level (series at x0 minus node 0), as series_pieces C0.
- C-b: planted series sum_k (t/rho)^k with known rho through the same Horner/ratio code returns ratio = t/rho within 1e-6; a mutated
  ratio (rho x 2) must differ.
- C-c: Horner at t/2 against the direct sum of the coefficients in mpmath at the same point, relative 1e-12.
