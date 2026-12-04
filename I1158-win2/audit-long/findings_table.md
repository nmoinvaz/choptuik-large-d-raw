| file | main, flint | 4d24b2c6 | main, `--la=numpy` | cause |
|---|---|---|---|---|
| `logs/A_M_box_M5_1e-12a.log` | differs 55/118 rel 0.66 13 struct | differs 51/118 rel 0.018 8 struct | differs 56/118 rel 0.64 13 struct | P+L: stored run stops at arc step 650 (3e-11) or 800 (1e-12a, 1e-12b) of 863 (new: arc to its end, then the real leg); three new report lines `leg: N steps rejected` shift the line-by-line comparison of every run at main, so its 0.5 to 1 is not the numeric size, the matched lines below are; t, h, state radius equal on 116 of 116 lines; derivative radius equal on 73, max 13% (numpy mode 1.8%) |
| `logs/A_M_box_M5_1e-12b.log` | differs 55/118 rel 0.66 13 struct | differs 51/118 rel 0.018 8 struct | differs 56/118 rel 0.64 13 struct | P+L: as 1e-12a; state radius 115 of 116 equal (one line 0.16%, flint only) |
| `logs/A_M_box_M5_3e-11.log` | differs 54/112 rel 0.51 19 struct | differs 53/112 rel 0.049 14 struct | differs 57/112 rel 0.51 19 struct | P+L: stored run stops at arc step 650 (3e-11) or 800 (1e-12a, 1e-12b) of 863 (new: arc to its end, then the real leg); three new report lines `leg: N steps rejected` shift the line-by-line comparison of every run at main, so its 0.5 to 1 is not the numeric size, the matched lines below are; 110 lines; state radius 109 equal (one line 0.77%, numpy mode 0.37%); derivative radius equal on 74, max 9.6% (numpy 71, 4.9%) |
| `logs/A_M2_box_M5_1e-10_mut_w0.log` | differs 62/126 rel 1 10 struct | differs 55/126 rel 0.094 1 struct | differs 60/126 rel 1 10 struct | L: stored run complete (122 progress lines; the three new `steps rejected` lines shift the line comparison); V(X) radius equal on 122 of 122; V0 radius equal on 89, max 10%; W radius on 70, max 12% (numpy: 100, 9.4%; 72, 5.8%) |
| `logs/A_M2_d2check_M5_1e-10_mut_w0.log` | differs 7/7 rel 0.83 | differs 7/7 rel 0.17 | differs 7/7 rel 0.83 | L: midpoint form fails (exit 1), as the stored log says; ratio 0.152 stored, 0.159 new |
| `logs/A_M2_d2mid_M5_1e-10_mut_w0.log` | differs 19/20 rel 0.85 | differs 19/20 rel 0.4 | differs 19/20 rel 0.85 | L: enclosure digits; verdict lines unchanged |
| `logs/A_M2_krawczyk_M5_1e-10_mut_w0.log` | differs 16/23 rel 0.32 1 struct | differs 15/23 rel 0.29 1 struct | differs 15/23 rel 0.29 1 struct | L: interval endpoints in the 13th digit (radius 5.58e-13 against 5.44e-13); verdict unchanged |
| `logs/A_M2_box_M5_1e-10_mut_chart.log` | differs 63/126 rel 1 10 struct | differs 59/126 rel 0.19 1 struct | differs 62/126 rel 1 10 struct | L: as w0; V0 89, max 10%; W 67, max 9.8% (numpy: V(X) 121 of 122, V0 100, W 67 max 19%) |
| `logs/A_M2_d2check_M5_1e-10_mut_chart.log` | differs 7/7 rel 0.34 | differs 7/7 rel 0.3 | differs 7/7 rel 0.34 | L: midpoint form fails (exit 1), as stored |
| `logs/A_M2_d2mid_M5_1e-10_mut_chart.log` | differs 19/20 rel 0.85 | differs 18/20 rel 0.55 | differs 19/20 rel 0.85 | L: as w0 |
| `logs/A_M2_krawczyk_M5_1e-10_mut_chart.log` | differs 17/23 rel 0.32 1 struct | differs 16/23 rel 0.29 1 struct | differs 16/23 rel 0.29 1 struct | L: as w0 |
| `b3_outer_M3_K100.log` | equal | equal | equal | E: no result digit in it (order, run time), structural controls fire |
| `b3_outer_M3_K100.json` | equal | equal | equal | E: bit-identical at --prec=512 in all three runs |
| `trunc_hier_M5.log` | equal | equal | equal | E |
| `trunc_hier_M5_K13_J500_w1.0000.json` | differs 1/42 rel 0 1 struct | differs 1/42 rel 0 1 struct | differs 1/42 rel 0 1 struct | K: one new key, `dps`; the other 41 leaves are equal |
| `trunc_hier_M5_cut.log` | equal | equal | equal | E: every stored line is in the new log |
| `lemma6b1_runs/rows.log` | equal | equal | equal | E: 11 rows, 171 lines |
| `lemmas_M_runs/cover_M3_cert_ray.log` | differs 6/13 rel 0.71 2 struct | differs 6/13 rel 0.71 2 struct | differs 6/13 rel 0.71 2 struct | R: stored is a resumed run (row 6, set radius 7.49e-09 reloaded, radii +1%); the new log equals dh370's F3 log line for line |
| `lemmas_M_runs/cover_M3_cert_row11.log` | differs 6/12 rel 0.036 | differs 6/12 rel 0.036 | differs 6/12 rel 0.036 | R: row 11 starts from the stored ray.json (resumed); radii 5.1e-07 against 5.0e-07; equals F3's row 11 line for line |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log` | differs 22/25 rel 0 22 struct | differs 22/25 rel 0 22 struct | differs 22/25 rel 0 22 struct | L: lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json` | differs 8/18 rel 0.81 5 struct | differs 8/18 rel 0.049 5 struct | differs 8/18 rel 0.049 5 struct | L+K: new keys lohner_order, x_box; enclosure radii and rho6a move; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_B.json` | differs 724/733 rel 0.39 | differs 728/733 rel 1 | differs 728/733 rel 1 | L: B matrix: 724 of 733 leaves differ in flint mode, 728 in numpy mode; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.3.log` | differs 25/27 rel 0.0013 24 struct | differs 25/27 rel 0.0013 24 struct | differs 25/27 rel 0.0013 24 struct | L: lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.log` | differs 3/6 rel 0.24 | differs 3/6 rel 0.24 | differs 3/6 rel 0.24 | L: lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json` | differs 12/22 rel 0.17 9 struct | differs 12/22 rel 0.075 9 struct | differs 12/22 rel 0.075 9 struct | L+K: new keys lohner_order, x_box; enclosure radii and rho6a move; numpy mode = 4d24b2c6 |
| `lemmas_M_runs/cover_M3_ray.log` | equal | equal | equal | E |
| `lemma6b1_runs_M3/ray.json` | differs 246/414 rel 0.05 5 struct | differs 26/414 rel 0.035 5 struct | differs 26/414 rel 0.035 5 struct | L: flint 242 more leaves than numpy mode (start sets, radii of the legs 1e-7); numpy mode = 4d24b2c6 |
| `lemma6b1_runs_M3/ray_partial.json` | differs 246/414 rel 0.05 5 struct | differs 26/414 rel 0.035 5 struct | differs 26/414 rel 0.035 5 struct | L: as ray.json |
| `lemmas_M_runs/cover_M3_row11_h1e-9_hullrestart.log` | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | P: same run as cover_M3_row11.log |
| `lemmas_M_runs/cover_M3_row11.log` | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | differs 14/7 rel 0 14 struct | P: stored stops after disc 6 (1090 s); its 7 lines are equal to the printed digits; new: disc 7 fails, then RuntimeError (step size underflow), exit 1 |
| `lemmas_M_runs/cover_M3_ray_h1e-8.log` | equal | equal | equal | E |
| `lemmas_M_runs/cover_M3_row11_h1e-8_hullrestart.log` | differs 14/5 rel 0 14 struct | differs 14/5 rel 0 14 struct | differs 14/5 rel 0 14 struct | P: as cover_M3_row11.log, at h = 1e-8 |
| `lemma6b1_runs_M3/ray_h1e-8.json` | differs 247/414 rel 0.056 5 struct | differs 23/414 rel 0.028 5 struct | differs 23/414 rel 0.028 5 struct | L: as ray.json |
| `lemma6b1_runs_M3/ray_partial_h1e-8.json` | differs 247/414 rel 0.056 5 struct | differs 23/414 rel 0.028 5 struct | differs 23/414 rel 0.028 5 struct | L: as ray.json |
