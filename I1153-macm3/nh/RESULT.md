# Result (D 3.020 final, D 3.018 pending); main 3f9d90ef9, 6 threads

## D 3.020 (null control), start in/mqfr_D3.0200_M320.npz (|F| 6.1e-28)
- node_half.py -> nhs_D3.0200_M320.npz: N1, N2 (1.1e-16 against 1e-12 x 1.0), N3 pass; new segment 3 steps; block ending at x0 1.09e-16
  (p m a c 1.7e-17, 1.7e-17, 1.1e-16, 7.9e-18); predicted 1e-18 to 3e-17: missed, 4x above.
- control --mutate shift: exit 1 (N2 fails, 1.0e-3). PASS (the control fires).
- pilot.py: |F| 1.11e-16 -> 1.22e-27 (call 1, 2008 s) -> 5.62e-28 (call 2, 2151 s, floor), converged True, 4249 s, 1778 tilted steps.
- Delta stored 2.2033045297805868301101566011986256436893855864769
  Delta nh     2.2033045297805868300069879908916302540951331665361
  difference -1.03e-19 (predicted below 1e-18: met). Call 1's dDelta is -1.03e-19; call 2 moved it 6.4e-31.
