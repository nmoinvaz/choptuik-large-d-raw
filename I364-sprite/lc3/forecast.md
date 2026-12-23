# Forecast, #364 Lemma LC(3), written 2026-12-23 00:45 UTC, before any M = 3 closure run

Inputs known at this time: B8(3) arc closes from ln n = 15 with d0 = 0 and with d0 = 6.1e7 (b8m3_scan json); M = 1 LC arc
closes at ln n = 40 to 50 with d0 = 3.59e6, h_c = 3.6e6, r4 (explicit rho_4 part) = 1.90e5, formal |c_5(0)|_1 = 1.23e5;
series |c_5(0)|_1 at M = 3 = 7.46e5 (task text; recomputed below by b8m3_review_c5.py).

| quantity | forecast | range |
|---|---|---|
| |c_5(0)|_1, M = 3 over M = 1 | 6.1 | 5.5 to 6.5 |
| r4 at M = 3 (explicit rho_4 part, ratio to c_5 as at M = 1: 1.55) | 1.2e6 | 0.9e6 to 2e6 |
| d0 certified at M = 3 (large ln n) | 2.2e7 (linear in c_5) | 8e6 to 8e7 |
| smallest ln n, arc, at which LC(3) closes (P(h) < h) | 22 | 15 to 45 |
| h_c on the disc (bands N0, Na) | 2e7 | 5e6 to 8e7 |
| d0 <= 6.1e7 | holds | fails only if the V-S-c loop gain is > 3x M = 1's |
| exponents at x = 1 of the four components | (n-1)/2 + O(1), Re all > 0, spread < 1 (non-resonant) | spread up to 5 |
| N_L | about (n0-1)/2 (1 - 2.56 * 0.025) - eta_L: > 1e8 at ln n = 22 | positive |
| --lip contraction, theta at the smallest ln n | 0.5 | 0.2 to 0.95 |
| time: atoms 1 s, one closure 2 to 6 min, --lip 5 to 20 min | | |
| step of 13.2/13.3 that needs a matrix form | none: every bound is in the l1 operator norm; only the atoms, ||Omega|| = 3|omega|, |2F|_1 change | N_L's eta_L, and "c^K(1) = delta" at M = 3 to check |
| independent d0 check (item 5): bound / series value | 10 to 30 at M = 3 (M = 1: 3.59e6 / 1.21e5 = 29.7) | 5 to 100 |
