# Forecast (written 2026-12-25 07:40 UTC, before any bound was computed)

Plan: layer the scaled system by power j (2 x 2 blocks), plus one lumped layer for all j > J_big (J_big = 128).
Comparison matrix M_c: diagonal = log norm of the block over all theta, off-diagonal = block norms from
sums of moduli of the fields' harmonics (Fourier sums, valid for every theta). exp(pi/omega * M_c) bounds the
blocks of the true monodromy entrywise (cooperative comparison). Tail-from-head, head-from-tail, head-head second
order, and the |nu| > N harmonic cut come from one block exponential.

Solution 2 (centre_36_m131), head J = 80, theta harmonics N = 61 (even), allowed error 2e-8:

| quantity | forecast (range) |
|---|---|
| Perron root of M_c's head part | +25 (15 to 60), growth e^(pi/omega * root) about 1e8 (1e5 to 1e18) against the true |M| = 351 |
| tail log norm (j > 128) | negative, about -150 (-100 to -200) |
| bound of |M_th| (tail from head) at J = 80 | 1e-8 (1e-13 to 1e-3) |
| bound of |M_ht| (head from tail) | 1e-14 (1e-22 to 1e-8) |
| harmonic cut |nu| > 61 | 1e-10 (1e-16 to 1e-6) |
| total effective epsilon (balanced similarity) | 1e-9 |
| below 2e-8? | yes with 60 %; the likely failure is the head growth factor of the sums of moduli |

Must hold: every bound above the measured blocks 2.4e-8, 1.1e-11, 3.4e-15, 7.6e-19 (|M_ht| of sol. 1 at J0 = 40..64)
and 7.4e-8, 1.2e-9, 1.9e-11, 2.4e-13 (|M_th|). If the sums of moduli lose too much, the fallback is a larger head
(J = 100, 120) in the comparison only.

## Score (written 08:00 UTC, after the first runs)
- Sums of moduli with the cancellation-free majorants: head Perron +17.7 per unit theta, growth e^55 against the true 4443. Forecast "1e8" was wrong by many orders.
- Actual per-power sums of the computed fields: Perron +12.1, still e^38.
- Integral of the log norm of the actual matrices (J = 100, theta grid): 8.7 (growth 5900, true |M| = 4443). With power weights e^(a(theta) j), a_f = 0.3: bound e^(-0.3 (J+1) + 10.35) = 8.7e-7 at J = 80, 7e-9 at J = 96.
- Harmonic tail (norm of the entries beyond |nu| = N, per unit theta): 2e-4 (N=41), 1.7e-7 (61), 4.7e-9 (71), 1.3e-10 (81), 9e-14 (101).
  Times growth about 6e3 times pi: N = 61 gives 3e-3, far above 2e-8; N = 101 gives 2e-9.

## Forecast of the production run (08:12 UTC, before it)
Solution 2, centre_36_m131, exact block JM = 128, af = 0.3, B = 0.4, 1200 theta cells.
Test runs with 200 cells at J = 80 gave eps_th 2.5e-5 and (*) 4e-4; the weight slope is limited by the radius of convergence of the fields (decay 0.686 per power, so slope < 0.377).
Expect log10(eps_th) to fall by 0.13 per power: J = 96: 3e-8 to 3e-7, J = 104: 1e-9 to 1e-8, J = 112 and 120 below 1e-10.
The second-order head term eps_hh2 should stay about 10 to 20 times eps_th. So (*) below 2e-8 first at J about 104 to 112 for N = inf; the harmonic cut needs N >= 101 (eps_delta 8e-10 at J = 80).
Run time: about 12 minutes per J with 4 processes.
