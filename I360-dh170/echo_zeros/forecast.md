# Forecast (written 2026-12-23 13:02 UTC, before any run)

Start 2026-12-23 12:59 UTC; cap 2026-12-24 02:59 UTC.

| run | forecast time | forecast result |
|---|---|---|
| step 1 `refine 3 --iters=3` (second, Z1, Z2) | 5 to 15 min each, 1 process | second zero moves A and w/w_inf by < 1e-6 from the table (hier seed, radius 0.2). Z2 and Z1 start from radius-0.12 tuned values and move by 1e-7 to 1e-5; P(all three within the 1e-5 stop) 70% |
| box run, NTAY 28 NJAC 16, h 1e-12, w 1e-13 | 5 to 15 min | second zero passes (65%). Z1 passes (50%). Z2 passes only at a smaller h (35% at 1e-12, 60% at 1e-13), since A = 5 raises the Taylor amplitudes |
| H1 `lemma6_sector_M.py` over p +- 1e-6 | 5 to 15 min | ALL CHECKS PASS at the three zeros (75%) |
| H3 `lemma6_jump_M.py` | 3 to 15 min | rho_6a < 1 at the second zero (75%), Z1 (65%), Z2 (50%) |
| H2 `lemma6b1_cover_M.py` rows | 10 to 40 min per zero, 2 processes | every disc certifies at the second zero (65%); the Z2 design radii may fail on a row (45%) |
| frame test (6 runs) | 7 to 12 min per run | the certificate of record passes 6 of 6 with smallest margin > +0.2 (55% second, 45% Z1, 30% Z2) |

## H2 second zero (13:18 UTC)
Config rp 0.08, r0 0.07, g0 402, discs 115:24:70,65:12:60,45:8:50,36:6:50,27:4:50,0:2:50 (21 rows, 452 discs). Forecast: ray 3 min, rows 25 min, check PASS, c1check pass, mutate 0 discs certify. Risk: a disc at rows 1-10 fails (not probed).

Note 13:38 UTC: second zero refine stopped on an H step; the first covering and grid (centre off by 1.25e-11 in A, g 2.6e-12) were stopped and redone as tag e2b.

## H2 Z1 and Z2 (13:45 UTC)
Z1 rp 0.07, discs 115:24:70,65:12:60,45:8:50,36:6:50,28:4:50,0:2:50; Z2 rp 0.07, discs 115:24:70,85:12:60,60:10:60,45:6:50,28:4:50,0:2:50. g0 524, rows from |u| 527. Forecast: each covering 4 h process time, Z2 may fail a row in the unprobed rows 1-15 (A = 5). H2 for the second zero (e2b) ends about 17:30 UTC.

Z1 box (1e-12,1e-13) at 28/16 FAILS: margins -19736 / -8199 / +0.998 / +0.998 (Y Dgt radius 9.9e4, g radius 1.3e-23); Z2 point Dg radius 1.1e14. 13:50 UTC: grids for Z1 and Z2 stopped; lever point runs lev_ez1_a (36/20, 256 bit) and lev_ez1_b (28/16, 512 bit).

14:10 UTC lever found: start radius r0. Start-data eta_der (Cauchy bound of the derivatives, cauchy 1e-3): Z1 5.4e-5 at 0.0741 -> 3.0e-22 at 0.06; Z2 1173 -> 1.0e-14 at 0.06, 1.3e-36 at 0.05; e2b 5.1e-8 -> 3.1e-25 at 0.06. Dg radius at Z1/Z2 is driven by this bound. Added CERTIFY_M_R0 (certify_M.py). Forecast: at r0 = 0.06 Z1 and e2b pass at 28/16 in a box (1e-12, 1e-13); Z2 needs r0 = 0.05 and may still fail on the real leg (largest amplitude).

14:59 UTC: r0 does not cure the box failure. Z1 r0 0.06 (1e-12, 1e-13): margins -18782 / -8602 (Y Dgt radius 9.4e4); e2b default r0: -10118 / -3986. Cause: the real leg amplifies the box state radius 4.6e-11 -> 6.5e-6 (h = 1e-12), and the Jacobian enclosure radius follows (3.7e2 at t 0.75, 9.4e4 at the end). r0 0.06 cuts the point Dg radius 3.1e3 -> 1.6e-8 but not the box one. Forecast: the radius is linear in h, so h = 1e-17 gives Y Dgt radius ~1, h = 1e-18 ~0.1: e2b and Z1 pass at 1e-18 (w 1e-18), not at 1e-17. Z2 (point Dg radius at r0 0.05 pending) needs h 1e-19 or fails. Grids grid_e2b_s, grid_ez1_s, grid_ez2_s started (~35 min per box).
15:25 UTC e2b PASSES at (1e-17, 1e-18), default r0 0.0741, 28/16: margins +0.892 +0.961 +1.000 +1.000, Y Dgt radius 0.54 (forecast: pass at 1e-18 not 1e-17 -> half wrong; passes at 1e-17). Z1 fails -432/-801 at the same box because the centre g(p^) = 5e-16 (refine ended on an H step): re-refined as ez1b, ez2b (iters 2).

