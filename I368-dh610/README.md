# I368-dh610: how far from the real axis is the family's nearest singularity in tau, against D, through the sonic closing (#368 step 1)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/368 (assessment; this folder holds the one probe).
Estimator: `solver/inner_pert`-independent, `solver/lowD_spectrum.py`'s `decay` (the slope beta of -ln|F_k| against odd k, F = sqrt(D - 2) dp/dx
at x = 0), on the stored double-double states at M 320 and 384 from D 3.10 to D 3.04315 (hp/data/lowD_states, I945-win2/leg/states, I343-win2).
beta is the distance of the nearest singularity from the real tau axis, in units of theta = 2 pi tau / Delta.

## Written before the run (predictions and pass rules)

- **Estimator control (exists, must pass):** `python3 solver/lowD_spectrum.py --selftest` exits 0: planted e^(-beta k) with noise returns beta to 1%
  at beta = 0.3, 0.2, 0.12, and its control (a window fitted into a noise floor) must fire. The issue's bar is 5%.
- **Reproduction control:** on the D 3.7 double-double state (hp/data/lowD_states/highm15_D3.7000_M256.npz) the 21:35 fit must give beta within 10% of
  notes/LOW_D.md's 0.134 (f64 kc 47, same window). A reading outside 10% stops the probe.
- **Question:** is the sonic closing at D* = 3.04312 (notes/LOW_D.md 17) a closing of the tau-analyticity strip, i.e. does beta -> 0 at D*?
- **Prediction (beta stays finite through D*):** a straight line through beta(D) on 3.043 to 3.10 (common window k 21..63) crosses zero at
  D0 < 3.035, from LOW_D.md's own points (beta 0.134 at 3.7, 0.032 at 3.046 from Ecker et al.'s field) a line gives D0 near 2.84. And
  beta(3.04315) / beta(3.1) lies in [0.3, 0.8].
- **Falsified (the closing is the strip's):** D0 within 3.043 +- 0.003, or beta(3.04315) / beta(3.1) below 0.15.
- Spread over fit windows (default 9..khi, 21:35, 21:63) is a spread over fit choices, not an error bar; the M 320 and M 384 values at the same D give
  the truncation's effect.
