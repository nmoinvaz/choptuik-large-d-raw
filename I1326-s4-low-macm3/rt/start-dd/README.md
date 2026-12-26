# Starts for rtshoot from the series states (M 96, nodes 0.07,0.2,...,0.9)

Made in double-double on a g320 input, lapse top 0.99, 8 points of t per grid angle (branch wip/i1326-s4-conv, 0f5a90540).
"Constraint" is the largest |omega_3^+ - its value from the node constraint| over the nodes (rt_map_constraint.py).

| file | D | floor | harmonics kept | rays between angles | constraint | what limits it |
|---|---|---|---|---|---|---|
| 9.rts | 9 | 7.6e-7 | 14 | 1.0e-8 | 2.8e-5 | not settled: omega_3^+- differs by 2.4e-5 from the 192-angle map (grid study running) |
| 10.rts | 10 | 1.8e-8 | 17 | 9.4e-11 | 2.4e-7 | the cut at harmonic 17 (0..10: 3.9e-8) |
| 11.rts | 11 | 1.1e-9 | 19 | 3.2e-12 | 9.2e-9 | agrees with rtshoot's solved M48/11.rts to 3.6e-9 in every unknown |

No D 8.5 file yet. *.A.npz are inputs, old/ holds faulty files.
