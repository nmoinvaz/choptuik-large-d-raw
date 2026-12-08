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

# Second test (t5's order, after the verdict of section 3): D 206.0 through h13 from the chain-started jump (written before the run)

Question: do h5 to h13 release from the chain's held harmonics to the same M 32 h13 state and Delta as today's degree-2-started run? 4 threads, BelowNormal, beside D 187.5 and D 100000 (untouched).

## 6. The run

Folder `D206.0_chain_rls13`: `jump/` is the chain-started converged jump of the first test (D206.0/jump: jump.log, jump_s_D206.0000.npz, jump_s.jsonl), kept by ladder_new.sh as it keeps any converged jump;
`guess/guess_D206.0000.npz` is a placeholder (a copy of the chain state) that only has to exist for ladder_point2.sh's argument check; the guess is not read. Then the pipeline as it ran today:
`run_point_deg.sh 206.0 4 D206.0_chain_rls13` with `STOP_AFTER=rls13 KMAX=23 TRIES=10`, so the ks gate (the downward gate, same 740), the h5-h11 release (qd Jacobian, tol 1e-36) and the h13 release (tol 1e-48, ddelta 1e-25) run and the point stops.
Reference: today's D206.0 (I1177-win2/below216/D206.0): `rls13/release_ls_h13_D206.0000.npz` (Delta read as the sum of the eight parts' last elements, each part's exact double: 1.693616144903736240894417649301578099343),
the stage logs `rls/rls.log` and `rls13/rls.log`, and the record's err_sum 6.444039148548381e-20.
Today's outer steps per harmonic (the largest K of "hH outer K: target" plus one): h5 3, h7 2, h9 2, h11 1, h13 3. Today's first outer step's first-order dDelta per stage: h5 -2.89e-13, h7 -1.49e-13, h9 -3.96e-15, h11 +1.11e-16, h13 +1.13e-16.

## 7. Pass rule (each part can fail)

* **S1** |Delta_h13(chain-started) - Delta_h13(today)| <= 6.444e-20, today's err_sum (the same exact-sum reading of both h13 states).
* **S2** each harmonic 5, 7, 9, 11, 13 is released (the stage log has its "released" line) in at most today's outer steps + 1: h5 4, h7 3, h9 3, h11 2, h13 4.
* **S3** both stages end with rc 0 (the run.log lines "rls h5-h11 rc 0" and "rls h13 rc 0") and the run stops at "stopped after rls13".

PASS when S1, S2 and S3 hold; FAIL otherwise, whatever the size of the miss; no bar moves after the run. A FAIL of S1 alone means the h13 state differs from today's by more than the final answer's own error; whether the
tail (h15 to h23 at M 48) removes that is a further test, not this one. Reported, not in the rule: the first outer step's first-order dDelta per stage and each stage's total dDelta, chain-started against today's; the scaled
max-norm distance between the two h13 states (scale_s, Delta excluded); wall time per stage against today's (the ks gate and h5-h11 10.3 min, h13 6.7 min, at D 206 and 4 threads).

## 8. Controls (each must fail the rule)

* **K1** today's D 196.0 h13 state's Delta (I1177-win2/below216/D196.0/rls13, a different D) as the comparison value: S1 must fail.
* **K2** the grader's mutations: the chain-started Delta raised by 2e-19 (3 err_sum) must fail S1; every outer count raised by 2 must fail S2.

## 9. D 150.0 (only if the D 206 test PASSES), the same way

The stored chain state T138-win2/chain/anm_pin3_D150.0000.npz, the chain-started jump of the first test (X_D150.0/jump), the same pipeline at 4 threads (KMAX 23, TRIES 10, STOP_AFTER=rls13).
No full solve exists at D 150, so S1 cannot be read: the rule there is S3, and S2 against the D 206 chain-started run's own outer steps per harmonic + 1 (not today's). The first outer step's first-order dDelta per stage is reported.

# Third test (t5's order after the second): D 150.0 from the chain-started h13 state, the tail and k* to a full solve (written before the run)

Question: does the chain start at D 150 give a full solve that the walk's grading accepts, with the tail and k* run from the chain-started h13 state of the second test (D150.0_chain_rls13/rls13/release_ls_h13_D150.0000.npz)?

## 10. The run

