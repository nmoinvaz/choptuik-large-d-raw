# Forecast, written before the K = 11 runs (from the K = 9, J = 800 phys run, split_K9_J800.log)

Written 2026-12-22 (see `date -u` in the commit log). Basis: nu = 3, 5, 7, 9 at J = 800.

| quantity at nu = 11, J = 800 | forecast | range | why |
|---|---|---|---|
| total form holds (gating) | yes | | section 10.7 result, same code |
| explicit form holds | no (M3/M2 > 1.25) | | it failed at nu = 5, 7, 9 (M3/M2 1.80, 1.62, 1.41) |
| C_2 (rule 3) | undefined | | follows from the line above |
| C_2(J), late form, M3^E / X-bar^late | 1.0e-3 to 1.4e-3 | 0.5e-3 to 3e-3 | 3.3e-4, 4.2e-4, 4.4e-4 at nu = 5, 7, 9 (saturating) |
| a_nu = M3' / X-bar^late | 8.7e-7 | 6e-7 to 1.2e-6 | 4.55e-7, 6.37e-7, 7.66e-7 at nu = 5, 7, 9, increments falling |
| interior Cr_eff (over X-bar) | 1.8e-18 | 1e-18 to 5e-18 | 5.4e-8, 2.1e-11, 6.0e-15: about 3.5 decades per step |
| interior Cr late | 7.3e-8 | 6e-8 to 9e-8 | 4.84e-8, 5.55e-8, 6.45e-8 |
| Cr late trend over nu = 5..11 | growing (s about 0.45) | s in 0.3 to 0.6 | s = 0.48 over the first three |
| Cr_eff <= 27.885 | within | | 5.4e-8 at the largest |
| f_out = max over [J/2, J) of \|outside\|/\|total\| | 210 | 180 to 260 | 115, 147, 182 |
| sum identity | worst sum/bar < 1e-4 | | 2e-6 to 4e-6 so far |
| time, K = 11, J = 800 | 7 min | 5 to 10 min | K = 9 took 203 s while another job ran |
| time, K = 11, J = 1600 | 14 min | 10 to 25 min | route3_tuned's 255 s at J = 1600 plus the parts |

J = 1600 forecast: where the explicit form fails at J = 800, if an O(1/j) part survives then M3^E(J = 1600) / M3^E(J = 800)
is about 2 at the same nu (rule 9). My forecast: between 1.3 and 2, since j|expl_j| was not flat at nu = 5, 7, 9 (windows
0.66/0.81, 0.45/0.66, 0.26/0.50).
