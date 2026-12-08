# #1222 Amendment 3 and 3b: the true residual of the joint solves (22:17 UTC 8 Dec)

Code `wip/i1222` e7ad686d (unmerged). Machine dh170, 8 threads, `nice -n 10`. The 5 h cap ran from 20:18:21 UTC (`cap_start.txt`) and
the last run ended 22:17:13 UTC (1 h 59 min). Every number is in `trueres.jsonl`, `R_A/nk.jsonl`, `R_Ac/nk.jsonl`, `seg1.log`,
`seg2.log` or `end_1222c.out`. The final check, `check_1222c.py --raw=.` (`end_1222c.out`): C0 C2 C3 C5 C1 C7 PASS, verdict cause 1.

## Verdict

Cause 1: the reported |r|/|b| is not the residual of the step. Both steps that were measured (A, and A's pc with the central
jvp) leave a true residual of 7e-23 to 2e-22 of |F|, against reported values of 2e-32 and 3e-32 and a stop at 1e-26. The
gap is recurrence drift, not the finite-difference operator, and the central jvp does not remove it.

## The two measured steps (same F, same state 00374a43, same pc d5b4b553 from kfreeze 23, 5 products each)

| | A (R-A, forward 2^-210) | Ac (R-Ac, central 2^-210) |
|---|---|---|
| reported rr | 2.8713633582754983e-32 | 1.5527233001364493e-32 |
| rho_c140, the true residual | 1.75210337344705e-22 | 6.906742223160747e-23 |
| rho_c140 / rr | 6.1e9 | 4.4e9 |
| rho in the solve's own operator (A: f210, Ac: c210) | 2.878623123185233e-22 | 4.611644887892895e-23 |
| drift = own-operator rho / rr | 1.0e10 | 3.0e9 |
| operator factor = rho_c140 / own-operator rho | 0.609 | 1.50 |
| pending dDelta | -4.958699869359814e-27 | -4.958699869360063e-27 |
| update (change) | 7.419686202181725e-15 | 7.41986003041562e-15 |
| wall (5 products) | 1136 s | 2088 s |

Checks that can fail, all fired as planned:

| check | result |
|---|---|
| C0 R-A reproduces A bit for bit (dDelta, rr, update) | PASS |
| C1 control s_A x 1.001 reads float(1.001) - 1 to 1 ulp, and 5.7e18 x rho_A | PASS (3b; first failed on 1e-3, see below) |
| C7 control s_Ac x 1.001, same rule, 1.5e19 x rho_Ac | PASS |
| C2 rho at 2^-130 within a factor 2 of 2^-140 (s_A) | PASS (1.7521033734470497e-22 against 1.75210337344705e-22) |
| C3 one state, one max abs F (7.655712024843051e-56) over 5 records | PASS |
| C5 identity: 1.0614e-22 <= abs(J (s_A - s_Ac))/abs(F) = 2.0490e-22 <= 2.4428e-22 | PASS |

Drift class (fixed in 3b before the run): "as much as A's" is at least A's / 100. Ac's drift is 0.30 of A's, so the class is
as much. The central jvp does not reduce the drift (rr falls by six orders in the last product of each solve, from 4.4e-26
to 1.6e-32 and to 2.9e-32, while the true residual stays at 1e-22).

## dDelta

| step | pending dDelta | difference to A's | difference to the sequential's |
|---|---|---|---|
| A (5 products, pc 23, forward) | -4.958699869359814e-27 | 0 | +1.740e-26 |
| R-Ac (5 products, pc 23, central) | -4.958699869360063e-27 | -2.49e-40 | +1.740e-26 |
| sequential h23 (record; pc 17, central, 18 products) | -2.2358705327455252e-26 | -1.740e-26 | 0 |

By the table of 3a, R-Ac is near A's value: the pc, not the jvp type, goes with the gap (the two same-pc solves agree to
2.5e-40, a relative 5e-14, and sit 1.74e-26 from the sequential's). Read with care: A and Ac are both unconverged in the true
residual (7e-23 and 2e-22). The two same-pc steps differ from each other by 2.05e-22 of |F| in J-norm, about the size of
their own residuals, and their dDelta agrees to 5e-14 relative; so the residual error of this size does not move dDelta
between these two solves. That says nothing about which pc's dDelta is right, and nothing about the sequential's own residual:
its step was not stored and R-seq was not run (the order after the gate).

## First gate and 3b

The first gate (21:06:29 UTC) failed C1: the control s_A x 1.001 read 0.0009999999999998899 against the 1e-3 the check was
centred on. The factor 1.001 is the double 1.0009999999999998898658760, so the exact reading is float(1.001) - 1, which the
data equal in the last bit. A mistake of the check, not of the data; Amendment 3b centres C1 and C7 on float(1.001) - 1 (exact
arithmetic, tolerance 1.001 rho + 1 ulp) and adds the mutations `ctl1e3`, `ctl3ulp`, `ctlAc1e3` and a replay of the recorded
gate numbers (selftest PASS). The gate reading was unchanged by the fix (gate exit 10 with 3b). `gate_1222c.md` is the record
of that gate.

## Predictions against the result

| written before | prediction | outcome |
|---|---|---|
| Amendment 3 | cause 1, through the operator (rho_c140 1e-27 to 1e-24, 60%) | cause 1, but not through the operator: rho_c140 1.75e-22, above the range |
| Amendment 3 | rho_f210(s_A) within 10x of rr_A (60%) | 1.0e10 x rr_A: wrong |
| 3a | R-Ac dDelta near the sequential 35%, near A's 25%, a third value 40% | near A's |
| 3b | drift as much as A's 55%, far less 30%, in between 15% | as much |

## Not tested

- The true residual of the sequential h23 and h15 steps (no step stored, R-seq not run), and of K and C.
- A solve that recomputes b - A x and stops on it: whether it reaches a true residual near 1e-26, and its pending dDelta.
- Whether the pending dDelta of a converged solve depends on the pc.
- Any D other than 10000.

No claim is made about which dDelta is right. #1222 stays open; `wip/i1222` is unmerged; the GCR code is untouched.