`ladder_tail_1220.sh 150.0 146 THREADS I1220-win2/D150.0_chain_rls13 48 25` (TRIES is not used: the gate has run). It executes the pinned ladder_point2.sh's tail lines as they are (resample to M 48, h13 re-converge, h15 to h25 released with the qq Jacobian, tol 1e-48, ddelta 1e-25),
then kstar_stage.sh (k* 15). KMAX 25: the c23 model gives 3.1e-25 at D 150 (2.329e-26 (263/D)^4.584), over the cap 1e-25, as at D 187.5. HP d40a9c62 + ks_gate 3b3bfc60, the tools' blobs checked. The record is made by make_records_win2.sh as for every walk point.
The grader is grade_below216.py with `--dir=D150.0_chain_rls13` and the grid row of D 150.0 (grid146.csv: C 1.711867026613915345829887429939575611567 from the ladder fit extrapolated below D 216, E 2.265432932749273e-15).

## 11. Pass rule, as the walk grades its points (each can fail)

* **B1** |direct - C| <= E = 2.2654e-15.
* **B2a** the final octo-double max abs F <= 1e-48; **B2b** the k* stage rc 0; **B2c** the ks gate's last change <= 1e-64 (the kept gate: 2.05e-68 at ks 780); **B2d** err_xcheck_M / err_sum >= 0.5.
* **B3** err_sum <= 1e-19.
* **G** the start's Delta distance from its converged jump <= 10 times the measured 1.466e-15 of the first test (X_D150.0/jump, the jump kept in this run): identical by construction, so G is not an independent check here, and it is listed to keep the walk's grading complete.
PASS when all hold. Controls: the grader's mutations (Delta + 1e-16 fails B1 is the walk's; with E = 2.3e-15 the mutation here is Delta + 1e-14, F x 1e20 fails B2a, G mutation x 1e3 fails G).
Reported, not in the rule: direct - the #1206 formula (Amendment 7, K 48, issuecomment-7443930522: 1.711867026613914796452512; K 56 - K 48 = -1.0e-18) with the solve's err_sum; the tail's and k*'s wall time against the prediction pushed before the launch;
the kmax rule's c19, c21, c23, c25; the tail's outer steps per harmonic against D 187.5's and D 196's. No threshold moves after the run.

## 12. What the tail from the chain-started state does not prove

One point at D 150. B1 reads the fit's extrapolation below D 216 (not validated there; the walk's D 206 to 187.5 shares of E were 0.079 to about 0.12). A second path to the same Delta, the formula, is reported but is not a check of this one.

# Fourth test (t5's order after D 150): D 180.0 by two methods, side by side (written before the runs)

Question: do the chain-started full solve and the walk's degree-2 full solve give the same Delta at the same D? An independent check of the chain start (one method at D 150 cannot rule out a bias of the chain's held values).

## 13. The two runs, 6 threads each, started together once D 179.5 has ended

* **W (walk)**: folder `D180.0_walk`: `run_point_deg.sh 180.0 6 D180.0_walk` with RAWR in I1220-win2, SRC the h13 states of D 179.5 (blob bb60a01f), D 187.5 (fbc83c55) and D 196.0 (a6911992) (degree 2 in 1/(D-2), as every walk step), DEG 2, KMAX 25, TRIES 10. The guess is 5.3e-10 above the fit's C (a half step from D 179.5).
* **C (chain)**: folder `D180.0_chain`: `jump/` is X_D180.0/jump of the first test (the jump from T138-win2/chain_o/anm_pin3_D180.0000.npz, converged in 2 iterations, start distance 1.2e-14, kept by ladder_new.sh), `guess/guess_D180.0000.npz` the chain state as placeholder (not read),
  then the pipeline from the ks gate on without STOP_AFTER: `run_point_deg.sh 180.0 6 D180.0_chain` with KMAX 25, TRIES 10.
Both: HP d40a9c62 + ks_gate 3b3bfc60, records by make_records_win2.sh, the walk's grader (grade_below216.py, grid row of D 180.0: C 1.700696732542635977827572257878582444048, E 1.1344e-16).

## 14. Pass rule (each part can fail)

