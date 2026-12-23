# forecast (written 2026-12-22 22:5x UTC, before the kp=9 run of b8m3_review_direct.py)
- run: L = 15, 20; series to e^9 in exact Gaussian rationals + 50-digit evaluation at ~55 points per L. Time 8 to 25 min (kp=6 took 105 s for L=15, 34 points).
- result: every ratio < 1. Largest: b_hat ~0.1 (0.05 to 0.3), V ~0.01, S ~0.015, c ~0.07. At L=20 the ratios are not larger than at 15 (h/rho^5 weight scales alike).
- what would surprise me: any ratio above 0.5 (then the closure margin 0.95 hides a real defect), or kp=6 and kp=9 differing by more than 5%.
# scored (23:28 UTC)
- run time: kp=9 series for L=15,20 took about 19 min (forecast 8 to 25): in range.
- result: every ratio < 1 (yes). Largest: b_hat 0.113 at 15 and 0.247 at 20 (forecast 0.05 to 0.3: in range); V 0.0072 / 0.083 (forecast ~0.01: right at 15, 8x high at 20); S 0.013 / 0.152 (~0.015: right at 15, 10x high at 20); c 0.072 / 0.150 (~0.07: right at 15).
  My claim "ratios not larger at 20 than at 15" was wrong: they grow 6 to 11 x (h falls 10 x between 15 and 20), and saturate at ln n >= 30 (0.13, 0.24, 0.25, 0.15).
- kp=6 vs kp=9: agree to 4 digits (forecast: within 5%): right.
