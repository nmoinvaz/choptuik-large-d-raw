# Forecast (written 2026-12-26 17:4x UTC, before computing)

Most likely places for an error, with reasons:

1. Step 3 (near the tip). The mirror map (y, r) -> (-y, -r) swaps f_c and f_1 only if the sheets and the
   directions of integration of Theorem A are mirrored exactly; the expansion in 1/r has to hold up to |y| = 2 r^a
   where delta is exponentially small, and a bound on the absolute error of f does not control the relative error
   of delta there. The step from a fixed eta up to 2 r^a by the log derivative is where a gap is most likely.
2. Step 2 (formal exponent, Lemma 1). M has a pole at zeta = 0 and at z = 0; if some G_k carries a log or a
   1/zeta term, the end value is not a polynomial and the 'odd powers only' claim moves. Also the sign of the
   exponent (the phase runs as +pi L or -pi L) and the -5/4 +- 1/2 bookkeeping (arg z, arg zeta at the ends).

Numerical forecast: residues come out rational with the claimed parity; even powers in the fit of
no_echo_rates.csv are below 1e-20 relative to the odd ones at moderate t (the CSV has 240 digits);
gamma_1 from my own integration agrees with beta_1 = 0.91027 to about 3 digits at r ~ 50.
Verdict forecast: 'proved by hand' stands, with wording findings and one gap in step 3 uniformity.

## Score (18:05 UTC)

1. Step 3 as the likeliest place: half right. No wrong step there; the one gap is the uniform remainder of the inner
   expansion (the relative error of delta is fine, because the argument runs through M).
2. Lemma 1: wrong forecast. G_k is a polynomial and the end behavior is O(1/zeta) at every order (15 orders, exact);
   the exponent and the sign of -5/4 +- 1/2 are right.
Numbers: even coefficients at 5e-26 (t^0), 5e-22 (t^2), 8e-19 (t^4), 4e-16 (t^6): the first two within the forecast of
1e-20, the last two not (fit noise grows with the power). gamma_1: far better than forecast, 3e-6 from -beta_1 with
r <= 16 (the forecast was 3 digits at r ~ 50). Verdict: as forecast.
