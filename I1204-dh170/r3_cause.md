# #1204 R3': why d_11 stalls (rules written before the run)

Written 16:29 UTC 5 Dec 2026 (clock reading) by the dh170 agent, at t5's request (hc after the #1204 result: write the cause of the R3' failure into the issue, not a looser rule). R3' and its rule are unchanged
(`criteria.md` Amendments 6b, 6c, 6d); this is a diagnostic of why 5 of 18 covered rows fail the fall-rate clause.

What `scripts/r3c_run1.out` shows at the five failing rows (e at D 3.0425 M 320, D 3.040 M 320, D 3.033 M 384, D 3.031 M 320, and |p| at D 3.031 M 320): d_9 falls to d_10 by 3.7 to 10, then d_11 stalls at 2.9e-9 to 7.7e-9
(d_11 / d_10 from 0.37 to 0.87, the rule wanted 1/3). The reference of every d_k is the default march (rtol 1e-12, atol 1e-14), so d_11 is the difference of two marches that both sit near the same floor.

**Hypothesis H_floor.** The stall is the valley march's sensitivity to input of roundoff size: the default reading is at its floor, which no tolerance can lower. The cause of the sensitivity would be the propagator's growth
over [0.01, 0.02] (a relative perturbation of the start node grows by K), not the integrator's step control.

**Experiment** (`scripts/r3d.py`, the five states of `r3c.py`, default tolerances). The valley's start node (x = 0.01) has p, m, a multiplied by 1 + δ s(θ_j), s a fixed ±1 pattern, via `sample_tilted(corrupt=(0.01, f))`.
d_n(δ) is the sup R difference to the unperturbed default reading, on the default reading's own window (the `dsup` of `r3c.py`). δ = 2.2e-16 is one ulp, δ = 1e-13 checks linearity.

