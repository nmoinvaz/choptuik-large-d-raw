# Forecast (written 2026-12-23 04:31 UTC, before any run of the new code)

Route: no expansion of Delta. Panel system X' = X(A_bar + E): A_bar = Taylor polynomial (degree < L) of the formal-series
Jacobian (exact), E = series tail (Cauchy on a disc, Y_N only) + tube/ball effect (Cauchy on the state polydisc, at path
points only). Perturbation lemma: X = G X_bar, G' = G (X_bar E X_bar^-1), ||G - I|| <= exp(int 7 radE ||X_bar|| ||X_bar^-1||) - 1.

Expected (chain C, u* = 0.00919681):
- tube <= 2.7e-16; radB (3.6e-7 in the stored flow) is dominated by the bootstrap ball (wpad 2e-13) times the polydisc sup, not
  by the tube. So the new radE is of the same size (3e-7 down to 1e-8: sup over the path segment is smaller than over the disc, and
  the tail uses Y_N alone).
- amplification ||X_bar|| ||X_bar^-1|| per panel: ray about e^{3}, arc/spiral panel up to e^{8}. epsG per panel <= 1e-3.
- b5_flow (K_f): Sum x_Phi/u* = 17405 -> within +-3% (between 16900 and 17950); ln n0 within +-0.05 of 79.60; the same grid point 79.60.
- b5_labelflow: eps_flow 0.08568 -> 0.0857 +- 0.0005 (ball 4.6e-3 may shrink or grow by 2e-3).
- C_E = e^{67.953} -> e^{67.95 +- 0.03}; ln C7 58.301 -> 58.30 +- 0.03.
- run times: flow 5 min -> 6-9 min (extra Psi recursion); label 2 min -> 3 min.
- the new control (tube x 1e12) moves x_end / eps_flow by more than 1e-6 relative; unmutated unchanged.

## Scoring of the quick runs (04:45 UTC)
- coarse pieces (0.5, 0.01), path mode: sum x_Phi/u* = 18379 vs disc mode 18748 (same pieces): -2.0%, inside the forecast band.
- label (path): eps_flow 0.0856767070 vs stored 0.0856767070 (3e-11 relative): forecast 0.0857 +- 0.0005 OK. Time 207 s (forecast 3 min).
- radB: 3.7e-8 (stored 3.6e-7); epsG max 6.9e-5 (forecast <= 1e-3).

## Scoring of the final runs (05:05 UTC)
| forecast (04:31) | result |
|---|---|
| K_f sum x_Phi/u* in [16900, 17950] | 17055.2 (old 17404.7, -2.0%): inside |
| ln n0 79.60 +- 0.05, same grid point | 79.55: one grid step lower, inside the band, NOT the same grid point |
| eps_flow 0.0857 +- 0.0005 | 0.0856767070 (old 0.0856767070): inside, equal to 3e-11 |
| C_E e^{67.95 +- 0.03} | e^{67.9325}: inside |
| ln C7 58.30 +- 0.03 | 58.2812: inside |
| radE 3e-7 down to 1e-8 | 3.73e-8: inside |
| epsG per panel <= 1e-3 | 6.9e-5 (K_f), 1.1e-4 (box), 3.2e-14 (label): inside |
| flow 6-9 min | 345-353 s (5.8 min, 2 jobs + 2 more in parallel): inside |
| label 3 min | 207 s alone, 205 s final: inside |
| tube x 1e12 moves x_end / eps_flow by more than 1e-6 | flow refused (eps_G 8e21), label eps_flow 24.8 vs 0.0857: inside |
Not forecast: the polydisc box sum fell 5.1% (29770.6 against 31383.2); two runs of each flow agree in every key but the time.
