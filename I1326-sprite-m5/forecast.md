# Forecast, written 2026-12-22 23:29 UTC, before any M = 5 count at the second zero (#1326)

Method: growth_mp.py (acb Taylor stepper, python-flint 0.9.0), det of the whole 2N x 2N S (no Schur), argument principle
as growth_count.winding. Known good points first: M = 3 second zero roots; M = 5 known zero count.

Result (growth modes at the second zero, M = 5, solution's parity class, Re lam -0.5 to 8, |Im lam| < omega/2):
- count 3 (0, 1 and one real rate near 1.98) with probability 0.45; count 5 (the M = 3 pair persists) 0.45; other 0.10.
- real rate: 1.98 +- 0.1 (M = 3: 1.9783673).
- pair, if it persists: 2.4 +- 0.3, 1.2 +- 0.3 i (M = 3: 2.4376 + 1.1751i).
- opposite parity: 0 zeros, probability 0.8.
Pilot (`check 5` at the second zero, prec about 192 bits): the exact rates 0 and 1 are zeros to 1e-4 of the size between
them, probability 0.7. The loss is in the lateral jets (the e^{1/(2 xi^2)} amplification along the ray), not in the
determinant; a multiprecision jet with 192 bits should hold it.
Time: one lam costs 12 columns, about 3-4 min per complex point at 192 bits on one core, 1.5-2 min for a real one;
a half contour has about 35 points: about 40 min on 4 processes per parity class.

## Score (2026-12-23 01:35 UTC)
- Count: 4 in 0.5 < Re lam < 4 (1, the real rate, the pair), so the pair persists: the "5" branch (probability 0.45) held.
  Opposite parity 0: held (0.8).
- Real rate 2.0108571 against 1.98 +- 0.1: inside. Pair 2.1780 + 1.2093i against 2.4 +- 0.3, 1.2 +- 0.3: inside (Re off by 0.22).
- Pilot: |det S| at lam 0 and 1 is 1.5e-21 and 7.9e-22 of the size between: passed (forecast 0.7).
- Time: one complex lam took 3-5 min as forecast (K = 12 at 128 bits, 4 jobs on 8 cores); the odd count took 48 min on
  2 processes (32 points); the forecast of "about 40 min per class" on 4 processes held in core-minutes only.
- Missed: I forecast 192 bits; 128 bits was enough (S good to 1e-28, det to 7e-25 against 160 bits).
