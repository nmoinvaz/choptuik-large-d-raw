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

## Results (2026-12-03, dh610; the stored states listed in beta_scan.csv (M 256 to 384), D 3.04315 to 3.1; `beta_scan.py` at the checkout of wip/old-tasks-5, main 5617cb05)

Controls: `lowD_spectrum.py --selftest` exit 0 (planted beta recovered to 1e-4 relative or better; its control fires). The D 3.7 reproduction gave beta = 0.1265 at
the 21:35 window against LOW_D.md's 0.134: 5.6%, inside the 10% bar. Planted runs through the same fit and line code (`logs/controls_plant.log`):
a strip closing at D* reads "closing at D*" (D0 = 3.0431, ratio 0.001); a flat beta of 0.034 reads "neither rule" (ratio 1.0).
The shifted-window mutation (`--mutate=shift`, k 42:126) did not fire: it moves beta by 9e-4 against a window spread of 1.6e-3, because the spectrum is
close to a pure exponential (`logs/beta_scan_mutate.log`). It was a poor control, kept as a record; the two planted runs replace it.

Result (`beta_scan.csv`, `logs/beta_scan.log`): the prediction holds. beta(D) falls smoothly from 0.0503 at D 3.1 to 0.0338 at D 3.04315 (window 21:63, highest M),
ratio 0.673 (predicted 0.3 to 0.8). The line through the 11 points crosses zero at D0 = 2.93 (predicted below 3.035), far from D* = 3.04312. There is no
kink at D*. The M 320 and M 384 values at one D differ by up to 1.5% (default window), the three windows by up to 3%.
Unplanned: beta / sqrt(D - 3) is 0.1591 to 0.1629 over the whole range (spread 2.4% of the mean), and beta ~ (D - 3)^0.47 (0.45 to 0.47 over the windows); 11 points over
a factor 1.5 in sqrt(D - 3), so this is a regularity to test, not a law.
Discrepancy (reported, not fixed): |F_1| of our states is 158.8 at D 3.05 and 169.4 at D 3.04315, against 437 at D 3.046 in notes/LOW_D.md 2's table, which is
Ecker et al.'s field (their row is marked indicative). With our states q (|F_1| ~ (D - 3)^-q) is 0.81 between 3.7 and 3.1 and falls from 0.59 to 0.43 between 3.09 and D*,
against LOW_D.md's 0.93 and 1.09.

| file | holds |
|---|---|
| `beta_scan.py`, `plot_beta.py` | the scan (with `--mutate=shift`, `--plant=closing|flat`) and the graph |
| `beta_scan.csv` | beta, |F_1|, F_3/F_1, Delta per state and window |
| `beta_scan_closing.csv`, `beta_scan_flat.csv`, `beta_scan_mutate.csv` | the planted and mutated runs |
| `beta_vs_D.svg` | the graph |
| `logs/` | the table, the controls, the mutation |
