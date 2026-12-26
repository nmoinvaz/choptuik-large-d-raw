F1 (2026-12-26 01:32): series walk of solution 4, a 0.08, J 200, 2 threads: D 22 24 26 28 30 reproduce t5's
2.5608361183, 2.4460494317, 2.3508575133, 2.2705906839, 2.2019596319 to 1e-8; 3 to 8 min a point.
F1 score (02:01): wrong for a 0.08. At D 22 J 200 gives 2.5624939732 and J 240 2.5608357160 (M 41); probe_a0.08/.
F2 (02:01): at a 0.07, J 200, D 22 to 30 reproduce t5's values to 1e-8, J step under 1e-7, 5 to 10 min a point.
F2 first point (02:06): right at D 22: 2.560836118329 (t5 2.5608361183), J step -2.4e-13, 284 s.
F3 (03:35, before either probe printed): D 13, M 33, J step from J 280 to 320. a 0.08: below 1e-5 in size,
since solution 3 used 0.08 lower down. a 0.06: smaller than 1e-4 but no forecast which is better; at D 22, 0.07 beat
0.08. About 8 min for both probes (two solves each at 1 thread). D 12, 11, 10: 15 to 40 min a point, J 500 or more.
F3 score (03:42): wrong. a 0.08: +9.8e-4; a 0.06: -2.9e-2. Both fail; larger a is better of the two.
F4 (03:53, before the J runs): D 13. a 0.09 and 0.1 do not solve (IL 2 too small), so only J can rise.
a 0.07 M 41 J 440 minus J 400: 3e-6 (from 5.7e-5, a factor 20 per 40). a 0.08 M 33 J 360 minus J 320: 5e-5.
The two a agree within 1e-6 once both J steps are below it. 5 to 6 min a solve at 1 thread.
F4 score (04:02): a 0.07 J step 400->440 1.3e-6 (said 3e-6); a 0.08 320->360 4.2e-5 (said 5e-5), 360->400 4.0e-7. Right.
F5 (04:02, walk at a 0.08): D 13 J 440 about 12 min, Delta 3.632026(1). D 12.5 J 440-480, D 12 J 480-520,
D 11 J 560-640, D 10 J 650-800; 15 to 35 min a point, six states by about 07:00. Delta at D 12 about 4.12, D 10 about 5.
Risk: at a 0.08 the solver's IL 2 is too small above some J (it was for a 0.09 at J 280).
F5 score (04:05): failed at the first solve. a 0.08 from the walk's predicted guess: "too large for IL 2". The probe at the same
a and J had solved from another start. Back to a 0.07, J 440 at D 13 (480 as the second J); about 15 min.
F6 (05:06): a 0.08 dropped (D 12: IL 2 overflow, wide build > 7 min for one M 41 J 440 solve, unfinished).
a 0.07: D 12 (M 33/41, J 520/560) 20 min, Delta 3.88(2), M step 9e-7. D 11.5, 11, 10.5, 10 (M 41/49) from J 560, 620, 680, 760:
32, 38, 45, 55 min; last about 08:30. M step 41->49 under 2e-7 down to D 10.
F6 score (05:38): D 12 J step at 560 is 1.8e-6, over (said 520/560 would do); load 20, solves 2-3x slower than said.
F7 (05:38): D 12 done 06:00. D 11 (M 33/41, J 680/720) 06:50, D 10 (J 800/840) 08:00, then M 49 at D 11 and D 10 by 09:15
if the load falls as t5 expects; later if not. D 12 Delta 3.89(2), D 11 4.2(1), D 10 4.7(2).

F8 (06:28 UTC). D 10 needs J about 920, not 800: the J at which the step falls under 1e-6 is about 360, 440, 525, 700 at D 14, 13, 12, 11. D 10 at J 920/960 recorded by 08:00, D 11 at M 49 by 08:00, D 10 at M 49 by 09:15. M step at D 10 above 1e-6 at M 41 (1.2e-6 at D 11, J 680).
F8 at 07:31: D 11 M 41 done 07:29 (J 800, not 760: J step 1.5e-6 at 760). D 10 M 41 J 920 done 07:21.
F9 (07:31 UTC). D 11 at M 49 J 800 by 08:30, Delta 4.1915290(5). D 10 at J 1040 and 1080 by 08:45, Delta 4.5888(5), J step under 1e-6.

