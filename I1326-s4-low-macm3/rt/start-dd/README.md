# Starts for rtshoot from the series states (M 96, nodes 0.07,0.2,...,0.9)

Made in double-double on a g320 input, lapse top 0.99, 8 points of t per grid angle (branch wip/i1326-s4-conv, 0f5a90540).
"Constraint" is the largest |omega_3^+ - its value from the node constraint| over the nodes (rt_map_constraint.py).

| file | D | floor | harmonics kept | rays between angles | constraint | what limits it |
|---|---|---|---|---|---|---|
| 9.rts | 9 | 7.6e-7 | 14 | 1.0e-8 | 2.8e-5 | not the line sampling, and more angles make it worse: constraint 2.8e-5 at 320 angles, 1.5e-4 at 384 (floor/D9_g384_dd_over8.rts, floor 6.8e-6); series_to_grid.py makes the input in float64 (not tested as the cause) |
| 10.rts | 10 | 1.8e-8 | 17 | 9.4e-11 | 2.4e-7 | the cut at harmonic 17 (0..10: 3.9e-8) |
| 11.rts | 11 | 1.1e-9 | 19 | 3.2e-12 | 9.2e-9 | rtshoot's solved M48/11.rts is within 3.6e-9 in every unknown (a check of the state at this Delta, not of Delta) |

No D 8.5 file: with 16 points per angle (floor/D8.5_g320_dd_over16.rts) the floor is 2.8e-3 and the constraint 6.7e-2, and the line sampling is not the cause (16 to 32 points moves 2.7e-9). *.A.npz are inputs, old/ holds faulty files.

RT's agreement with the series at D 9 to 16 is no independent check of Delta: rtshoot keeps the Delta of its start there (t5: a kick of 2.5e-6 at D 11 did not come back). It does check the state at a given Delta.
