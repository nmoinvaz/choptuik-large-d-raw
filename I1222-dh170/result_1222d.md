# Amendment 4 result, D 10000, kfreeze 23: R-At reaches the target, R-seqt does not

Code wip/i1222 63076f18 (no change since the planted test and smoke). Units i1222d1 (R-At) and i1222d2 (R-seqt),
23:15 UTC 8 Dec to 03:51 UTC 9 Dec (4 h 36 of the 6 h cap). Judge central 2^-140, target 1e-30, stall 3, cap 25 GCR products.
Checker `check_1222d.py --raw=.` (`end_1222d.out`): every check PASS. Its outcome line: "one reaches (At): the numbers for each, no agreement claim".
No prediction was registered for the real runs.

| | R-At (pc 23, d5b4b553) | R-seqt (pc 17, 893da076) |
|---|---|---|
| GCR products | 6 | 22 (cap 25 not reached) |
| judges | 2 | 4 |
| stop | converged | stalled (rule: 3 recomputes without a 10x cut) |
| last recurred rr | 1.393e-35 | 9.335e-35 |
| true rho, central 2^-140, saved step | 2.046258e-35 | 6.693987e-3 |
| same at 2^-130 | 2.0462571e-35 | 6.693987e-3 |
| same at 2^-210 | not run (forward 2^-210: 1.105e-22) | 6.694e-3 |
| \|J s\|/\|F\| | 1.000000 | 1.000026 |
| pending dDelta | -4.9586998693597804e-27 | -2.2358705327456273e-26 |

dDelta(R-At) - dDelta(R-seqt) = +1.7400005e-26 (`AtSeqt`), with \|J(s_At - s_seqt)\|/\|F\| = 6.693987e-3 (I1: equal to rho_seqt, as it must be when rho_At is negligible).

## R-seqt's judges

| judge | product | recurred rr | true rho | rr after replacement | update | dDelta after |
|---|---|---|---|---|---|---|
| 0 | 18 | 1.133e-32 | 6.6939867100808985e-3 | 1.257e-5 | 5.756e-3 | -2.2385062268e-26 |
| 1 | 20 | 5.946e-35 | 6.693986710076913e-3 | 4.513e-18 | 3.767e-12 | -2.235870532745589e-26 |
| 2 | 21 | 4.945e-35 | 6.693986710072925e-3 | 6.690e-28 | 3.767e-12 | -2.2358705327456273e-26 |
| 3 | 22 | 9.335e-35 | 6.6939867100689375e-3 | none | none | none |

The true residual does not fall: it creeps down by 4.0e-15 per judge. The recurred rr was 30 orders of magnitude below it at product 18.

R2 (printed, not a check): R-seqt's product 18 equals the sequential D 10000 record's last solve bit for bit in rr (1.1332235167181973e-32) and in dDelta (-2.2358705327455252e-26).
The record's pending dDelta (err_tail 2.24e-26) therefore comes from an iterate that the judge reads at rho 6.694e-3 (judge 0, product 18).
That the iterate is the same one is inferred from two equal numbers and a deterministic code path; the record's saved step was not compared.

## What the data show and what they do not

- With pc 23 the stop reaches 2.0e-35 and the pending dDelta equals A's to 3.4e-41 (`result_1222d_at.md`).
- With pc 17 the same stop never reaches the target: the true residual stays at 6.694e-3 at 2^-130, 2^-140 and 2^-210, so it is not a truncation effect of h.
- The same system has a step with rho 2.0e-35 (s_At), so 6.7e-3 is not a floor of the operator. It is where this preconditioned iteration stops.
- A replacement at rho 6.7e-3 moves x by a relative 5.8e-3 and dDelta by 2.6e-29: the missing part of the step is nearly invisible to the recurrence.
- Only one run reaches the target, so no claim is made about which pending dDelta is converged, and cause 2 (near-singular block) is neither shown nor excluded by this pair.
- C2's control is weak at rho 6.7e-3: its tolerance (6.70e-3) equals rho, so it passes with 1.01 x rho. R-At's C1 is the discriminating control (4.9e31 x its tolerance).

## What the two runs share

Same state blob 00374a43, same F (max\|F\| 7.655712024843051e-56), same Jvp code for the judge and for trueres (they differ in step and h), the same GCR code and stop. They differ in the preconditioner (and R-seqt's central 2^-210 products against R-At's forward 2^-210).
The judge and trueres are not an independent check of each other beyond h and the step; the controls and the identities I1, I2 check consistency, not the operator.

## Registered rules that held or were read

- The cap is 25 GCR products with judge products counted apart (t5 confirmed). R-seqt ended on the stall rule at 22.
- judgeG (a judge fed the wrong operator) is caught by the planted test T2 only.
- Past an unreachable stop the GCR runs to the cap and its update goes to 1e308 then NaN (S6 at tol 1e-34, below the recurrence floor 8.8e-33): unchanged by Amendment 4.

## Decides (for t5)

D 100000 joint release and the far err_tail values are t5's to decide from the table. What this pair says: a stop on the recurred rr alone accepted a step at rho 6.7e-3 with the 17-pc; with the true-residual stop the 23-pc step has rho 2e-35.
