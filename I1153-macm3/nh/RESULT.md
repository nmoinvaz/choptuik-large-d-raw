# Result (D 3.020 final, D 3.018 pending); main 3f9d90ef9, 6 threads

## D 3.020 (null control), start in/mqfr_D3.0200_M320.npz (|F| 6.1e-28)
- node_half.py -> nhs_D3.0200_M320.npz: N1, N2 (1.1e-16 against 1e-12 x 1.0), N3 pass; new segment 3 steps; block ending at x0 1.09e-16
  (p m a c 1.7e-17, 1.7e-17, 1.1e-16, 7.9e-18); predicted 1e-18 to 3e-17: missed, 4x above.
- control --mutate shift: exit 1 (N2 fails, 1.0e-3). PASS (the control fires).
- pilot.py: |F| 1.11e-16 -> 1.22e-27 (call 1, 2008 s) -> 5.62e-28 (call 2, 2151 s, floor), converged True, 4249 s, 1778 tilted steps.
- Delta stored 2.2033045297805868301101566011986256436893855864769
  Delta nh     2.2033045297805868300069879908916302540951331665361
  difference -1.03e-19 (predicted below 1e-18: met). Call 1's dDelta is -1.03e-19; call 2 moved it 6.4e-31.

## D 3.018, start in/m318b_D3.0180_M320.npz (|F| 8.6e-30)
- node_half.py -> nhs_D3.0180_M320.npz: N1, N2 (1.1e-16 against 1e-12 x 1.0), N3 pass; new segment 3 steps; block ending at x0 2.16e-13
  (p m a c 2.7e-15, 3.0e-15, 2.2e-13, 5.8e-18); predicted 1e-13 to 1e-12: met. |F| 8.6e-30 -> 2.16e-13.
- pilot.py: |F| 2.16e-13 -> 5.13e-26 (call 1, 2072 s, dDelta -4.23e-15) -> 6.54e-28 (call 2, 2215 s) -> 1.03e-28 (call 3, 2157 s, floor);
  converged True, 6558 s, 1772 tilted steps (the converged state's own plan 1718). Below 1e-20 after 2 calls (predicted within 3: met).
- Delta stored 2.17837800601469063150247345900194916361125918655970110975234
  Delta nh     2.17837800601468639662049459438273479408873987387288202393023
  difference -4.235e-15 (predicted 1e-16 to 1e-14: met). Call 1's dDelta -4.23e-15 is the whole shift; calls 2 and 3 move it 4e-27 and 2e-31.

## Summary
| D | block ending at x0 | calls to below 1e-20 | final |F| | Delta(nh) - Delta(stored) |
|---|---|---|---|---|
| 3.020 | 1.09e-16 | 1 | 5.6e-28 (floor, 2 calls) | -1.03e-19 |
| 3.018 | 2.16e-13 | 2 | 1.0e-28 (floor, 3 calls) | -4.23e-15 |
