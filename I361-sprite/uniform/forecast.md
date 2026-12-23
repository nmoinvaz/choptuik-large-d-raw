# Forecast (written 2026-12-23 04:20 UTC (sprite clock), before any proof or run)

K to prove: Part A: a nu-uniform bound X_nu <= A K^nu nu^-a with K about 8 to 12 (true growth 2.9; the 13x room is spent on
loose convolution constants, the weights |rho_j/rho_l| <= 1 and Lambda). K < 39 needs only that the constant-coefficient
majorant recursion has radius of convergence > 1/39. I expect K ~ 10 to close with the induction started at nu = 151.

Step I expect to break: (1) The head sum over j < 2 nu with weights <= 1 (|r_j - 1| Q_nu sums to c*nu, poly loss,
non-recursive so harmless) and bz_j terms ~ nu^2 X_m / j^3 at small j: if |r_j| factor is dropped, factorial growth.
With |r_j| kept it is O(1). (2) G_k: its generating function has a pole (G = tau Gamma / (1 - c_S tau Gamma)); closes only
if hypothesis A is small enough, which it is for K >= ~8 since gamma_k eps^k ~ K^-2.
Part B: the step I expect to fail is (2), "fixed-degree polynomial in 1/nu": the degree of beta in 1/nu grows with L0=c nu
(2 L0 + 3 factors), so B1, B2 are polynomials of growing degree; monotonicity in nu is lost, and the counting step
(<= 2l+3 factors X) with l up to c nu allows ~ 3 c nu tail factors. I expect Part B to NOT close as a proof; H1 at
L0 = c nu entering the table directly (item 3) is the fallback for nu > 251.
Time: --exact to nu = 253 about 526 s * (253/151)^2 * (N and bits growth ~1.7) ~ 40 min; nu = 501 several hours: likely
not reachable in the cap (4 processes max). Will run nu=253 and 301 and report 501 as not done unless time permits.

## Run forecast: --exact_hi 900 3200 301 (written 2026-12-23 04:20 UTC)
Timing test (N=720, prec 3000: nu=41 after 62 s; cost ~ nu^2.1 N prec^0.8): nu=253 after ~3700 s, nu=301 after ~5400 s (1.5 h).
nu = 501 would need N~1400, prec~5000: ~6 h: not run. Expected: spread_rel < 1e-60 at every nu, qerr_top small, |u_nu(1.5nu)| ~ 0.0925^nu x tiny.
Revision 04:25: exact_hi rate measured: nu=81 after 383 s, so nu=253 at ~5900 s and nu=301 at ~8800 s (exponent ~2.4, not 2.1).

## Run forecast: --table_crude 351 420 0 (written 04:47)
Measured: 81 orders at L0 = 300 took 66 s with two other jobs running. Cost ~ L0^2 nu^2.7: nu = 351 at L0 = 420 ~ 1.5 to 2 h.
Expected: closes (per step <= 0.00923, level share < 1e-3), as to 251.

## Run forecast: second --exact_hi 1000 3600 301 STEP=10 NRICH=22 (written 05:10)
Independent of the first run in table length, precision and number of fit points (the first run's spread column underflowed in float64 past nu = 90;
this run divides in arb). Same code otherwise. Expected: rows equal to double precision to the first run (exact_cmp < 1e-12), back_rel_l0 below 1e-20, ~3 h with load 5.

## Scoring (written after the runs; 05:55)
- K forecast 8 to 12 (Part A): proved K = 4.2 (the 13x room was not needed; the constants are much tighter than I expected: x_h = 1/K at the base).
- Step expected to break in A: the head sum with weights <= 1 (confirmed: uni_w1 fails) and the G pole (did not matter). Hit on the first, missed on the second.
- Part B forecast: fails at the fixed-degree polynomials (2). Wrong: the first failure is the template LEVEL (rate 2.35 < K) and then the B2 two-tail part (2^l); the
  polynomial structure survives per l.
- exact_hi: nu = 253 forecast 5900 s, took 3924 s; nu = 301 forecast 8800 s, took 5535 s (exponent in nu was 1.9, not 2.4, once the machine was less loaded).
- table_crude 351 420: forecast 1.5 to 2 h, took about 1 h; closes as forecast.
