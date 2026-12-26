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
