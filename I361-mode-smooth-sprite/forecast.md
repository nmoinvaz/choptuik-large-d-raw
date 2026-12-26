# Forecast (written 2026-12-26 02:35 UTC, before the run)
Run: conv.py zero first 46 0.05 3,7,13,17 --out=inf17.npz ; conv.py go inf17.npz 17:46:0.05:200,1000,2002,10000 --out=st
Time: about 5 minutes for both on one core under nice. Result: states st_17_46_D.npz for the four D, final |F| below 1e-12 at each.
Then mode_smooth_check.py cone: lambda_g = mean(1-c_x) near 1 - 7.4/n (0.9963 at D 2002), q = exp(-lambda_g T/2) = about 0.47 at T/2 = pi/omega = 0.75;
k0 = floor((n/2+0.1)/lambda_g): 1003 at D 2002 (1003.79).

# Score (2026-12-26 02:50 UTC)
- Time: forecast 5 minutes, actual about 1 minute (zero 2 s; go 6 s, 3 s, 2 s for D 1000, 2002, 10000). Better than forecast.
- States: |R| 8e-16 to 2e-15 at all four D: as forecast.
- lambda_g at D 2002: forecast 0.9963, got 0.996318: right. k0 1003: right.
- q: forecast 0.47 (I used T = 0.75, a wrong omega); got 0.4398 with omega = 3.8101, T = pi/omega = 0.8245. Wrong, my arithmetic.
- The first `conv.py go` call failed: the list "17:46:0.05:200,1000,..." needs M:J:rho:D for each D. Rerun one D per call.