**Pass rules (each can fail).**
1. Control (a), the perturbation is seen: at δ = 1e-13, d_n > 1e-9 for every field at every state of the five (else the experiment cannot see the start node and says nothing).
2. Control (b), the perturbation reaches only the valley: a perturbation of 1e-13 at the node x = 0.02 gives d_n <= 1e-15 (the valley march does not read that node).
3. Linearity: d_n(1e-13) / d_n(2.2e-16) between 140 and 1400 (455 for a linear response, a factor 3 each way), at every (field, state) row with d_n(2.2e-16) above 1e-15.
4. **H_floor is supported at a failing row** iff d_11 / 10 <= d_n(2.2e-16) <= 10 d_11. It is rejected at a row if d_n(2.2e-16) < d_11 / 10 (the floor is not the start node's roundoff, so the cause is something else and stays unknown) or > 10 d_11.
   Verdict: supported iff it is supported at all five failing rows; rejected otherwise, and then the cause is written as not found.
5. The rule is used as is: nothing is loosened after seeing the numbers. The numbers beyond the rule (K = d_n / δ) are reported as an estimator, from one start-node pattern.

What would be left unproved if H_floor is supported: the start node is one place roundoff enters, and the march adds its own roundoff along the way. The rule tests the order of magnitude, not the mechanism step by step.

## Amendment 1 (16:32 UTC 5 Dec 2026, after `scripts/r3d_run1.out` and before the next run)

Run 1 (`r3d.py`): rule 4 reads "supported" at all five failing rows (d_n(ulp) / d_11 = 0.20 to 0.35), but 42 checks FAIL (exit 1), so the verdict is not used:
- Control (b) had a wrong premise: the node x = 0.02 is also the start of the next segment, which feeds the window (the valley holds 0.74 to 0.93 of it), so a perturbation there is seen. Control (b) is dropped, not loosened.
- Linearity fails: d_n is flat in delta. At the failing rows d_n(2.2e-16) is 1.0e-9 to 2.4e-9 and d_n(1e-13) 0.9e-9 to 3e-9, a ratio of about 1 where a linear response gives 455. So a start-node perturbation is not amplified linearly at these delta; a response of K = d_n / delta = 4e6 to 1e7 would
  make delta = 1e-13 give 1e-6. The data read as a noise floor that any change of the start node triggers (any rounding pattern of the march), of a size that depends on the field (e and |p| about 1e-9, a - 1 about 1e-12, |m| about 5e-14).
- Control (a) fails for the fields and rows whose floor is above 1e-9 only by chance (|m|, a - 1 sit below 1e-9 by construction); it is replaced by E1 below.

The reading of the floor, written before the next run: d_n(ulp) is the reading's noise floor F, and d_11 equals F within a factor 10 at the failing rows (rule 4, unchanged). What is new is the test that F is a floor and not a response:
**Experiment r3e** (`scripts/r3e.py`, the same five states, start node x = 0.01, delta in 2.2e-16, 1e-13, 1e-11, 1e-10, 1e-9, 1e-8; same pattern, same window):
- E1 (the perturbation emerges from the floor, can fail): d_n(1e-8) >= 100 d_n(2.2e-16) at every (field, state) row of the five states with d_n(2.2e-16) above 1e-15.
- E2 (flat below the crossover): at the five failing rows, d_n(1e-13) / d_n(2.2e-16) in [1/3, 3].
- E3 (linear above it): at the five failing rows, d_n(1e-8) / d_n(1e-9) in [3, 30] (10 for linear).
- E4 = rule 4 of run 1: d_11 / 10 <= d_n(2.2e-16) <= 10 d_11 at the five failing rows.
- Descriptive, not a rule: d_11 / d_n(2.2e-16) at every covered (field, state) row of r3c_run1.out.
**Verdict**: "the reader is at its floor" iff E1 to E4 all hold at all five failing rows. Otherwise the cause is written as not found. R3' stays recorded as FAILED either way; nothing is loosened.
If supported, what stays unproved: that the floor is the march's own roundoff amplified along it (the mechanism), as opposed to a feature of the dense output or the step controller. It is stated as the likely reading, not shown.

## Result of r3e (16:37 UTC 5 Dec 2026, `scripts/r3e_run1.out`, exit 1)

By the rules of Amendment 1: **cause not found** (E1 fails at 10 rows, every |p| and e row of the five states; E2, E3 and E4 hold at all five failing rows).

- E2 holds: d_n(1e-13) / d_n(ulp) is 0.58 to 1.51 (flat between 2.2e-16 and 1e-13).
- E3 holds: d_n(1e-8) / d_n(1e-9) is 4.0 to 10.0 (linear is 10).
- E4 holds: d_n(ulp) is 0.20 to 0.35 of d_11 at the five failing rows.
- E1 fails because the start node's gain is small: above 1e-9 the response is linear with d_n / delta = 1.2 to 1.4 for |p|, 2.2 to 2.6 for e, 1.2 to 1.4 for |m| and 0.84 to 1.05 for a - 1 (exact to three digits from delta 1e-11 up). The floor of |p| and e (d_n(ulp) 0.97e-9 to 2.6e-9 over the five states) is crossed only near delta 1e-9, so 100 times the floor would need delta of about 1e-7.
- H_floor as written (the march amplifies a rounding-size start perturbation to d_11) is rejected by the gain: 1 ulp times a gain of 2.6 is 6e-16, six decades below the floor.

What the data say, as numerical evidence and without a mechanism: the reading of |p| and e is not reproducible below 1e-9 to 3e-9 under any change of the start node of rounding size (one ulp to 1e-9), |m| and a - 1 are reproducible to 6e-14 and 7e-12, and at the failing rows d_11 is 3 to 5 times that irreproducibility. The floor is made inside the march or the reading (step sequence, matrix-vector rounding at the near-sonic denominators of p, dense output), not by the start node.

## Amendment 2 (16:37 UTC 5 Dec 2026, before the next run)

Experiment **r3f** (`scripts/r3f.py`): does the floor follow the valley march's tolerance? F(tol) = sup R change of the reading when the start node is multiplied by 1 + ulp s(theta) (the r3e pattern), both readings at the same valley tolerance (rtol, atol) in (1e-11, 1e-13), (1e-12, 1e-14) (the default), (1e-13, 1e-15), (3e-14, 1e-16), on the five states of r3e. 3e-14 is the tightest scipy accepts (it raises a smaller rtol to 100 eps = 2.2e-14).
- T1 (reproduction, can fail): F(1e-12) equals r3e's d_n(ulp) within 1% at the five failing rows.
- T2 (the floor follows the tolerance): F(3e-14) <= F(1e-12) / 10 at all five failing rows. Then the floor belongs to the step controller or the truncation, and R3''s d_11 at the default tolerance was reading it.
- T3 (the floor does not follow the tolerance): F(3e-14) / F(1e-12) in [1/3, 3] at all five failing rows. Then the floor is rounding inside the march or the reading, at any tolerance.
- Neither T2 nor T3 at all five rows: undecided, written as such.
- Descriptive, not a rule: the four values of F at every (field, state) row.
Nothing is changed after the run. Whatever it reads, R3' stays recorded as FAILED, and the cause is written as what T1 to T3 show.

## Result of r3f (16:42 UTC 5 Dec 2026, `scripts/r3f_run1.out`, exit 1)

By the rules of Amendment 2: **undecided**. T1 holds at the five failing rows (F(1e-12) equals r3e's d_n(ulp) to four digits, so the reading is deterministic). T2 holds at 1 of 5 rows and T3 at 1 of 5.

| failing row | F(1e-11) | F(1e-12) | F(1e-13) | F(3e-14) | F(3e-14) / F(1e-12) | slope of F against tol, 1e-11 to 3e-14 |
|---|---|---|---|---|---|---|
| D 3.0425 M 320 e | 3.86e-9 | 1.41e-9 | 1.7e-10 | 1.81e-10 | 0.128 | 0.53 |
| D 3.040 M 320 e | 6.54e-9 | 2.42e-9 | 2.6e-10 | 2.31e-10 | 0.095 | 0.58 |
| D 3.033 M 384 e | 4.33e-9 | 9.69e-10 | 5.7e-10 | 3.45e-10 | 0.356 | 0.44 |
| D 3.031 M 320 absp | 7.97e-9 | 1.78e-9 | 7.2e-10 | 2.38e-10 | 0.134 | 0.60 |
| D 3.031 M 320 e | 6.06e-9 | 1.47e-9 | 1.03e-9 | 2.43e-10 | 0.166 | 0.55 |

F falls with the valley tolerance, but as tol^0.4 to 0.6, not as tol (T2 asked for a factor 10 over a factor 33 in tolerance, and it is 3 to 10) and not flat (T3).

Noticed after the run, not a rule: d_11 (the reading at (1e-11, 1e-13) against the default) is 0.66 to 1.19 of F(1e-11) at the five rows. So d_11 is of the size of the reading's own reproducibility at its own tolerance.

## The cause, as written for the issue (status: numerical evidence; the mechanism is not found)

R3' failed at five rows (|p| and e at D 3.0425, 3.040, 3.033, 3.031) because the valley reading cannot reproduce itself to the size d_11 asks for. Measured, not derived:
1. A change of the valley's start node by one ulp changes the reading of |p| and e by 1.0e-9 to 2.6e-9 (|m| by 6e-14, a - 1 by 7e-12 at most); d_11 at the failing rows is 3 to 5 times that. The change is the same for any start perturbation from 2.2e-16 to 1e-9 (0.58 to 1.51 of the one-ulp value at 1e-13), then linear in the perturbation with gain 1.2 to 2.6.
2. So the floor is not the march amplifying a rounding-size input: a gain of 2.6 turns one ulp into 6e-16. H_floor as written in r3_cause.md (amplified start-node roundoff) is rejected. E1 failed for that reason; E2 to E4 held.
3. The floor depends on the valley tolerance, as tol^0.4 to 0.6 (1.8e-10 to 3.5e-10 at (3e-14, 1e-16), the tightest scipy accepts), and d_11 equals the floor at its own tolerance (0.66 to 1.19). The d_k sequence at the failing rows is therefore a reading of this noise, not of the truncation error.
4. Not found: where in the march or the reading the noise is made (step sequence, matrix-vector rounding at the near-sonic denominators of p, dense output, the bisection of the chart inversion).
R3' stays recorded as FAILED. Its statement in result.md (the tolerance sequence) is unchanged; the verdict "no collapse at eps 0.2 to 0.031" does not depend on these five rows' |p| and e at the 1e-9 level, as t5 wrote: the drifts are seven decades above.
