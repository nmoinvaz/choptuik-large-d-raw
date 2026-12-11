# Order (k5): sigma_1(M) at D 3.0220 from (a) = rn384_D3.0220_M384.npz resampled exactly to M 256, 320, 512. Predictions, written 06:58:39 UTC, before any run of this order
Known before writing (stored, not predicted): sigma_1 at D 3.0220 from cuts of the converged M 320 state (order (i)): M 192 2.24e-7, M 256 1.75e-7 (|F| 6.8e-3), M 320 1.516e-7 (converged); M 384 8.3e-13 (converged and resampled). So 192 .. 320 is a slow power, about M^-0.8, and the 1.8e5 cliff lies between 320 and 384.

1. sigma_1 depends on M and the chart, not on which state: (a) cut to M 320 gives sigma_1 = 1.5e-7 (range 1.2e-7 .. 2.0e-7), and (a) cut to M 256 gives 1.75e-7 (range 1.4e-7 .. 2.3e-7). Falsified if either is below 1e-9 or above 1e-6: then sigma depends on the near-null content of the state.
2. The M 256 .. 320 slope: exponent d log sigma_1 / d log M between -0.3 and -1.3 (the order (i) values give -0.8). Extrapolated to 384 it predicts 1.3e-7, observed 8.3e-13: a threshold between 320 and 384, not a power of M. Reading: threshold.
3. Weakest vector: centre block 0, odd field, median k/M 0.93 .. 0.98 at both M; Delta amplitude below 1e-6.
4. No vector among the 8 has a Delta amplitude above 1e-3 at M 256 or 320 (stored M 256: at most 2e-8). I will report none, and that --w 8 does not reach one.
5. |F|_2 of the resampled states: between 1e-4 and 1e-2 (the M 320 resample of M 384 seed gave 1.7e-3, the M 256 cut 6.8e-3). Controls (a), (b) of weak_dir pass.
6. M 512: not predicted to fit. Wall at M 384 was 1337 s (22 min, quiet machine; up to 38 min loaded); n = 84 M + 1 = 43009 at M 512 against 32257, so the LU alone is about 2.37 x 22 = 52 min and the whole tool 55 .. 90 min, with a 14.8 GB matrix. The cap is 1 h and M 256 and 320 take about 22 min. I skip M 512 and say so. (If run, I expect sigma_1 at or below 8e-13, possibly at the f64 floor 3e-15; not measured.)

## Scored 07:24 UTC (M 256 and 320 run 06:59..07:24, controls pass; M 512 not run)
1. sigma_1 from (a): M 320 1.517e-7 (pred 1.5e-7, range 1.2..2.0e-7): in range, and 0.07% from the converged M 320 state's 1.516e-7. M 256 1.751e-7 (pred 1.75e-7): in range, equal to the cut of the M 320 state to 4 digits. Right: sigma depends on M and chart, not on the state.
2. Exponent M 256 -> 320: -0.64 (range -0.3 .. -1.3): right. Between 320 and 384 the same measure gives -66: threshold, right.
3. Median k/M 0.949 and 0.972 (range 0.93 .. 0.98), centre block 0 odd, Delta amplitude 1.9e-9 and 6.9e-9 (below 1e-6): right.
4. No vector of the 8 has Delta amplitude above 1e-3 (largest 1.9e-8 at M 256, 4.0e-8 at M 320): right.
5. |F|_2 6.7e-3 and 1.6e-3 (range 1e-4 .. 1e-2): right, although (a) holds z content above the cut (max |z - round trip| 3.9 at 256 and 0.5 at 320).
6. M 512: skipped as predicted (state built, selftest passes, not run: estimated 55 .. 90 min against the 34 min left at 07:24).
