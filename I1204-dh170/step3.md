# #1204 step 3: which terms balance (a proposal, no derivation)

Status: *numerical evidence* for the term sizes below, *conjecture* for the reading drawn from them. Stage 3 found no collapse (README.md, criteria.md),
so there is no collapsed profile to derive an inner equation for, and no scaling is proposed. This note says which terms of the marching equations are of the same
order at the measured peaks, from the stored fields. `scripts/step3.py` produces the numbers and writes `scripts/step3.log`. t5 reviews it.

## The equations

With n = D − 2, ε = D − 3, G = (n − 1) c (a² − 1) = ε c (a² − 1), s = (n/2) c (p + m), ω = 2π/Δ:

```
x (x − c) p_x = −ω x p_θ + G p − c p + s
x (x + c) m_x = −ω x m_θ − G m + c m − s
2 x a_x       = a (p² + m²) + ε (a − a³)
x c_x         = G
```

At D = 3 exactly, G = 0 and the a-equation loses its cubic term. D enters only through ε a² (in G and in the a-equation) and through n = 1 + ε in s.

## What the stored fields give (HX chain D 3.2 to 3.033, LX chain D 3.2 to 3.031; the two agree to the digits quoted)

1. **a-equation at the peak of a − 1.** There a_x = 0, so the two non-derivative terms cancel: e = ε (a² − 1), with e = p² + m² at that point. The residual of 2 x a_x − a e − ε (a − a³) relative to a e is at most
   4.9e-8 over all 22 states, so the reading of the equation and of the stored fields is right. The controls change the equation and the residual becomes 1.0 in every row
   (`--mutate=drop3`, `--mutate=n2`: `step3_drop3.out`, `step3_n2.out`; exit 0 = the check can fail). The identity is a property of a peak, not a test of a scaling. What is measured is its size:
   ε (a² − 1) = e = 4.60 at D 3.031, and it grows as ε^−0.44 (a_pk 3.37 at ε 0.2 to 12.2 at ε 0.031, a_pk ~ ε^−0.71; slopes over ε 0.045 to 0.031, a fit spread, not a bound).
2. **p- and m-equations divided by c.** G/c = ε (a² − 1) at the |p| peak is 0.717 at ε 0.045 and 0.703 at ε 0.031 (slope ε^0.05), and at the |m| peak 0.831 and 0.800 (ε^0.10).
   So at the |p| and |m| peaks the term G p is of the order of the unit terms c p and s (the coefficient of s, (n/2) (1 + m/p), is near 1), and it does not grow as ε falls.
3. **Heights** (ε 0.045 to 0.033, `stage3.log`; end spread, the fit range over dropping the first or the last D, at most 0.004; HX against LX spread at most 0.002): |p| ε^−0.344, |m| ε^−0.333, a − 1 ε^−0.787, e ε^−0.601.
   The balance ε a_max² / e_max (global maxima of a and e, at different points) is 0.4145 at ε 0.05 and 0.3845 at ε 0.033, falling as ε^0.18. So ε a² and e do not yet scale alike (ε a_pk² ~ ε^−0.42 from a_pk ~ ε^−0.71, e ~ ε^−0.60),
   and the asymptotic ε a² ~ e at the a-peak that item 1 would suggest is not established.
4. **The pulses are not narrow** (D 3.033, M 384): w_θ is 1.49 rad for |p|, 1.00 for |m|, 2.03 for a − 1, 1.08 for e, and w_x / x_pk is 0.34, 0.65, 1.29, 0.26.
   The local width exponents still move over the range (|p|: w_x from ε^1.17 at the first pair to ε^0.81 at the last; w_θ between ε^0.07 and ε^0.21).

## Proposal

- The four fields peak at four places (θ_pk 1.15, −0.50, 0.31, 0.96; x_pk 0.0139, 0.0087, 0.0170, 0.0150 at D 3.033) and have four height exponents. Items 1 and 2 say that at the a-peak ε a² is 4.6 and growing,
  and at the |p| peak 0.70 and flat: the p- and a-equations are in different regimes at their own peaks. A collapse of each field by its own height and widths assumes one profile per field with one regime.
  This is a reason the single-profile test could fail even if an inner problem exists. It is a conjecture.
- If an inner problem exists, its parameter is ε a², not ε: leading order in a = ε^−1/2 α gives 2 x α_x = α (e − α²) + ε α, which closes only if α² is of the order of e, that is a ~ (e/ε)^1/2.
  With the measured e ~ ε^−0.60 this predicts a ~ ε^−0.80 against the measured a ~ ε^−0.71 (a − 1: −0.79). They differ by 0.09 and the exponents are not settled, so this stays a statement about which terms to keep.
- To settle it: carry c(x, θ) (the stored nodes give it at node x only; the march gives it between) and evaluate every term of the p- and m-equations (x (x ∓ c) p_x, ω x p_θ, G p, c p, s) at the four peaks for D 3.2 to 3.031.
  A sympy check of any proposed scaling is then a substitution into the four equations. Not done: no scaling is proposed.
- The asymptotic regime is probably not reached at ε ≥ 0.031: w_θ and w_x / x_pk are O(1), and the local exponents still move. A collapse, if it exists, may need ε an order of magnitude lower,
  and no state below D 3.031 has converged.
