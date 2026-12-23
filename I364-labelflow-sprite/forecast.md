# forecast (written 2026-12-23 09:22 UTC, before the first long runs)
Run set A: j1_labelflow_M3.py --M=3, ustar in {0.0045, 0.0072, 0.0081, 0.00855}, z1 = 5.042898757493765e-4, point (box 0), rY 0.03, pp 256.
Time: ~300 panels x ~4 s = 20-25 min each, 4 in parallel on 8 cores.
Result: all four close at the point. ||R~|| about 0.62 (z1 start), ||(I+R~)^-1|| about 1.1, Sigma about 1.6 to 1.8 with the piece width 0.25 (true 1.62).
The tube is 1e-23 (eta ~ c |z|^12), so I expect the tube to contribute nothing. Risk: the domain test at u* = 0.00855 (U0 = 116.88 against 116.96)
and the disc of the series reaching U = 0 never; second risk: the piece-wise Taylor evaluation inflating Sigma by 2x or more at h = 6.
The double I + R~ lies in the balls (excess < 1e-7).
# score of the first forecast (10:53)
Time: right (about 16-17 min per run on 4 processes, not 20-25). Closing: right for the point at all five u* (after one correction: the first version
blew up at u* >= 0.0072 by the wrapping of the entrywise ball product, not by the tube; the product is now formed in the label variables). Sigma 1.6 to 1.8: Sigma over [z1, u*]
is 1.264, 1.373, 1.466, 1.538, 1.575 at u* = 0.0045 ... 0.00855 (true sup 1.62 is at s -> 0, below z1). The tube is 5.8e-17 at most: no contribution.
# forecast (10:53), box runs: u* = 0.00855, boxes 5e-7 and 7e-7, 17 min each. The radius of I + R~ is 6.7e5 x box (measured at 1e-12 .. 3e-7); 1e-6 gave
||(I+R~)^-1|| = 131, so rho > 1; I expect 5e-7 to close (inverse about 2) and 7e-7 to be the edge (inverse 5 to 20).
# score (11:10): 5e-7 closes (inverse 1.98), 7e-7 closes (inverse 3.70): better than forecast for 7e-7 (I expected the edge at 5e-7 to 7e-7); 1e-6 fails (131).
# forecast (11:10): boxes 8e-7 and 9e-7, 17 min: 8e-7 closes (inverse 8 to 20), 9e-7 is the edge or past it (inverse > 30).
# score (11:40): 8e-7 closes (inverse 6.4, rho 0.31), 9e-7 closes (inverse 16.9, rho 0.85), 1e-6 does not (131, 6.9): the edge is between 9e-7 and 1e-6, later than forecast
# (I expected 9e-7 at the edge or past it with an inverse > 30). The forecast of 8e-7 (inverse 8 to 20) was high: 6.4. Times: 17 min per run, as forecast.
