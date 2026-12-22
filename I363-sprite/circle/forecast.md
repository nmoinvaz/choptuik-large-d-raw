# Forecast (committed before any complex-amplitude solve; script solver/inner_stokes/complex_amp_forecast.py)
Time per tuned solve at M=3: ~15 s cold (13 residuals of 1.1 s), expect 3-5 s warm along a circle.
sup |S1| on |x|=R from the 22 stored sigma_k (data/complex_amp_forecast.csv): R=2: 6.3, R=5: 1.3e2, R=10: 6.3e4,
R=15: 4e7 (sum of 22 terms; law extension 9e7, so not converged), R=20: 1e10 (law 2e11; not converged).
Maximum at arg x = 5.47-5.57 rad (= -0.8 rad), i.e. on the side of conj(kappa*) (arg kappa* = 0.67): an arc, as in D_entire.md 7.1.
G = e^{-kbar x} S1 (kbar 0.893+0.55i): sup 1.3, 2.3, 8.9 at R=2, 5, 10 (arg ~ +2.0 to +2.4); R>=15 not forecastable (law-extended G blows up).
Expectation: closes for R=2,5 at least; M=3 solutions may fail near the arg of the max at R>=10 (large <F^2> = x/2 = 5-10).