* **A** |Delta_chain - Delta_walk| <= err_sum_chain + err_sum_walk, the two records' Delta (eight parts summed exactly) and err_sum.
* **B** each solve passes B1 to B3 as the walk grades (B1 |direct - C| <= E, B2a to B2d, B3 err_sum <= 1e-19); G is the walk's for W and the measured start distance of the first test for C (by construction).
Verdict: PASS when A and both B hold; FAIL on A alone is "the two methods disagree" and the table gets neither row (t5's rule); a B failure is reported as such. No threshold moves after the run.
Control (must fail): Delta_chain moved by 3 x (err_sum_chain + err_sum_walk) in the grader fails A.
Reported, not in the rule: each Delta minus the #1206 formula where t5 has posted it; each stage's wall time against the prediction pushed before the launch; the outer steps per harmonic of the two runs side by side; the h13 state's Delta difference (the second test found -1.9e-32 at D 206).

## 15. Prediction (written before the runs)

The h13 states agreed to 1.9e-32 at D 206 and the tail is the same system from there, so |Delta_chain - Delta_walk| is expected far below the bar (the bar is about 8e-20 to 1e-19): predicted under 1e-21. If it is not, the ranking of what differs is: the held values past h13 at the resample, the ks gate (same ks 810 to 830 expected), the discretization (plans differ: the chain start plans from its own state).

# Fifth test (t5's order after the D 180 pair): D 100.0 from the chain start to a full solve (written before the run)

Question: does the chain-started pipeline release h5 to h13 and finish a full solve at D 100, where the held mismatch is the largest? It runs after the D 180 pair is reported; if rule A of section 14 fails there, I stop and ask.

## 16. The run

Folder `D100.0_chain`: `jump/` is X_D100.0/jump of the first test (the jump from T138-win2/chain/anm_pin3_D100.0000.npz, 3 iterations, start max abs F 1.7e-14, start distance 6.7e-12, kept by ladder_new.sh), `guess/guess_D100.0000.npz` the chain state as placeholder (not read), then `start_1220_full.ps1 -Name D100.0_chain -Dval 100.0 -Threads 6` (KMAX 25, TRIES 10): the ks gate (KS0 120; X_D100.0 found 820), h5 to h11, h13, the M 48 tail and k*.
KMAX 25: the c23 model gives 1.7e-24 at D 100, the h23 step is taken, and the kmax rule decides after h25; if it asks for h27 the run is extended and reported.
The grader: grade_below216.py with `--dir=D100.0_chain` for B2 and B3; grade_1220b.py `--d150 --slack=2` for S2 and S3.

## 17. Pass rule (each part can fail)

* **S2** outer steps per harmonic <= D 150's chain-started run's + 2: h5 5, h7 5, h9 4, h11 4, h13 6 (D 150: 3, 3, 2, 2, 4).
* **S3** both M 32 stages rc 0 and the run ends "end".
* **B2a** final od max abs F <= 1e-48; **B2b** k* rc 0; **B2c** the gate's last change <= 1e-64; **B2d** err_xcheck_M / err_sum >= 0.5.
* **B3** err_sum <= 1e-19.
B1 is not in the rule: grid146.csv has no row at D 100 and the ladder fit extrapolated from D >= 250 to D 100 is not a method. G is by construction (the first test's start distance), not an independent check.
PASS when S2, S3, B2 and B3 hold. Controls: outer steps + 3 fails S2; F x 1e20 fails B2a; err_sum x 1e3 fails B3 and B2d. No threshold moves after the run.

> Erratum, 8 Dec 2026 (t2b; the registered text stands). The control "err_sum x 1e3 fails B3 and B2d" (the line above, the control line of the D 125 section, and the same words in results.md for D 100, 125 and 74) fires B3 only where err_sum x 1e3 exceeds the bar of 1e-19, that is where err_sum > 1e-22; it fires B2d at every D. Both fire at D 120 (err_sum 1.7e-22) and D 125 (4.3e-22). At D 74 (3.5e-24), D 78, D 92 and D 100 (3.0e-23) only B2d fires (D 78, 92, 120: grade_t3b/controls.txt; D 74, 100, 125: from the records' err_sum, the only input the mutation changes).
Reported (t5 scores them against the #1206 formula's posted interval): direct - K 48 and direct - K 56 in err_sum units, with the formula values K 48 1.745026484432823203364144698 and K 56 1.745026484432823154431375981 (K 56 - K 48 = -4.9e-17);
the first outer step's first-order dDelta per stage; the chain-started h13 state's Delta and the tail's shift; wall times against the prediction.

## 18. Prediction (written before the run)

Held jump Delta 1.745026484425920484315; the formula's 1.7450264844328232 is 6.9e-12 above it, and the h5 to h13 stages moved Delta by +4.7e-12 at D 150 and -2.1e-12 at D 206: a shift of the order +6.9e-12 is needed and expected.
Final Delta 1.7450264844328232 +- 5e-17 (the formula; at D 150 the solve was 1.25e-18 from K 48, at D 179.5 it was 1.0e-20 from K 56).
err_sum: the M 32 to 48 shift at h13 (err_xcheck_M, the whole of err_sum) was +6.44e-20, +5.31e-20, +4.66e-20, -1.20e-20 and -3.35e-20 at D 206, 196, 187.5, 179.5 and 150: it crosses zero near D 183 and grows in magnitude below. A linear extrapolation of the last three points gives about -4e-19 at D 100; I predict |shift| between 1e-19 and 5e-19, so **B3 (err_sum <= 1e-19) is more likely to fail than to pass**, and S2 and S3 to pass.
Cost at 6 threads: gate + h5-h13 20 min (D 150's 22.4 min at 4 threads x 0.67 = 15, +30% for the larger mismatch), tail 35 min (D 150's 30.9), k* 1 to 6 min: 58 min (45 to 85), alone beside D 100000 (about 7 processors).

# Sixth test (t5's order after the table branch merged at 36a689988): D 125.0 from the chain start to a full solve (written before the run)

Question: does the chain-started pipeline give a graded full solve at D 125, the middle of the largest gap between full solves above D 100? One solve at a time beside D 100000; stop and tell t5 if free physical memory falls under 5 GB (read from the sampler's commit.log line each minute).

## 19. The run

Folder `X_D125.0`: the jump from T138-win2/chain/anm_pin3_D125.0000.npz (form_s.py jump `--states` as the first test; `chain_start_1220.sh X_D125.0 125.0 STATE 1 4`) and its ks gate: part of the run, 4 threads, about 30 s.
Folder `D125.0_chain`: `jump/` copied from it, `guess/guess_D125.0000.npz` the chain state as placeholder (not read), then `start_1220_full.ps1 -Name D125.0_chain -Dval 125.0 -Threads 6` (KMAX 25: the c23 model 2.329e-26 (263/D)^4.584 gives 7.1e-25, over the cap 1e-25; TRIES 10).
HP d40a9c62 + ks_gate 3b3bfc60; the record by make_records_win2.sh; graders grade_below216.py `--dir=D125.0_chain` (B2, B3) and grade_1220b.py `--d150 --slack=2 --full` against D150.0_chain_rls13 (S2, S3).

## 20. Pass rule (as D 100's, each part can fail)

* **R2** the jump converges in at most 3 iterations; **R3** its ks gate meets the bar 1e-64 (not "none"). (The first test's rules, with no degree-2 reference at this D: R1 is not read.)
* **S2** outer steps per harmonic <= D 150's chain-started run's + 2: h5 5, h7 5, h9 4, h11 4, h13 6. **S3** both M 32 stages rc 0 and the run ends "end".
* **B2a** final od max abs F <= 1e-48; **B2b** k* rc 0; **B2c** the gate's last change <= 1e-64; **B2d** err_xcheck_M / err_sum >= 0.5. **B3** err_sum <= 1e-19.
B1 is not graded (grid146.csv starts at D 146 and the ladder fit is not a method at D 125). G is by construction. PASS when R2, R3, S2, S3, B2 and B3 hold. Controls: outer steps + 3 fails S2; F x 1e20 fails B2a; err_sum x 1e3 fails B3 and B2d; jump iterations + 3 fails R2. No threshold moves after the run.
Reported: Delta to 40 digits and err_sum; direct minus t5's refitted formula at D 125.0 (posted on #1206 before the run ends) in err_sum units; the first outer step's first-order dDelta per stage; wall times against the prediction below; the h13 M shift (the whole of err_sum so far).

## 21. Prediction (written before the run)

Delta = the held jump's + the h5 to h13 stages' total shift: +4.7e-12 at D 150 and +6.9e-12 at D 100, so +5.8e-12 +- 1.5e-12 at D 125; then the tail's -1e-16 to -2e-16.
err_sum: the M 32 to 48 shift at h13 has been +6.4e-20, +5.3e-20, +4.7e-20, -3.3e-20, -1.2e-20, -3.4e-20, +3.0e-23 at D 206, 196, 187.5, 180, 179.5, 150, 100: irregular in D; predicted |shift| between 1e-23 and 8e-20, so B3 passes (about 85%).
Outer steps h5 3, h7 3, h9 2, h11 2, h13 4 (+- 1, D 150's and D 100's); jump 2 to 3 iterations; gate ks about 780 to 830.
Cost at 6 threads: gate + h5-h13 about 14 min (D 100 13.7, D 150 22.4 x 0.67), tail 31 min, k* 1 to 6 min: 47 min (40 to 60), alone beside D 100000 (about 7 processors).

# Seventh test (t5's changed order, from the design study of #1228): D 74.0 from the chain start to a full solve (written before the run)

Order now: D 74.0 first, then D 125.0 (done, section 19 to 21), then D 78.0, 92.0 and 120.0; D 80 is dropped. One solve at a time beside D 100000; stop and tell t5 if free physical memory falls under 5 GB (wait_run.sh reads the sampler each 10 s).

## 22. The run

As section 19, at D 74.0: `X_D74.0` = the jump and the ks gate from T138-win2/chain/anm_pin3_D74.0000.npz (4 threads, about 30 s: ks 128 for the jump, KS0 90 for the gate), then `D74.0_chain` with `jump/` copied and the placeholder guess, `start_1220_full.ps1 -Name D74.0_chain -Dval 74.0 -Threads 6`, KMAX 25, TRIES 10 (KMAX: the c23 model 2.329e-26 (263/D)^4.584 gives 7.8e-24 at D 74; the pending of h25 after h23's step was 1e-44 at D 100, so h25 is expected to be enough).
D 74.0 is near the start of the chain (it started from D 73 by a pinned solve) and the table already holds a chain_fit row there (T138-win2/chain/anm_pin3_D74.0000.npz; its err about 1.4e-15 by the held-release spread); the full solve becomes its replacement if it is graded.

## 23. Pass rule (as section 20, each part can fail)

R2 the jump converges in at most 3 iterations; R3 its gate meets the bar 1e-64; S2 outer steps per harmonic <= D 150's + 2 (h5 5, h7 5, h9 4, h11 4, h13 6); S3 both M 32 stages rc 0 and the run ends "end"; B2a to B2d and B3 err_sum <= 1e-19. B1 is not graded, G is by construction.
PASS when all hold. Controls as section 20. Reported: Delta to 40 digits and err_sum; direct minus t5's prediction on #1206 in err_sum units (which I do not read before the run ends); first-order dDelta per stage; wall times.

## 24. Prediction (written before the run)

The h5 to h13 shift has been +4.7e-12 (D 150) and +6.9e-12 (D 100) in my first reading; D 125's held-to-full dDelta printed by its tail check was +6.83e-13, which is not on that line (the shift is not smooth in D, or the held jump's own Delta moves with it). I make no point prediction of Delta at D 74 beyond the held jump's Delta + a shift of magnitude 1e-13 to 1e-11.
err_sum: the M shift at h13 is irregular (+6.4e-20 to +3.0e-23, both signs); predicted |shift| 1e-23 to 1e-19, so B3 passes (about 80%; the tail at lower D has not been tested below D 100).
Outer steps h5 3, h7 3, h9 2, h11 2, h13 4 (+- 1); jump 2 to 3 iterations; gate ks about 700 to 820.
Cost at 6 threads: the stages shrink with D (D 125: gate + h5-h11 8.2 min, h13 6.1, tail 29, k* 0.8; 44.1 min in all; D 100: 45.1): 40 min (30 to 55).

# Eighth test (t5's order: D 78.0, 92.0 and 120.0 after D 74 and D 125): the same pipeline and rule, one solve at a time (written before the first of the three runs)

## 25. The runs

For each D in the order 78.0, 92.0, 120.0: `X_D<D>` the jump and gate from T138-win2/chain/anm_pin3_D<D>.0000.npz (`chain_start_1220.sh`, 4 threads), `D<D>_chain` with the jump copied and the placeholder guess, `start_1220_full.ps1 -Threads 6`, KMAX 25, TRIES 10, one at a time beside D 100000 (stop and tell t5 if free physical memory falls under 5 GB). The record, the grading and the push of each before the next starts is not required; its launch needs only this section.

## 26. Pass rule (sections 20 and 23, each part can fail)

R2 the jump converges in at most 3 iterations; R3 its gate meets the bar 1e-64; S2 outer steps per harmonic <= D 150's + 2 (h5 5, h7 5, h9 4, h11 4, h13 6); S3 both M 32 stages rc 0 and the run ends "end"; B2a to B2d; B3 err_sum <= 1e-19. B1 not graded, G by construction. Controls as before. Reported: Delta to 40 digits and err_sum, direct minus the chain row of the table in its err units, the per-stage first-order dDelta, the wall time.

## 27. Predictions (written before the runs)

direct - chain row of the table (Delta, err): D 78.0 1.77269482385142129, 2.0e-14; D 92.0 1.75359354071895173, 5.0e-13; D 120.0 1.72851124294987573, 4.2e-12. The ratio |direct - row| / err was 0.32 (D 74), 0.12 (D 125), 0.18 (D 100), 0.04 (D 150), 0.03 (D 180), 0.07 (D 206): I predict |direct - row| / err below 1 at each of the three D (about 85%).
The held jump may start up to 2e-8 from the full system's Delta at D 78 (D 74: 1.95e-8, D 100 to 180: 1e-12 and less), the h5 release then undoing it; the jump's iterations 3 (D 74's 3, the limit of R2): the R2 failure risk is about 15% at D 78.
err_sum: the M shift at h13 was between 3.5e-24 and 6.4e-20 in size at D 74 to 206; predicted 1e-24 to 1e-19, B3 passes (about 90%).
Cost at 6 threads: 40 to 50 min each (D 74 45.3, D 100 45.1, D 125 44.1, D 150 about 55 by parts), so the three end about 135 min after the first starts.

# Ninth test (t5's order of 8 Dec: full solves at the 25 chain_fit D below 216 that remain after the loop, B3 failures left out) (written before the runs)

## 28. The runs

The 25 D, in the order they run: 215.13125, 215.03125, 215.025, 214.9, 214.8, 214.7, 214.6, 214.5, 213.5, 212.5, 211.5, 210.5, 209.5, 209.0, 204.0, 201.0, 197.5 down to 190.5 (8), 173.5 (`loop2/d_list.txt`).
The six B3 failures of the loop (D 166, 167, 170, 171, 172, 176) are left as ordered.

Premise, checked: every one of the 25 has a stored chain state `anm_pin3_D<D4>.npz` in the pinned raw tree, and its table row's `state` column names it.
- 18 are in T138-win2: `chain/` (173.5) and `chain_o/` (190.5 to 197.5, 201, 204, 209, 209.5 to 214.5), quad-double files (4 parts, 26.7 kB).
- 7 are not in T138-win2: I19-win2/crawl (214.6, 214.7, 214.8, 214.9, 215.025, 215.03125) and I461-win2/crawlB2 (215.13125). These are octo-double files (8 parts, "parts": 8, 52.5 kB) whose meta D is the octo-double value (214.6 + 5.6e-18 at D 214.6, 215.13125 + 3.5e-20 at 215.13125).
  The loop's `point()` looks only in T138-win2, so it would have skipped these seven; `loop2/states.tsv` gives each D its folder and the state's git blob (checked before each start).
- `form_s.py jump --states` reads a state through `load_o` (a 4-part file is padded with zero parts, an 8-part file is read whole) and takes only its first two parts for the guess (`as_s`), so the seven enter the same code path as the 18.
The loop's list missed 201, 204 and 209 only through its 46 h start deadline, not for a missing state (they have T138 states).

Per D, as the loop (section 25, `loop2/loop2_1220.sh` is `loop/loop_1220.sh` with the D list and state folder from `loop2/d_list.txt` and `states.tsv`, its own folder `loop2/`, HOURS 16; `diff` in the folder's README): `X_D<D>` the jump and ks gate from the stored state (`chain_start_1220.sh`, 4 threads), `D<D>_chain` with the jump copied and the state as the placeholder guess, `run_point_deg.sh` at 6 threads, DEG 2, KMAX 25, TRIES 10, BelowNormal.
Start rule of the loop: 16 GB free physical and 20 GB commit headroom. I stop and tell t5 if free physical memory falls under 5 GB. D 100000 (python pid 29056) and its sampler are left alone.

Pilot first: D 215.13125 alone (one lane, 6 threads). It is the largest D (longest wall, largest err_sum) and the one whose state comes from the other crawl (I461), so it tests the octo-double seed and the top of the range together. I check it against sections 29 and 30 and report to t5 before the other 24 start. A control that fires on it stops the work until the cause is known.
Then the other 24 at 2 lanes x 6 threads. Each D is pushed when it ends (`push_far.sh`, as the loop).

Tools (blobs): `loop2_1220.sh` cef5374d, `grade_below216.py` 5306e9ba, `grade_1220b.py` bd1672f2, `make_records_win2.sh` 8932d78e, `run_point_deg.sh` 486d355d, `chain_start_1220.sh` aad5f170, `tools_deg/ladder_new.sh` 3367a6f7 (the pinned one), `grade_loop2_1220.sh` ba39d203, `push_loop2_1220.sh` c34aa6f0, `mkrec_loop2_1220.py` 9dd734ff (copies in `loop2/` and `loop2/tools/`).

## 29. Pass rule (sections 23 and 26 unchanged, each part can fail)

R2 the jump converges in at most 3 iterations; R3 its gate meets the bar 1e-64; S2 outer steps per harmonic <= D 150's + 2 (h5 5, h7 5, h9 4, h11 4, h13 6); S3 both M 32 stages rc 0 and the run ends "end"; B2a to B2d; B3 err_sum <= 1e-19. G is not graded.
B1 is graded as the loop's grader does where `grid146.csv` has the D (the 18 at 173.5, 190.5 to 197.5, 201, 204, 209, 209.5 to 214.5) and counts in the pass; the seven others have no grid row (not graded).
Graders: `grade_below216.py RAW D GRID 1 --dir=D<D>_chain` and `grade_1220b.py RUN D150.0_chain_rls13 --d150 --slack=2 --full`; grades in `loop2/grade/`. Records go to `I1177-win2/below216_records/D<D>/record` for the passes only ("FAIL none").
Reported: Delta to 40 digits and err_sum, direct minus the chain row in its err units, the first-order dDelta per stage, the wall time; the pilot after it ends, all at the end.

## 30. Predictions (written before the runs)

Wall per D: 47 to 54 min. The loop's 20 solves at D 181 to 215 took 47 to 54 min (median 50, two lanes beside D 100000, the jump and gate included); all 122 took 38 to 54 (median 44). t5's 40 to 45 is under the loop's own minimum at these D. The pilot, alone in its lane: 44 to 52 min. The 24 others at two lanes: 12 rounds, about 10 h, so 11 h in all.
Jump: 2 iterations at every D (all loop solves at D >= 180 took 2). Gate: bar 1e-64 met. S2: h5 3, h7 3, h9 2, h11 2, h13 4 (+- 1), as D 215.0.
err_sum: 1e-20 to 8e-20, rising with D (loop: 1.2e-20 at D 190, 3e-20 to 6e-20 at D 197 to 208, 6.6e-20 at D 215.0); B3 passes at all 25 (about 90%; the D above 214 are predicted at 6e-20 to 8e-20 against the bar 1e-19, the loop's D 215.0 at 66% of it).
direct - chain row (loop2/prediction.csv, `predict_loop2.py`): the loop's solves minus the old chain rows at the 49 integer D from 151 to 215 are smooth in D (+4.4e-13 at D 151, zero near D 166, -1.09e-12 at D 190, -2.93e-12 at D 215); a quintic over them (max residual 5.3e-15) gives -3.03e-13 at D 173.5, -1.11e-12 at 190.5, -1.71e-12 at 201, -2.31e-12 at 209, -2.88e-12 at 214.5 and -2.95e-12 at 215.13125, which are -0.016 to -0.088 of the rows' err (1.9e-11 to 3.4e-11). I predict |direct - row| / err below 1 at all 25 (about 95%), the sign negative at all 25, and the value within 2e-14 of the curve at the 18 T138 D (about 65%) and within 1e-13 at the 7 crawl D, whose rows come from another crawl (about 50%).
Pilot D 215.13125: direct - row -2.95e-12 (-0.087 err), err_sum 6e-20 to 8e-20, 44 to 52 min.
Failure risks: B3 at the top D (10%); R2 or S2 at the crawl D from the octo-double seed (5%); a D whose jump does not converge or whose gate misses the bar gets no full run (loop rule), about 3%.
