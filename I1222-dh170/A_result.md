# A_joint: joint release of D 10000 h15-h23 (#1222), read 22:20 UTC 5 Dec

Machine dh170, 8 threads. Code `wip/i1222` 7524ce1c. Start state `tail_a/release_ls_h13_D10000.0000.npz` of the
sequential record (`I1098-dh170/ladder/D10000/tail_a`). Run 20:00:52 to 22:17:52 UTC. Files: `A_joint/`.

| | joint (A) | sequential record |
|---|---|---|
| Delta of the end state (40 digits) | 1.644930989750304408592326264127502935251 | 1.644930989750304408592326264127502935251 |
| target F at outer 0 | 7.655712024843051e-56 | 7.655712024843051e-56 (h23) |
| wall | 8208 s (includes the end-state check) | span h15 start to h23 end 39663 s |
| step time of outer 0 | 8013 s | 7577 + 16944 + 3181 + 5034 + 6922 s |
| Jacobian forming | 6867.14 s (one) | 6323.55 s (one, h17) |
| GCR products at outer 0 | 5 | 20 + 3 + 8 + 13 + 18 = 62 |
| step of the group | dh 5.10314173775771e-16 | h15 2.316e-19, h17 4.786e-20, h19 1.407e-30, h21 6.471e-31, h23 6.195e-31 |
| pending dDelta | -4.958699869359814e-27 | h15 -2.135347836365269e-26, h17..h23 -2.2358768674716972e-26, -2.235881930604225e-26, -2.235885268253585e-26, -2.2358705327455252e-26 |
| last GCR product: res, change | 2.87e-32, 7.4e-15 | h23: 1.13e-32, 3.0e-32 |
| released by | residual and dDelta | residual and dDelta, each harmonic |

The joint's step by harmonic (`dh_by_k`): h15 2.3283e-19, h17 1.2159e-19, h19 6.149e-18, h21 3.515e-16, h23 5.103e-16.

Against `criteria.md`:
- P1 holds: the end state is the start state (no step), so Delta equals the record's to the 40 digits kept.
- P2 holds: 8208 s against 39663 s (the joint's figure includes the end-state check, the span does not).
- C2 FAILS: the joint's dDelta -4.9587e-27 against the recorded h23's -2.2359e-26, difference +1.74e-26 (tolerance 3e-31).
  C1 and C3 wait for control C (`C_left15`); C3 will fail as well, because it uses the joint's dDelta.

What is established: the joint's target system, state and F are the same as the sequential h23's (F equal in every
printed digit), and both solves met the GCR stop rule (|r|/|b| <= 1e-26 and the last update <= 1e-12 of |x|,
`form_s_nk.gcr_q`). Yet the steps differ by 15 orders of magnitude (5.1e-16 against 6.2e-31) and the pending dDelta by
1.7e-26. So the pending dDelta at this state is not fixed by the stop rule to that level. The err_tail of the record,
2.2358852682536004e-26, equals the sequential h21's pending dDelta (2.235885268253585e-26) to 13 digits, so the same
spread applies to it.

Not established: that the joint's solve, run on past 5 products from the saved preconditioner, reaches the sequential's
step (6e-31) and dDelta (-2.2359e-26). The sequential h23 stopped at 18 products with change 3.0e-32, the joint at 5 with
7.4e-15. A run to test it takes about 18 or more products from `A_joint/*_pc.npz` (not pushed, 24 MB) and a tighter
`step_tol`; there is no flag for it yet.
