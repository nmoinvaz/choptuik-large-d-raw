# Forecast: gamma at D 3.00990625, M 320, 22-node state W32 (written 2026-12-15 before any check line)

Basis: my run at D 3.01078125 (`../d31078125_m320_h22/`, same recipe and build, 5691 plan steps; W32 has the same 22 nodes, 2431 tilted steps and 5691 plan steps; scored in its forecast.md): checks 35/27/26 s, stored 1.415e-27 (the walk's final was 2.46e-28), control 2.314e-4, Newton 7870 and 8047 s (1.38 to 1.41 s per plan step), factor 33755 s, pivots 2.85e-5..1.39e3, 4 iterations (267, 218, 173, 175 s), residual 9.5e-26, lam 8.79367774, wall 50751 s, 3.26 GB.
W32's walk final is |F| 3.61e-27 (an own-plan 2139 steps; the stored plan has 2431), 15x above W4's, so the checks and the Newton start are higher.
Rate: ln lam against ln(D-3) has slope -0.245 near D 3.027 and -0.189 near D 3.0108 (from lam 7.0198 at 3.03, 7.41443 at 3.024, 8.77931 at 3.010875, 8.79368 at 3.01078125); from the slope -0.186 at the mid of the last step, ln(D-3) falls by 0.08455 and ln lam rises by 0.0157, so lam = 8.7937 x 1.0159 = 8.9330 (t5's fit: 8.9332).

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 5e-27 | 1e-27 to 1e-25 | the walk's final 3.6e-27; W4's check was 5.7x its final |
| `stored` check | 5e-27 | 1e-27 to 1e-25 | same |
| `control` | 2.3e-4 | 1e-6 to 1e-3 | 2.314e-4 at W4 |
| check seconds, each | 30 | 15 to 90 | 26 to 35 s at W4 |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 1e-27 | 2e-28 to 1e-26 | W4: 4.38e-28 from 1.415e-27; this start is 3.5x higher |
| Newton max abs F after step 2 | 1e-27 | 1e-28 to 5e-27; P(each at most 1e-26) 0.8 | W4: 2.08e-27 (it rose: the noise level of the residual is about 1e-27) |
| Newton seconds per step | 8,000 | 6,500 to 9,800 | 1.40 s per plan step x 5691 |
| factor seconds | 34,000 | 27,000 to 42,000 | W4: 33,755 s |
| smallest / largest pivot | 3e-5 / 1.4e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | W4: 2.85e-5 / 1.39e3 |
| lam | 8.9333 | 8.9328 to 8.9342 | t5's 8.9329 to 8.9340 and my 8.9330 |
| gamma = 1/lam | 0.111941 | 0.111931 to 0.111949 | |
| iterations to tol 1e-15 | 4 | 4 to 7 | sigma is within 2e-4 of lam if the fit holds (W4's 7.8e-5 gave 4; D 3.010875's 3.1e-4 gave 4) |
| seconds per iteration | 230 | 170 to 330 | W4: 267, 218, 173, 175 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-26 to 1e-15 | 9.5e-26 at W4, 1.0e-22 at the D 3.010875 run |
| lam(after Newton) - lam(before), magnitude | 1e-20 | 1e-23 to 1e-17 | 3.0e-22 at W4, 3.2e-19 at D 3.010875 |
| max resident set | 3.4 GB | 2.5 to 4.2 | W4: 3.26 GB |
| whole run | 50,500 s (14 h) | 40,000 to 62,000 | W4: 50,751 s |
| exit code | 0 | P 0.9 | |
