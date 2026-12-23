# Forecast for #364 H2 path balls (written 2026-12-23, after the first run of the recursion at t = 0.0045; see the note below)

Honest timing: I worked out the forecast below in my head before running the Volterra code, but I wrote it into this file only after
the first target (t = 0.0045) had printed. That run gave E_vol 12.68 and sum x_Phi 2.0e7. The forecast was:

- Gain cells along the path: gamma_FP, gamma_FF, gamma_FC within 1.0 to 1.1 of the sampled sector sups (the path is a subset of the sector).
- B5(1)(3) start data in balls: x_Phi 1.0 to 1.5 times the sampled 5.2e4 (Perron root 0.85 to 0.92).
- R_Phi 1.4 times (b5sups at Z = 0.0027 gave 1.45).
- Enclosed / sampled for sum x_Phi at the targets: 3 to 30 (a 10 % change in the gains moves E by about 1, e^1 = 2.7).
- Last two targets: sum x_Phi above 1e10.
Scored in REPORT.md.

# Forecast for the final production run (written before it starts, 2026-12-23 15:5x UTC)

- 12 targets in 3 processes at dh = 0.005, cellw = 0.02, 70 s each: about 5 minutes per process.
- The five J1_M3 targets: E_vol within +0.15 of the sampled values (12.58 to 18.85), sum x_Phi 1.1 to 1.3 times the sampled ones; the
  largest component x_Phi at 0.00855 about 3.2e9 to 4.1e9, below 1e10.
- Bridge: H2 closes at ln n = 82 with 4 targets at pad 1e-12 and 3 at pad 5e-8 (the previous try with 12 candidates gave 4 and 3).
- All controls pass; mutations exit 1.

# Scores (2026-12-23, after the runs)

First forecast (the five-line list at the top):
- gains within 1.0 to 1.1 of the sampled: right in size (path values are 0.94 to 1.0 of the sector sups, the cells add 1 to 6 %).
- start data x_Phi 1.0 to 1.5 times 5.2e4: right (5.44e4).
- R_Phi 1.4 times the sampled: wrong (64.0 against 67.2: the path misses the sector's worst corner; the 1.45 was at Z = 0.0027 in the sector).
- Sum x_Phi 3 to 30 times the sampled: WRONG, 0.86 to 1.06.
- Last two targets above 1e10: WRONG, 6.8e9 and 8.0e9 (x_Phi alone 2.7e9, 3.2e9).
Production forecast:
- 5 minutes per process: right (about 5 to 6 minutes with four processes).
- E_vol within +0.15 of the sampled: WRONG in sign, 0.06 to 0.20 below. Sum x_Phi 1.1 to 1.3 times: WRONG, 0.86 to 1.06.
- Largest x_Phi at 0.00855 3.2e9 to 4.1e9: right (3.2e9).
- Bridge 4 targets at pad 1e-12 and 3 at 5e-8 at ln n = 82: right. All controls pass, mutations exit 1: right.
