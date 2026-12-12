# Forecast, D 3.0425, M 320, sigma 6.4070 (written 2026-12-12 12:16 UTC, before the main run; lane A, 10 threads)

Basis: D 3.043 M 320 on 8 threads took factor 4116 s, whole run 4358 s, max RSS 2.68 GB, 4 steps of 47 to 69 s. This
run has 10 threads and a 8-thread solve beside it (the earlier one had the machine to itself), so the factor is
kept at 4100 s. The coordinator's order put this state on lane B, last but one; it runs on lane A because lane A is
idle (its designed-chart states do not run in rii.py) and is moved off lane B's queue. Guard 0.5.
Sigma: ln lam linear in ln(D - 3) through D 3.044375 (6.331729148) and D 3.043 (6.386540763), slope -0.27384.

| quantity | forecast | range |
|---|---|---|
| factor seconds | 4100 s | 3300 to 6000 |
| peak memory (max RSS) | 2.7 GB | 2.2 to 3.5 |
| steps | 4 | 3 to 5 |
| seconds per step | 50 s | 35 to 100 |
| whole run | 4350 s | 3500 to 6300 |
| lam | 6.4070 | 6.4060 to 6.4080 |
