# Forecast, written 2026-12-23 05:55 UTC, before any J1 constant is computed

1. Cap at M = 3 (first check): lemma S on the real segment only closes to r_p = 0.110, so u* <= r_p^2/sqrt(2) = 0.00856
   (not 0.0056, not 0.0125). Bar: 0.0080 to 0.0090.
2. Hand proof at M = 1, u* = 0.0092: the crude Groenwall label bound of B_chain 17.1 (0.409) carries the closing; no exact
   flow is needed for invertibility. The slow data and the ODE's epsilon parts add terms below 0.02 at ln n = 79.55.
   First step to fail, if any: the epsilon part of the fast diagonal at ln n = 66 (certified ell scaled from B5(1)), about
   eps/z1^2 times a Schwarz constant of 1e6. Bar: it passes at ln n >= 75 and fails below 70.
3. H2 (|Y^+- - Y_N| on the real segment): crude size needed about 1e-7 (the flow's response to the tube is linear, slope 1e5).
   B5(1) gives |W| <= 1e4/n on the real segment to z = 0.0085 and a Gronwall step gives e^-45 on [0.0085, 0.0092].
4. M = 3 with u* = 0.0085: ln n0(3) between 80 and 100 (levers: 115 at 0.0055, 66 at 0.0125, roughly ln n0 ~ c/u*).
