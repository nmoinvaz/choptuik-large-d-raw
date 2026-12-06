# I1222-dh170 result: joint release of D 10000's h15-h23 (written 00:35 UTC 6 Dec)

Machine dh170, 8 threads, code `wip/i1222` 7524ce1c (on 16166226), start state `tail_a/release_ls_h13_D10000.0000.npz`
of the sequential record (blob d129c179af06). Criteria `criteria.md` (written before any run) and its Amendment 1.
Runs: A (`A_joint/`, 20:00:52 to 22:17:52 UTC 5 Dec), C (`C_left15/`) and the repeat of C (`C2_left15/`).
Every number below is in a file of this folder or of the sequential record; `check_1222.out` and `rate_check.out` print them.

## Verdict

| rule | result |
|---|---|
| P1 \|Delta_joint - Delta_seq\| <= err_sum | PASS: 0.0 (equal to the 40 digits kept) against err_sum 4.3692e-26 |
| P2 joint wall < sequential span | PASS: 8208 s against 39663 s |
| C1 left-out {15} dDelta = recorded h15's, 3e-31 | FAIL: -2.131864e-26 against -2.135348e-26, diff +3.48e-29 |
| C2 joint dDelta = recorded h23's, 3e-31 | FAIL: -4.958700e-27 against -2.235871e-26, diff +1.74e-26 |
| C3 joint minus left-out = recorded -1.00523e-27, 6e-31 | FAIL: +1.635994e-26, diff +1.74e-26 |

The controls were registered to be able to fail, and all three did. Thresholds are not moved. The pass rule (P1, P2)
holds, but P1 holds by construction (see Limits) and the controls show that the joint run does not reproduce the
sequential record's pending dDelta. The test therefore passes its pass rule and fails its controls.

`check_1222.py` on the real runs, with each mutation (`check_1222.out`): `none` exits 1 (C1 to C3); `shift` fires P1,
`slow` fires P2, `same` (C replaced by A) moves C1 and C3, `dd` (5e-30 added to A's dDelta) moves C2 and C3 by 5e-30. On this data only P1 and P2 can
discriminate a mutation, because the three C rows already fail under `none`. The same script passes `none` on the
synthetic run of `--selftest` and fires every mutation there.

## What the joint run did

| | joint (A) | sequential record |
|---|---|---|
| released at outer 0, no step | yes (residual and dDelta) | yes, each of h15 to h23 |
| Delta | 1.644930989750304408592326264127502935251 | same |
| target F | 7.655712024843051e-56 | 7.655712024843051e-56 (h23) |
| wall | 8208 s (includes the end-state check) | span 39663 s |
| Jacobian forming | 6867.14 s, one | 6323.55 s, one (h17); plus 25 products (about 9300 s, the rest of h17's step) lost to h13's preconditioner |
| GCR products | 5 | 20 + 3 + 8 + 13 + 18 = 62, plus the 25 lost |
| last product: residual, change | 2.87e-32, 7.4e-15 | h23: 1.13e-32, 3.0e-32 (h19 stopped at change 2.7e-13) |
| pending dDelta | -4.958700e-27 | h15 -2.135348e-26; h17 to h23 -2.2358768e-26, -2.2358819e-26, -2.2358853e-26, -2.2358705e-26 |

Step by harmonic (`dh_by_k` of A) against the sequential `dh`:

| harmonic | joint | sequential |
|---|---|---|
| 15 | 2.328e-19 | 2.316e-19 |
| 17 | 1.216e-19 | 4.786e-20 |
| 19 | 6.149e-18 | 1.407e-30 |
| 21 | 3.515e-16 | 6.471e-31 |
| 23 | 5.103e-16 | 6.195e-31 |

The joint's release decision agrees with the sequential one. Neither run takes a step.

## Time

Per-product jvp time (`rate_check.out`): the sequential products took 369.6 to 375.7 s each; A, C and the repeat of C took 190.8,
189.3 and 189.6 s. C is the same computation as the sequential h15 (same state, preconditioner and flags) and ran at
half the cost per product. The cause is not known. So 8208 s against 39663 s mixes the joint release with that rate.

With the sequential's 87 products (62 plus the 25 lost) at C's 189.3 s and nothing else in its span changed, the
span would be 23731 s (an estimate; only the products are rescaled). P2 holds either way: 8208 s is 4.8 times below the
measured span and 2.9 times below the rescaled one. The joint wall includes the end-state check (`direct_s.jsonl`), the
sequential span does not.

## The failed controls

- Run C and its repeat are bit-identical (dh, dDelta, F, products, residual, change; the saved states compare equal with `cmp`). The
  solve is deterministic here, so C1's 3.48e-29 is not run-to-run noise. It is a difference between this run and the
  sequential record's h15 for the same F, the same preconditioner (state 2b593827eb41) and the same 20 products. What
  differs is not found: the sequential run reached the state inside one process after h13's step, and this one reads it
  from the file.
- Controls C2 and C3 differ from the record by 1.74e-26, 500 times C1's gap. The joint and sequential h23 have the same F, state
  and target system. Both solves met `gcr_q`'s stop rule (residual <= 1e-26 and update <= 1e-12 of the step).
  The steps differ by 15 orders of magnitude in h21 and h23. The Jacobian has near-null directions (sigma of order
  1e-40), so a step of 5e-16 from F of 7.7e-56 is the size such a direction returns. This is a hypothesis: it was not
  tested, and it does not say which pending dDelta is nearer the converged one.
- The record's `err_tail` (2.2358852682536004e-26) is the sequential h21's pending dDelta to 13 digits. A joint release
  would have given 4.96e-27 there, 4.5 times smaller. Of `err_sum`, a sum of a first-order bound, an estimator and a
  measured term (not a rigorous enclosure), the estimator term depends on the solve path at this size.

## Limits and discrepancies

- The issue's control (a harmonic left out gives a Delta that differs by its recorded shift) is degenerate for Delta:
  every per-harmonic change in the record is 0.0. C1 to C3 compare the pending dDelta instead.
- P1 holds by construction: neither run takes a step, so the final state is the start state. It says nothing about a
  joint release that must move Delta.
- The stepped joint path (a group that needs a step) is not validated. At D 300 a swap of the group's coefficients
  (`dks[::-1]`) still passes the F_new check; Delta, not F, separates it (`smoke_d300/`). Group-of-one and a released
  pair reproduce the old path bit for bit at D 300.
- D 50000 and D 100000 are not run.
- Run C reads h13's preconditioner (kfreeze 13). A forms its own at kfreeze 23. Controls C2 and C3 mix that with the solve path.

## Open, not run

A joint solve that runs past 5 products, from `A_joint`'s preconditioner (not pushed, 24 MB) or from the sequential
h17 preconditioner, to see which pending dDelta it settles on. It needs a `step_tol` flag in `form_s_nk.py` (none
exists) and about 18 or more products (a prediction: 18 products at 190 s is 3400 s). It does not fit the 6 h cap with A, C and
the repeat, so it waits for t5.
