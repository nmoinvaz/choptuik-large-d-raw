# Forecast, written 2026-12-23 22:45 UTC before any M = 3 computation of this task
Inputs read: n0_margin numbers (B3_scope 11), j1_close_M3_path.json (x_end of the real targets), j1_close_M3_h2.json.
- ln C_E(3), u* = 0.00855: 1/(2u*) = 58.48; (1 - mu_hi) ln u* = 5.89; ln||V^-1|| = 0.51; ln sum x_Phi(u*) = ln(3 to 4 x [x_F(t0 = 0.0062) = 6.0e7 (17.9) x bridge e^22.1 x about 5]) = 41.9 + 1.2.
  Forecast ln C_E = 108 (range 100 to 115). Set by e^(1/(2u*)) and by the bridge from the last target.
- margin of B7 (n0_margin): 10.3 (inv, outer 1e-9), 12.5 (Theorem A(3)'s box, outer 1e-10). The literal degree test fails (1.71 > 1).
- ln n0(3) = 120 (range 112 to 126). ln C7(3) = ln(5.3 x 2.18e-6 x C_E / (1 - eps)) = 97 (range 90 to 105).
- Lemma P(3): adjoint run 0.3 -> sqrt(u*) over complex X_C; steps ~ 1500 to 2500 (A(3) real box: 955 + 552 + 72 + the backward leg), 3 to 8 h per core if M = 1's cost per step scales with N^2 (13 vs 7 states) => the pilot decides.

## Scored (22:55 to 23:25 UTC)
- ln C_E: forecast 108 (100 to 115), got 113.37 (J1 chain, last target 0.0058); 87.46 with a path target at u*.
- margin: forecast 10.3 / 12.5, got 15.03 (ell bound x3 of the double value 0.8, 1 - 0.759 against 1/1.21 1.2, m_bd 0.84 of linear 0.2).
- ln n0: forecast 120 (112 to 126), got 128.4: 2.4 above the range. ln C7: forecast 97 (90 to 105), got 103.46: in range.
- Lemma P time: forecast 3 to 8 h per core, got 466 s (box run) + 75 s (adjoint): 20 to 50 times too pessimistic; the step cost does not scale with N^2 as assumed.
