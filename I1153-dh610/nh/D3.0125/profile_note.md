# D3.0125: profile of the predicted-state builds vs 3.0130's (t5's 21:20 UTC order)

Script `profile_states.py` (pilot.Chart.profile at A 1.45e-3, kappa 5.5, 2 threads, nice 10), rev b0688f8c. Output
`profile_compare.json` (builds 3.0135s, 3.0130s, 3.0125s) and `profile_converged.json` (replanned converged states 3.0150r-3.0130r).

Predicted-state builds (own plan):

| state | steps | margin_min | margin_xi | th | gap_min | gap_xi | th | mean_min |
|---|---|---|---|---|---|---|---|---|
| 3.0135s | 1721 | 5.8773e-4 | 0.010143 | 69 | -2.0999e-3 | 0.010091 | 33 | 0.020101 |
| 3.0130s | 1724 | 5.9006e-4 | 0.010021 | 69 | -2.1514e-3 | 0.010009 | 33 | 0.019964 |
| 3.0125s | 1676 | 5.8546e-4 | 0.009923 | 70 | -2.2039e-3 | 0.009927 | 33 | 0.019826 |

Replanned converged states: margin_xi 0.010468, 0.010367, 0.010243, 0.010143, 0.010020 (3.0150-3.0130), theta 67, 68, 68, 69, 69;
gap_xi 0.010328, 0.010252, 0.010172, 0.010091, 0.010009, theta 32, 32, 32, 33, 33; margin 5.8005, 5.8761, 5.8331, 5.8782, 5.9015e-4;
mean_min 0.020500, 0.020369, 0.020237, 0.020101, 0.019964; steps 1601, 1595, 1596, 1584, 1580.

Valley-segment steps in xi bins, 3.0135s / 3.0130s / 3.0125s: 0.005-0.009 (+) 804/830/867; 0.009-0.010 388/415/412; 0.010-0.011 371/339/277;
0.011-0.012 83/67/52; the rest within 3 steps. Segment 6 only (the other 19 segments' counts are equal).
