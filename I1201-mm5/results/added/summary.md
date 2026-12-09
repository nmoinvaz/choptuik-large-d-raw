### report (#1200), rows down to D 3.031

- cells: {'finite': 15, 'power': 0, 'undecided': 0} (finite / power / undecided of 15)
- verdict word: **undecided** (the majority class is finite; windows giving it: ['0.05', '0.1', '0.2', '0.4', '0.7']; planted identification below 0.9: {'0.05': {'F': 0.65, 'Q': 0.79}})
- planted identification (model C), rate of the truth's class, per window: 0.05: F 0.65 P 0.24 Q 0.79; 0.1: F 1.00 P 1.00 Q 1.00; 0.2: F 1.00 P 1.00 Q 1.00; 0.4: F 1.00 P 1.00 Q 1.00; 0.7: F 1.00 P 1.00 Q 1.00
- Delta(3), F: 1.8475 to 1.8733 (spread over R, C, S x windows 0.05, 0.1; fit choices)
- Delta(3), Q: 1.8156 to 1.8412 (spread over R, C, S x windows 0.05, 0.1; fit choices)
- primary cell (C, 0.05): n 18; best K F 6, P 6 (p 0.0220), Q 4, L 8; LOO finite 6.58, power 913; Delta(3.02, 3.01, 3) F 2.20330 2.06419 1.84782
- eps* (F vs P differ by >= 1e-5): R 0.05: 0.0185; R 0.1: 0.0253; C 0.05: 0.0196; C 0.1: 0.0268; S 0.05: 0.0233; S 0.1: 0.0301
- extra point at eps* = 0.0196 (D 3.0196), planted check: z >= 10 in F plants 0.01, P plants 0.32
- F refit at window 0.05, model C, from 100 planted F draws: planted selection bias (mean refit - plant) at D 3.02, 3.01, 3: -1.87e-05, -4.71e-04, -2.93e-02; estimator sd 1.6e-07, 2.1e-06, 6.4e-05
- window 0.05, one extra point of error 1e-6 identifies F, P, Q at >= 90 % where every grid point at or below eps_x = 0.01 passes (D 3.010); rates: 0.025: 0.59/0.20/0.71; 0.02: 0.87/0.21/0.94; 0.015: 1.00/0.86/0.94; 0.01: 1.00/0.97/1.00; 0.005: 1.00/1.00/1.00; 0.002: 1.00/1.00/1.00
- window 0.1, one extra point of error 1e-6 identifies F, P, Q at >= 90 % where every grid point at or below eps_x = 0.025 passes (D 3.025); rates: 0.025: 1.00/1.00/1.00; 0.02: 1.00/1.00/1.00; 0.015: 1.00/1.00/1.00; 0.01: 1.00/1.00/1.00; 0.005: 1.00/1.00/1.00; 0.002: 1.00/1.00/1.00

### rerun (#1201), rows down to D 3.020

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
