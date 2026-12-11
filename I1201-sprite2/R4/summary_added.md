### mm5's rerun (#1201, 2026-12-09), rows down to D 3.020

- cells: {'finite': 15, 'power': 0, 'undecided': 0} (finite / power / undecided of 15)
- verdict word: **finite**
- planted identification (model C), rate of the truth's class, per window: 0.05: F 1.00 P 0.93 Q 1.00; 0.1: F 1.00 P 1.00 Q 1.00; 0.2: F 1.00 P 1.00 Q 1.00; 0.4: F 1.00 P 1.00 Q 1.00; 0.7: F 1.00 P 1.00 Q 1.00
- Delta(3), F: 1.8617 to 1.9186 (spread over R, C, S x windows 0.05, 0.1; fit choices)
- Delta(3), Q: 1.8156 to 1.8521 (spread over R, C, S x windows 0.05, 0.1; fit choices)
- primary cell (C, 0.05): n 25; best K F 7, P 6 (p 0.0200), Q 5, L 5; LOO finite 20.2, power 1.56e+03; Delta(3.02, 3.01, 3) F 2.20330 2.06450 1.88742
- eps* (F vs P differ by >= 1e-5): R 0.05: 0.0168; R 0.1: 0.0182; C 0.05: 0.0190; C 0.1: 0.0200 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps); S 0.05: 0.0200 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps); S 0.1: 0.0200 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps)
- extra point at eps* = 0.0190 (D 3.0190), planted check: z >= 10 in F plants 0.00, P plants 1.00
- F refit at window 0.05, model C, from 100 planted F draws: planted selection bias (mean refit - plant) at D 3.02, 3.01, 3: -1.79e-05, -6.79e-04, -6.59e-02; estimator sd 9.1e-08, 1.3e-06, 3.9e-05
- window 0.05, one extra point of error 1e-6 identifies F, P, Q at >= 90 % where every grid point at or below eps_x = 0.0125 passes (D 3.013); rates: 0.0175: 1.00/0.98/1.00; 0.016: 1.00/0.94/1.00; 0.015: 1.00/0.72/1.00; 0.014: 1.00/0.64/1.00; 0.0125: 1.00/0.98/1.00; 0.01: 1.00/1.00/1.00; 0.0075: 1.00/1.00/1.00; 0.005: 1.00/1.00/1.00; 0.002: 1.00/1.00/1.00
- window 0.1, one extra point of error 1e-6 identifies F, P, Q at >= 90 % where every grid point at or below eps_x = 0.0175 passes (D 3.018); rates: 0.0175: 1.00/1.00/1.00; 0.015: 1.00/1.00/1.00; 0.0125: 1.00/1.00/1.00; 0.01: 1.00/1.00/1.00; 0.0075: 1.00/1.00/1.00; 0.005: 1.00/1.00/1.00; 0.002: 1.00/1.00/1.00

### today, rows down to D 3.01125

- cells: {'finite': 15, 'power': 0, 'undecided': 0} (finite / power / undecided of 15)
- verdict word: **finite**
- planted identification (model C), rate of the truth's class, per window: 0.05: F 1.00 P 1.00 Q 1.00; 0.1: F 1.00 P 1.00 Q 1.00; 0.2: F 1.00 P 1.00 Q 1.00; 0.4: F 1.00 P 1.00 Q 1.00; 0.7: F 1.00 P 1.00 Q 1.00
- Delta(3), F: 1.8619 to 1.9560 (spread over R, C, S x windows 0.05, 0.1; fit choices)
- Delta(3), Q: 1.8156 to 1.8667 (spread over R, C, S x windows 0.05, 0.1; fit choices)
- primary cell (C, 0.05): n 39; best K F 8, P 6 (p 0.0200), Q 5, L 6; LOO finite 12.7, power 5.19e+04; Delta(3.02, 3.01, 3) F 2.20330 2.06459 1.92696
- eps* (F vs P differ by >= 1e-5): R 0.05: 0.0111; R 0.1: 0.0112 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps); C 0.05: 0.0112 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps); C 0.1: 0.0112 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps); S 0.05: 0.0112 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps); S 0.1: 0.0112 (at the data's edge: the fits differ by >= 1e-5 at the smallest eps)
- extra point at eps* = 0.0112 (D 3.0112), planted check: z >= 10 in F plants 1.00, P plants 1.00
- F refit at window 0.05, model C, from 100 planted F draws: planted selection bias (mean refit - plant) at D 3.02, 3.01, 3: +2.98e-06, -1.27e-04, -6.14e-02; estimator sd 8.9e-08, 2.3e-06, 1.7e-04
- window 0.05, one extra point of error 1e-6 identifies F, P, Q at >= 90 % where every grid point at or below eps_x = 0.01 passes (D 3.010); rates: 0.01: 1.00/1.00/1.00; 0.009: 1.00/1.00/1.00; 0.008: 1.00/1.00/1.00; 0.0075: 1.00/1.00/1.00; 0.007: 1.00/1.00/1.00; 0.006: 1.00/1.00/1.00; 0.005: 1.00/1.00/1.00; 0.004: 1.00/1.00/1.00; 0.003: 1.00/1.00/1.00; 0.002: 1.00/1.00/1.00
- window 0.1, one extra point of error 1e-6 identifies F, P, Q at >= 90 % where every grid point at or below eps_x = 0.01 passes (D 3.010); rates: 0.01: 1.00/1.00/1.00; 0.009: 1.00/1.00/1.00; 0.008: 1.00/1.00/1.00; 0.0075: 1.00/1.00/1.00; 0.007: 1.00/1.00/1.00; 0.006: 1.00/1.00/1.00; 0.005: 1.00/1.00/1.00; 0.004: 1.00/1.00/1.00; 0.003: 1.00/1.00/1.00; 0.002: 1.00/1.00/1.00