16:12 UTC e2b record box (1e-17, 1e-18): controls all as expected, recheck agrees (+0.892 +0.961), mutate rc 1, H3 rho_6a 0.04807 (forecast was missing). Frame test e2b (6 runs of review_1079/perturb_box.py, REVIEW_PERTURB=qr seeds 1-6, ~35 min each, one unit run in sequence, ends ~19:50 UTC). Forecast: 6 of 6 pass 75%; smallest of 24 margins > +0.2: 60% (clean smallest margin +0.892, but the smaller box (1e-18, 1e-18) already fails at -0.08, so the centre error of ~1e-18 sits near the box edge). Z1 (re-centred, ez1b) passes at (1e-17, 1e-18) 65%; Z2 (ez2b, r0 0.05) passes at (1e-18, 1e-18) 40%.
16:50 UTC Z1 (ez1b) PASSES at (1e-17, 1e-18): +0.781 +0.899 +0.998 +0.998 (forecast 65% pass: hit); controls ok, recheck ok, mutate rc 1, H3 rho_6a 0.04263. Z2 (ez2b, r0 0.05) fails at (1e-18,1e-18): -8577/-3787, Y Dgt radius 4.3e3, linear in h -> forecast pass at 1e-22 (50%) or 1e-23 (60%); the two boxes started 16:50.
18:07 UTC Z2 (ez2b r0 0.05) PASSES at (1e-23,1e-23): +0.904 +0.962 +1 +1 (Y Dgt 4.3e-2; at 1e-22 only +0.084, Y Dgt 0.46): forecast pass at 1e-23 60%: hit. controls ok, recheck ok, mutate rc 1. H0 (p +- 1e-9, second call): e2b N 98 contr 0.5286, ez1b N 101 0.6699, ez2b (r0 0.05) N 213 0.4336. Frame test e2b first 3 runs identical to clean margins. frame_ez1b started 18:07 (forecast 6/6 pass 65%).
18:40 UTC Z2 H3 rho_6a 0.06982 (rp 0.07, xia 0.058); partial and swap fail as expected. frame_ez2b started 18:40, forecast 6/6 pass 45% (margin +0.904 at 1e-23 but Y Dgt radius sensitive to frames).
19:46 UTC e2b: H2 covering PASS (rp 0.08), c1check ok, mutate sign 0 of 12, dropped tile (5,6) FAIL rc 3, droprow:0 FAIL rc 3, theorem_A_sets HOLD slack +1.000e-11 (mutate centre rc 1, selftest PASS). Frame test e2b 6/6 pass, all +0.892 (smallest margin), robust. Quick: sys selftest rc 0 (mutate rc 1), startcheck 3 rc 0 (mutate rc 1), crosscheck 3 at the three centres AGREE (7.1e-13, 1.6e-13, 2.3e-12; Z2 at r0 0.05: 8.2e-12; mutate rc 1). startcheck at r0 0.05 fails at 256 bits (file series rounding 8.7e-76 vs radius 9.5e-95), passes at CERTIFY_M_PREC=512 (4.7e-95 vs 9.5e-95), mutate rc 1.
19:52 UTC M=5 start-data pilot (second zero, p from raw I1272-mac-mp/m5/zero.json, box 1e-9) at r0 0.0622 and 0.05; units pilotb_m5_r*; forecast: contraction < 1 at both, eta_der large (1e0 or more) at 0.0622, small at 0.05; < 20 min.
21:10 UTC ez1 (Z1): covering PASS (27 rows, 710 discs), c1check true, mutate 0 of 23, drop rc 3, droprow rc 3, sets HOLD slack +9.992e-12, mutate centre rc 1, selftest PASS. frame_ez1b 6/6 pass, all +0.781.

## Scored 2026-12-23 23:10 UTC
| forecast | outcome | verdict |
|---|---|---|
| step 1: all three refine within 1e-5 of the table | moved 2.3e-7 to 5.0e-7 | hit |
| box (1e-12, 1e-13): second zero passes 65%, Z1 50%, Z2 only at smaller h | all three FAIL at 1e-12 (margins -1e4); records need 1e-17, 1e-17, 1e-23 | miss by 5 to 11 decades in h |
| H1 ALL CHECKS PASS at the three zeros (75%) | fails at the default rp 0.1 at all three (lemma S 1.2016, 21.98, 1.58e18); passes at rp 0.08, 0.07, 0.07 | miss at the default, hit after the rp change |
| H3 rho_6a < 1: 75%, 65%, 50% | 0.04807, 0.04263, 0.06982 | hit, all well below 1 |
| H2 covering about 4 h process time each | 4.7 h, 6.9 h, 8.4 h | right for the second, 1.7x and 2.1x low for Z1, Z2 |
| H2 every disc certifies at the second zero 65% | yes, with a radius table by row and rp 0.08 | hit |
| frame test 6/6 with smallest margin > +0.2: 55%, 45%, 30% | 6/6 at all three, smallest +0.892, +0.781, +0.904 | hit, Z2 beat its 30% |
| M = 5 pilot: contraction < 1 at r0 0.0622 and 0.05 | 0.0622 verifies (0.4356); 0.05 fails "fixed point not verified" | half wrong |
