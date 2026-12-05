# I1220-win2/criteria.md: pass rule for starting a full solve from the stored chain state (written before any run)

Question (#1220): can the full solve at D < 216 start from the stored M 32 chain state at its own D (form A, `anm_pin3_D*.npz`)
instead of the degree-2 guess? Test up to the jump and the ks gate; the rest of the pipeline is unchanged.

## 1. Which D have a stored chain state (listed from the raw tree, premise check)

| source | D with a stored `anm_pin3` state |
|---|---|
| T138-win2/chain (quad jet, bias-free) | 100.0 to 173.5 in steps of 1 (some half steps), 101 files: includes 100.0 and 150.0 |
| T138-win2/chain_o (octo jet, quad corrector) | 174.0 to 215.0, 45 files: includes 174, 175, ..., 180.0, 206.0; not 179.5, 187.5, 196.0 (nearest 179.0 and 180.0, 187.0 and 188.0, 196.5 and 197.0) |
| I461-win2/crawlB3 | 216.13125 (and the following D to 229.13) |
| I603-win2/chain | 228.13125 (and neighbours) |

Tested D: 206.0 (full solve today: I1177-win2/below216/D206.0), 216.13125 (P3) and 228.13125 (P2) (mm5's full solves, I1177-mm5/below250).
The chain state at D 206.0 is T138-win2/chain_o/anm_pin3_D206.0000.npz (M 32, nodes 0.3 to 0.7, kt 36, kc 146, kfreeze 3, held 5-13 on the 1/n fit).

## 2. The run

`form_s.py jump` as ladder_new.sh calls it, with the chain state as the one start: `--states <chain state> --Dmin D-0.01 --Dmax D+0.01 --deg 0`
(form A, mapped to form S's layout by `a_to_s`; with one state the degree-0 fit is that state) in place of `--states_s <guess> --deg 0`;
the other arguments are the walk's: `--held 1 --mob max(8,(D-2)/400) --ks ceil(1.5(D-2))+20 --kc 146 --delta fit --tol 1e-300 --it_max 12
--threads 4`. Then `ks_gate.py` of the jump state as the walk's gate: `--bar 1e-64 --down 1 --step 100 --ks0 round(1.2(D-2), -1) --tries 10`.
Reference (degree-2 guess, same code, the jump the same): D 206.0 today, P3 and P2 mm5's jump.log and ks_gate.log (their guess distance, start |F| and iterations
are the numbers below).

| D | degree-2 start: Delta distance from its converged jump | start max abs F | iterations | ks gate |
|---|---|---|---|---|
| 206.0 | -2.9292e-8 | 1.448e-8 | 3 | 740 (last change 3.45e-65) |
| 216.13125 | -2.9768e-8 | 2.470e-8 | 3 | 760 |
| 228.13125 | -1.825e-8 | 1.154e-7 | 3 | 770 |

## 3. Pass rule (each part can fail)

Per tested D, with Delta distance = |Delta_start - Delta_converged| of the same run (the chain-started run's own jump), read from its jump.log
("start: max |F| X, Delta Y" and "converged; Delta Z"); iterations = the number of "it N: |F|" lines of jump.log:

* **R1** the chain start's Delta distance is at most 1/100 of the degree-2 start's at that D (table above): at most 2.93e-10 at D 206.0, 2.98e-10 at D 216.13125, 1.82e-10 at D 228.13125.
* **R2** the jump converges (a "converged;" line) in at most 3 iterations.
* **R3** the ks gate of the chain-started jump meets the bar 1e-64 (not "gate none") at a ks within 100 of the reference's (table above).

The verdict is PASS when R1, R2 and R3 hold at every tested D, FAIL when any does not; no threshold is moved after the run.
Reported with each, not part of the rule: the start's max abs F per block (centre, interior nodes, horizon) beside the degree-2 start's (the degree-3 test of #1177
had the Delta 150 times nearer and the state's max abs F 6 to 8 times worse), the largest scaled unknown's distance between the start and its own converged jump
(`scale_s`, Delta excluded), the difference between the two converged jumps' Delta (their held harmonics 5-13 differ: the chain's against the guess's values),
and the wall time of the jump and the gate.

## 4. Controls (each must fail the rule)

* **C1** the chain state of the neighbour D 207.0 (T138-win2/chain_o) as the start at D 206.0: it must fail R1.
* **C2** the D 206.0 chain state with one unknown block scaled by 1.01 (the p block of the last node, x = 0.7): it must fail R2 or R1, run to the jump only.
* **C3** the grader's own check: the chain start's Delta distance raised by 1e-9 in the grader must turn R1 to FAIL, and the iteration count raised by 1 at the limit must turn R2 to FAIL.
A control that does not fire is reported as such (the rule is then blind to that change) and the verdict reads "the rule did not discriminate".

## 5. What a PASS would and would not show

A PASS shows that the jump (and its gate) can start from the chain state at its own D. It does not show that the stages after the jump (h5-h11 release,
h13, the M 48 tail, k*) converge from a jump that holds the chain's harmonics 5-13 (the fit's values) instead of the guess's; those stages are not run.
Over-long runs stop: the whole test is capped at 30 min and does not touch D 187.5 or D 100000 (4 threads, BelowNormal).
