# forecast (2026-12-22 17:01 UTC)
dump of J at E=1 for ~82 stored solutions, 4 procs: 40 min (D 1000 alone ~100-200 s; fine-scan points 10-60 s).
Result: J, Jb json per D in ~/out1128l/jac. Expect max|F| 1e-70..1e-81 at each point.

# forecast 2 (17:13 UTC): M = 5 Newton homotopy at D 50 and D 120, pseudo-arclength, K 300, 126 digits
- J at M = 5 costs about 2x the M = 3 one: D 50 ~ 40 s, D 120 ~ 100 s (M = 3: 18 s and 22 s incl. fixed overhead).
- Path: s reaches 1 at D 50 within 150 steps (60% chance), else a turning point of s (30%), else stall (10%).
  Newton at D 50 would converge to max|F| <= 1e-60 only if the path reaches s = 1.
- Forecast of sigma_min n^3 at M = 5 (if converged): 0.1 to 10 (no basis for better).
resumed at 17:37 with quadratic predictor, tolc 1e-15 (chord needed 17+ iterations at 1e-30)
19:02 UTC: continuation with a Newton corrector and h up to 200 at D 50 from step 30 (s 0.9773): ds ~ (1 - s) means the path leaves along the weak direction (residual falls e^(-0.7 to -1.4 L)); forecast: |F| 1e-12 after L ~ 30