F10 (08:15, new double-double build ladder_newton_dd, ae7351cab): D 10 triple, M33 J1200, M41 J1200, M41 J1400, one thread each, from the
old-build J920 state. 10 to 20 min. M41 J1400 Delta 4.5889316(1) (t5's J 1200 value is 4.588931600174), J step under 1e-7,
M step 33 to 41 about 3e-6, so it needs M 49. F9's D 11 score: 4.191527425298 at M 49 (said 4.1915290(5), 1.6e-6 high of it).

F12 (08:35): series D 9.5 (M33, M41 at J1600, M41 at J1800, 3 threads), then M 49. D 9 the same at J1900 and 2100.
D 9.5: Delta 4.824 +- 0.01, J step under 1e-8, M step 41 to 49 about -3e-7, 15 min for the triple and 15 for M 49.
D 9: J step under 1e-7, M step under 1e-6, 40 min.

F13 (10:40): D 8: M 33 at J 3200 about 55 min; J 3600 needed, maybe 4000; M 49 seed done about 14:30. D 7.5 needs J about 6000 and does not fit before 20:00.
Score F12 (D 9.5, D 9): D 9.5 Delta 4.8324073 (said 4.824 +- 0.01, right), M step -1.9e-7 (said -3e-7), J step -2.5e-9 (right); D 9 M step 41 to 49 -4.8e-7 (said under 1e-6, right), J step +7.3e-7 (said under 1e-7, wrong); time 75 min to D 9 at M 57 (said 40 for D 9, wrong).

F14 (10:41): D 8.5 M 57 step at J 2800: between -1e-9 and -1e-7 (D 9: -1.9e-10 after -4.8e-7; D 8.5 M 33 to 49 is -1.3e-4), so it passes 1e-6. About 50 min.
F15: converter floor at D 8.5 changes with the series' J and the lapse top (series near the cone converges slowly), not only with the grid.

F17 (12:54): D 8 M 57 J 3600 from M 49 J 3600: ends about 15:30, Delta = M 49's (5.843296011) -3e-6..+3e-6.
 Scored 14:27: F14: M step +1.4e-9 (wrong sign; passes as said). F17: ended 14:16 (early), M 57 - M 49 = +5.4e-8 (in range).
 F23 (14:31): D 8 M 33 J 4400 from J 4000: within 35 min; J step -8.6e-7 +- 1e-7, Delta = 5.843728290 +- 1e-7.
 F24 (14:31): D 8 M 49 J 4400 from M 49 J 3600: within 2.2 h; Delta = 5.843293500 +- 3e-7 (M 33's J shift from 3600, -2.51e-6, added).
 Scored 14:51: F23: 20 min; J step +3.5e-7 (wrong sign and size), Delta 5.843729504 (outside). F24's Delta, revised before its result with M 33's J shift -1.30e-6: 5.8432947.
 Scored 15:15: F24: within time (25 min, 43 min of solve); Delta 5.843296289, outside 5.8432935 +- 3e-7: M 49's J shift is +2.8e-7, not M 33's -2.5e-6.
 F28 (15:18): D 7.5 M 33 J 5000 from the cubic seed: within 75 min; Delta 6.30 to 6.32; peak under 2 GB.
 F29 (15:42): D 8 M 49 J 5000 from J 4400: within 75 min; J step from 4400 within +-6e-7; peak under 3 GB.
 F30 (15:43): D 8 M 57 J 5000 from J 3600: within 3 h; M step 49 to 57 at J 5000 below 2e-7; peak under 4 GB.
 Scored 16:25: F28: within time (40 min to 16:25 counted from 15:18 is 67 min; 75 allowed), peak 1.2 GB ok, Delta 6.322857 just above 6.30..6.32. F31: D 8 M 33 J 5000: within 40 min at a 0.07; the a 0.072 solve after it within 75 min; the two Deltas agree to 1e-6.
 F29 scored 16:50: 68 min, within; J step +5.2e-11, within; peak 2.4 GB.
 F30 scored 17:19: 96 min, within; M step 7.8e-9, within; peak 3.2 GB.
 F32 (17:19): D 7.5 M 33 J 6300 from J 5600: within 75 min; step from 5600 within +-6e-6. F33: D 7.5 M 49 J 5600: within 2.5 h; Delta 6.3222 to 6.3224; peak under 3 GB.
 F32 scored 18:09: 50 min, within; step -1.60e-5, outside +-6e-6.
 F34 (18:10): D 7.5 M 17 a 0.07 J 5000 and 5600: each within 30 min; step 5000 to 5600 between -1e-5 and -2e-5 (the drift comes back).
 F35 (18:11): D 7.5 M 49 J 5000 beside J 5600: within 3 h; J step 5000 to 5600 at M 49 near the M 33 one, -1e-5 to -2e-5.
 F32b (18:38): M 17 step 5000 to 5600 is -8.39e-3 (7.149956890700 -> 7.141567448776), 590 times the M 33 one: F34 wrong (too small). So F35 is withdrawn before the run: J step at M 49 below 1e-6.
 F33 scored 19:39: 2 h 19 min, within; Delta 6.3213, below 6.3222..6.3224; 2.9 GB, within. F31 a 0.072 part: not done after 2 h 39 min, outside 75 min.
 F31 closed 19:39: a 0.072 stopped on t5's order (useless start, (0.072/0.07)^5000 = 1e61; load keeps 61 powers, the rest zero). F36, before the run: D 7.5 M step 49 to 57 = +4e-8 (2e-8 to 1e-7), from +1.4e-9 at D 8.5 and +7.8e-9 at D 8; M 57 J 5000 within 3.5 h; peak under 3.5 GB.
 F35 scored 20:46: D 7.5 M 49 J step 5000 to 5600 = +1.04e-6, above the forecast's 1e-6 by 4 %. F37, before the run: M 57 J 5600 - J 5000 is below 3e-7 in size; ends within 3.5 h; peak under 3.5 GB.
 F36 scored 22:29: D 7.5 M step 49 to 57 at J 5000 = -1.155e-6 (6.321290236185 - 6.321291391240), forecast +4e-8: wrong in sign and size. M 57 J 5000 took 10173 s (within 3.5 h), 3.3 GB.
 F38 (22:30), before the run: D 7.5 M step 57 to 65 at J 5000 = -2e-8 (size 5e-9 to 1e-7); M 65 J 5000 from the M 57 J 5000 state ends within 3.5 h; peak under 4.5 GB.
 F37 scored 23:22: D 7.5 M 57 J 5600 - J 5000 = +2.312e-06, forecast below 3e-7 in size: outside. 9366 s.
 F37 also: peak 3.9 GB, forecast under 3.5 GB: outside.
 F38 not scored: M 65 J 5000 stopped on t5's order after 53 minutes, no value (D 7.5 is decided by the J step).
