# I1220-win2/results.md: a full solve below D 216 started from the stored chain state (jump and ks gate only)

Run 18:20:42 to 18:22:46 UTC 5 Dec 2026 on win2, 4 threads, BelowNormal, one case at a time, beside D 187.5 and D 100000 (untouched). Criteria: criteria.md (pushed 4f62a824b before any run).
Grade: grade.txt (tools/grade_1220.py; mutations `--mutate=dist` and `--mutate=iters` make R1 and R2 fail at all three D).

| D | chain state | start max abs F: chain / degree-2 | Delta distance from own converged jump: chain / degree-2 | iterations | ks gate (change at the last step) | R1 / R2 / R3 |
|---|---|---|---|---|---|---|
| 206.0 | T138-win2/chain_o | 2.77e-14 / 1.45e-8 (5.2e5x) | 6.1e-14 / 2.93e-8 (4.8e5x) | 2 / 3 | 740 (3.45e-65), same as reference | pass |
| 216.13125 | I461-win2/crawlB3 | 3.98e-14 / 2.47e-8 (6.2e5x) | 2.2e-13 / 2.98e-8 (1.3e5x) | 2 / 3 | 760, same | pass |
| 228.13125 | I603-win2/chain | 5.12e-14 / 1.15e-7 (2.3e6x) | 3.5e-13 / 1.83e-8 (5.3e4x) | 2 / 3 | 770, same | pass |

Wall time per case: jump 8 to 10 s, gate 13 to 14 s (the degree-2 guess alone took 14 s at D 206 before its jump).

Controls: C1 (chain state of D 207.0 as the start at D 206.0) FIRES: start max abs F 2.6e-5, 12 steps and a second ladder stage without converging (NOT converged), Delta 2.4e-4 off. C2 (p block of the last
node x 1.01) DOES NOT FIRE: start max abs F 1.26e-3, but the first Newton step repairs it (|F| 1.4e-21 after it 0), 2 iterations, Delta distance unchanged at 6.1e-14. By the written rule the verdict reads
"the rule did not discriminate": R1 (Delta distance) and R2 (iterations) cannot see a wrong block that Newton fixes in one step. The start max abs F, which is not in the rule, does see it (1.3e-3 for C2 against 2.8e-14 for the chain start).

## What the converged jump holds

The jump holds harmonics 5-13 at the start's values (`--held 1`). The chain's are the 1/n fit's (held_fit.json), the degree-2 guess's are fitted from full solves, so the two converged jumps differ:

| D | converged jump Delta, chain start | degree-2 start | difference | the full system (kfreeze 13) at the held solution: max abs F, first-order dDelta (chain / degree-2) |
|---|---|---|---|---|
| 206.0 | 1.6936161449058641504 | 1.6936161449041779217 | +1.69e-12 | 1.4e-22, +1.13e-10 / 5.4e-24, -4.2e-13 |
| 216.13125 | 1.6913130332711685651 | 1.6913130332687915253 | +2.38e-12 | 1.5e-22, +1.35e-10 / 5.1e-24, -4.2e-13 |
| 228.13125 | 1.6888468398416212629 | 1.6888468398381705565 | +3.45e-12 | 1.5e-22, +1.60e-10 / 2.9e-24, -1.8e-13 |

At D 206 today's full solve ended at 1.693616144903736113: the chain-started held jump sits 2.1e-12 above it, the degree-2 one 4.4e-13 above. So the stages after the jump (h5-h11, h13, the tail) start 5 times
farther in Delta and about 27 times higher in the full system's max abs F; they are not run here, and no result of this test says they converge in as few steps.

## Beyond the order (exploratory, not in the rule): the stored chain states at D 180.0, 150.0 and 100.0

Run 18:25:30 to 18:26:40 UTC, same script and 4 threads (X_D180.0, X_D150.0, X_D100.0; tools/run_1220_low.sh). No degree-2 start exists at these D here, so R1 and R3 have no reference; the numbers only.

| D | chain state | start max abs F | Delta distance from own converged jump | iterations | ks gate | the full system (kfreeze 13) at the held solution: max abs F, first-order dDelta |
|---|---|---|---|---|---|---|
| 180.0 | T138-win2/chain_o | 9.3e-14 | 1.2e-14 | 2 | 810 (6.9e-71) | 1.3e-22, +8.4e-11 |
| 150.0 | T138-win2/chain | 1.0e-13 | 1.5e-15 | 2 | 780 (2.1e-68) | 1.1e-22, -7.8e-10 |
| 100.0 | T138-win2/chain | 1.7e-14 | 6.7e-12 | 3 | 820 (1.1e-71) | 3.2e-19, -1.2e-6 |

(Delta distance: |start Delta - converged Delta| of the same run, from jump.log; the first Newton step moves Delta by -3.0e-13 at D 180, -8.7e-12 at D 150, -2.9e-11 at D 100, then back by about as much: the converged Delta is near the start's.)
The held-harmonic mismatch of the chain state grows as D falls: the full system's first-order dDelta at the held solution is +1.1e-10 at D 206, +8e-11 at D 180, -7.8e-10 at D 150 and -1.2e-6 at D 100 (the degree-2 start at D 206: -4.2e-13).

# Second test: D 206.0 through h13 from the chain-started jump (criteria.md sections 6 to 8; D206.0_chain_rls13, grade.txt there)

Run 18:31:17 to 18:54:02 UTC 5 Dec, 4 threads, BelowNormal, beside D 187.5's M 32 h13 stage and tail and D 100000.

| rule | result |
|---|---|
| S1 \|Delta_h13 chain-started - today\| <= 6.444e-20 (today's err_sum) | -1.9e-32 (3e-13 of err_sum): 1.6936161449037362408944176493 both; the two h13 states differ by 3.3e-25 at most in any unknown (4.7e-24 scaled) |
| S2 outer steps per harmonic <= today's + 1 | h5 3 (today 3), h7 3 (2), h9 3 (2), h11 2 (1), h13 4 (3): every harmonic at today's + 0 or + 1, h7, h9, h11, h13 at the limit |
| S3 both stages rc 0, stopped after rls13 | pass |
| K1 D 196's h13 Delta as the reference | fires (2.5e-3 off) |
| K2 mutations: Delta + 2e-19, outer steps + 2 | S1 and S2 fail |

PASS. The first outer step's first-order dDelta per stage (what the release moves Delta by), chain-started against today's: h5 -1.42e-11 / -2.89e-13, h7 +3.47e-11 / -1.49e-13, h9 -2.27e-11 / -3.96e-15,
h11 +2.16e-14 / +1.11e-16, h13 +2.03e-14 / +1.13e-16: 50 to 6000 times larger, as the held jump's 2.1e-12 mismatch predicted (their sum, -2.1e-12, is the drop from the held jump to the h13 state).
Wall: ks gate and h5-h11 15.4 min (today 10.3), h13 7.3 min (today 6.7): 22.7 min against 17.0, 33% more. This run overlapped D 187.5's h13 stage and tail at 4 threads each; today's D 206 ran beside D 100000 only,
so the contention share of the 33% is not separated.

# D 150.0 the same way (criteria.md section 9; D150.0_chain_rls13, grade.txt there)

Run 18:54:37 to 19:16:59 UTC 5 Dec, 4 threads, beside D 187.5's tail and D 100000. State T138-win2/chain/anm_pin3_D150.0000.npz, jump X_D150.0/jump.
No full solve at D 150, so S1 is not read. S2 (outer steps <= the D 206 chain-started run's + 1: limits h5 4, h7 4, h9 4, h11 3, h13 5): h5 3, h7 3, h9 2, h11 2, h13 4: pass. S3: both stages rc 0, stopped after rls13: pass.
The first outer step's first-order dDelta per stage, D 150 / D 206 chain-started: h5 -4.85e-12 / -1.42e-11, h7 +1.44e-11 / +3.47e-11, h9 -9.08e-12 / -2.27e-11, h11 +4.34e-15 / +2.16e-14, h13 +1.20e-14 / +2.03e-14;
the stages' total dDelta (h5 to h13) is +4.7e-12 at D 150 and -2.1e-12 at D 206. The jump's own "first-order dDelta of the full system at the held solution" (+1.1e-10 at D 206, -7.8e-10 at D 150) overstates the real h5-h13 shift by about 50 and 170 times.
Wall: ks gate and h5-h11 12.6 min, h13 9.8 min, 22.4 min in all.

# Third test: D 150.0 tail and k* from the chain-started h13 state (criteria.md sections 10 to 12; D150.0_chain_rls13, grade.txt there)

Tail and k* 19:46:16 to 20:18:03 UTC 5 Dec, 6 threads, BelowNormal, beside D 179.5 and D 100000 (the job.log line "job rc 0 m-H:S UTC" is the launcher's echo with its date format lost to cmd quoting; the run.log lines "tail rc 0 20:17:09", "kstar rc 0 20:18:03" are the record).

| rule | result |
|---|---|
| B1 \|direct - C\| <= E = 2.2654e-15 | direct 1.711867026613914795203556500270791869725, C 1.711867026613915345829887429939575611567: -5.506e-16 = 0.2431 E (predicted 0.24) |
| B2 | final od F 3.97e-54; k* rc 0; ks gate last change 2.05e-68; err_xcheck_M / err_sum 3.351e-20 / 3.351e-20 = 1.000 |
| B3 err_sum <= 1e-19 | 3.351e-20 (predicted 3e-20 to 6e-20) |
| G (by construction) | start distance -1.4656e-15, the measured value; the jump converged in 2 iterations, start max abs F 1.0e-13 |

PASS; controls: F x 1e20 fails B2a, guess x 1e3 fails G, Delta + 1e-14 fails B1 (4.2 E; the walk's 1e-16 is below E at D 150 and fires nothing).
kmax rule: c19 +8.96e-21, c21 +5.03e-23, c23 -2.649e-25 (model 3.1e-25), r 0.00561; h23 took one step, h25 released. The tail moved Delta by -2.27e-16 from the h13 state (predicted -1.3e-16 to -2.3e-16).
Against the #1206 formula: direct - 1.711867026613914796452512 (K 48) = -1.249e-18 = -37.3 err_sum; against K 56 (K 48 - 1.0e-18): -2.49e-19 = -7.4 err_sum. The solve lies 2.5e-19 below the K 56 value, outside the written K 56 - K 48 spread.
Wall: tail 30.9 min (predicted 47.7), k* 0.9 min (6.9: it needed no re-converge), 31.8 min against 54.6. The growth factor 1.2 I put on the tail from D 187.5 to D 150 was wrong: the tail was cheaper at D 150 than the 6-thread scaling of D 187.5's (39.7 min).

# Fourth test: D 180.0 by two methods (criteria.md sections 13 to 15; D180.0_walk, D180.0_chain, grade_pair.txt)

Both started 20:48:25 UTC, 6 threads each, beside D 100000. Walk: degree 2 from the h13 states of D 179.5, 187.5, 196 (guess +5.298e-10 from C, model +5.298e-10; jump 2 iterations); chain: the stored chain_o D 180.0 state's kept jump (start distance 1.2e-14, 2 iterations).

| | walk | chain |
|---|---|---|
| Delta | 1.700696732542635961546351275156348977894 | 1.700696732542635961546351275156348978039 |
| err_sum | 3.3383e-20 | 3.3383e-20 |
| B1 \|direct - C\| (C 1.700696732542635977827572, E 1.1344e-16) | 1.628e-17 = 0.1435 E | 1.628e-17 = 0.1435 E |
| B2: final od F; gate; err_xcheck_M / err_sum | 5.9e-53; 6.94e-71; 0.999 | 5.9e-53; 6.94e-71; 0.999 |
| wall (predicted) | 59.3 min (68): gate + h5-h11 6.5, h13 7.9, tail 39.3, k* 5.5 | 55.3 min (74): gate + h5-h13 15.6, tail 34.8, k* 4.9 |
| outer steps h5 h7 h9 h11 h13 | 2 2 2 1 5 (D 179.5 walk: 3 2 2 2 4) | 3 3 2 2 4 |

Rule A: |chain - walk| = 1.445e-37 against the bar 6.677e-20 (the two err_sums): PASS, 2e-18 of the bar. Control: chain + 3 x bar fails A (3.0000 bars). Both pass B1 to B3. Predicted difference under 1e-21; found 1.4e-37.
Against the #1206 formula (D 180.0: K 48 1.700696732542635961638244637, K 56 1.700696732542635961556086692): direct - K 48 = -9.189e-20 = -2.753 err_sum; direct - K 56 = -9.735e-21 = -0.292 err_sum (both solves, to the last printed digits).
The part of err_sum: err_xcheck_M, the signed M 32 to 48 shift of the h13 re-converge: -3.334e-20 at D 180.0 (err_resid 4.0e-23, err_tail 2.2e-27). The M shift by D: +6.44e-20 (206), +5.31e-20 (196), +4.66e-20 (187.5), -3.33e-20 (180.0), -1.20e-20 (179.5), -3.35e-20 (150): not a smooth trend (180.0 and 179.5 differ by 2.1e-20 in half a step),
so the note that it "crosses zero near D 183 and grows below" in the D 100 prediction is not supported by the D 180.0 point; the D 179.5 value is the low one of the series, not a monotone drop.

# Fifth test: D 100.0 from the chain start to a full solve (criteria.md sections 16 to 18; D100.0_chain, grade.txt and grade_s2s3.txt there)

21:48:58 to 22:34:04 UTC 5 Dec, 6 threads, beside D 100000 (about 7 processors), 45.1 min (predicted 58, range 45 to 85): gate (820) + h5-h11 9.0 min, h13 4.7, tail 30.6, k* 0.9 (it needed no re-converge).
The run's tool: start_1220_full.ps1; the background watcher shell was reaped by the Claude Code memory-pressure rule at about 22:00 (D 100000's process grew to 58 GB working set); the job itself, launched through WMI, was not affected and I read its end by polling.

| rule | result |
|---|---|
| S2 outer steps <= D 150's + 2 (h5 5, h7 5, h9 4, h11 4, h13 6) | h5 3, h7 3, h9 2, h11 2, h13 4: pass (the same as D 150) |
| S3 stages rc 0 and "end" | pass |
| B2a final od F | 1.86e-51: pass |
| B2b k* rc 0; B2c gate last change 1.1e-71; B2d err_xcheck_M / err_sum 0.999 | pass |
| B3 err_sum <= 1e-19 | 2.975e-23: pass (predicted 1e-19 to 5e-19, which said "more likely to fail": wrong by four orders) |
| controls | outer steps + 3 fails S2; F x 1e20 fails B2a; err_sum x 1e3 fails B3 and B2d; guess x 1e3 fails G |

direct 1.745026484432823112542608408529489380141. The M 32 to 48 shift of the h13 re-converge, which is the whole of err_sum, is +2.972e-23 here (against 1e-20 to 7e-20 at the other D): the series of that shift is irregular in D, so my linear extrapolation to -4e-19 had no basis.
Against the #1206 formula (D 100.0: K 48 1.745026484432823203364144698, K 56 1.745026484432823154431375981): direct - K 48 = -9.082e-17 = -3.05e6 err_sum; direct - K 56 = -4.189e-17 = -1.41e6 err_sum: the solve is 4.2e-17 below K 56, below the posted interval by 86% of its width (4.89e-17).
Stage first-order dDelta (the first outer step): h5 +6.43e-12, h7 +1.22e-12, h9 -7.49e-13, h11 -1.39e-15, h13 +3.02e-15, total +6.9e-12 = the held-to-full dDelta the tail check prints (+6.903e-12), which the formula-based expectation (+6.9e-12 from the held jump to the formula) also gave.
The h5 to h13 release from the largest held mismatch took as many outer steps as at D 150. c23 -1.325e-24 (model 1.96e-24), r 0.00234, h23 one step, h25 released. B1 is not graded (no grid row at D 100).

# Sixth test: D 125.0 from the chain start to a full solve (criteria.md sections 19 to 21; D125.0_chain, X_D125.0, grade.txt and grade_s2s3.txt there)

23:32:33 to 00:16:40 UTC 6 Dec, 6 threads, beside D 100000: 44.1 min (predicted 47, range 40 to 60): gate (750) + h5-h11 8.2 min, h13 6.1, tail 29.0, k* 0.8. The jump (X_D125.0): 3 iterations, start distance 1.02e-13, start max abs F 3.8e-14, gate 750 (5.98e-66).

| rule | result |
|---|---|
| R2 jump <= 3 iterations; R3 gate meets the bar | 3 iterations; ks 750: pass |
| S2 outer steps <= D 150's + 2 (5, 5, 4, 4, 6) | h5 3, h7 3, h9 2, h11 2, h13 4: pass |
| S3 stages rc 0, run ends | pass |
| B2 | final od F 5.46e-53; k* rc 0; gate 5.98e-66; err_xcheck_M / err_sum 1.000 |
| B3 err_sum <= 1e-19 | 4.260e-22: pass (predicted 1e-23 to 8e-20) |
| controls | outer steps + 3 fails S2; F x 1e20 fails B2a; err_sum x 1e3 fails B3 and B2d; guess x 1e3 fails G |

Delta 1.725192875903834132783473442032952030701, err_sum 4.2605e-22 (the M 32 to 48 shift at h13, -4.260e-22; err_resid 3.3e-29, err_tail 9.2e-27).
The h5 to h13 stages moved Delta by +6.83e-13 from the held jump (1.725192875903151180761): my predicted +5.8e-12 (the line through D 150 and D 100) was wrong by 5.1e-12; the shift is not smooth in D.
t5's prediction on #1206 (A8 K 48, 1.72519287590383413210795518; its value arrived in an hc message before my run ended and I saw it, after my criteria and prediction had been pushed (df6b52062); I used it for nothing in the run): direct - prediction = +6.755e-19 = 1586 err_sum.
First-order dDelta per stage: h5 -1.69e-12, h7 +6.26e-12, h9 -3.89e-12, h11 -2.4e-16, h13 +7.5e-15. c23 -5.537e-25 (model 7.1e-25), r 0.00433, h23 one step, h25 released.
Memory: D 100000's python (pid 29056) working set fell from 58.5 GB (23:06) to 22.2 (23:36) and 13.2 GB (00:06); free physical memory 45 to 54 GB; d100000_mem.csv here.

# Seventh test: D 74.0 from the chain start to a full solve (criteria.md sections 22 to 24; D74.0_chain, X_D74.0, grade.txt and grade_s2s3.txt there)

00:17:38 to 01:02:52 UTC 6 Dec, 6 threads, beside D 100000: 45.3 min (predicted 40, range 30 to 55): gate (790) + h5-h11 8.9 min, h13 3.0, tail 32.6, k* 0.8. The jump (X_D74.0): 3 iterations, start distance 1.949e-8 (start max abs F 4.6e-13), gate 790 (3.03e-69).

| rule | result |
|---|---|
| R2 jump <= 3 iterations; R3 gate meets the bar | 3 iterations; ks 790: pass |
| S2 outer steps <= D 150's + 2 (5, 5, 4, 4, 6) | h5 4, h7 2, h9 2, h11 2, h13 3: pass |
| S3 stages rc 0, run ends | pass |
| B2 | final od F 9.3e-53; k* rc 0; gate 3.03e-69; err_xcheck_M / err_sum 1.000 |
| B3 err_sum <= 1e-19 | 3.544e-24: pass |
| controls | outer steps + 3 fails S2; F x 1e20 fails B2a; err_sum x 1e3 fails B3 and B2d; guess x 1e3 fails G |

Delta 1.779440997502527240753154557891680717468, err_sum 3.5444e-24 (the M 32 to 48 shift at h13, -3.544e-24; err_resid 4.1e-55, err_tail 1.8e-29).
The held jump moved Delta by -1.949e-8 from the chain state's and the h5 release moved it back by +1.949e-8: the full solve's Delta is within 4.5e-16 of the chain row's (1.77944099750252768769, err 1.4e-15: 0.32 of its err; D 125: +5.8e-13 of 4.9e-12, 0.12). So at D 74 the held-harmonic solve is 1.9e-8 off the full system and the chain's own Delta was right: the "start distance" of the first test is the held system's artifact there.
First-order dDelta per stage: h5 +1.950e-8, h7 +1.3e-15, h9 -7.9e-16, h11 -3.8e-17, h13 +4.5e-17. c19 +5.75e-20, c21 -1.385e-22, c23 -3.56e-24 (model 7.8e-24), r 0.00241, h23 one step, h25 released.
Against t5's prediction on #1206 (which I did not read): to be scored by t5.

# Eighth to tenth tests: D 78.0, 92.0 and 120.0 from the chain start to a full solve (criteria.md sections 25 to 27; D78.0_chain, D92.0_chain, D120.0_chain and their X_D folders)

D 78.0 is the run of 6 Dec 01:04:25 to 01:48:45 UTC (44.3 min, predicted 40 to 50) that ended after the usage cut; D 92.0 (19:18:03 to 19:57:43 UTC, 39.7 min) and D 120.0 (19:19:28 to 20:02:13, 42.8 min) are the #1220 loop's. All three are graded by grade_t3b/ (my grader, written again from the criteria text; it reads the stored files and none of the loop's grader code; grade_t3b/README.md says what the two share).

| rule | D 78.0 | D 92.0 | D 120.0 |
|---|---|---|---|
| R2 jump <= 3 iterations | 3, start distance -1.860e-8 (start max abs F 8.8e-14) | 2, -8.519e-10 (1.6e-14) | 3, +5.191e-13 (3.3e-14) |
| R3 gate bar 1e-64 | ks 790, 3.06e-69 | ks 810, 7.22e-71 | ks 740, 3.96e-65 |
| G start distance <= 10 x its four nearest D's median | pass (limit 2.2e-7) | pass (6.5e-9) | pass (2.6e-12) |
| S2 outer steps h5 h7 h9 h11 h13 (limits 5, 5, 4, 4, 6) | 4 2 2 2 3 | 3 2 2 2 3 | 3 3 2 2 4 |
| S3 stages rc 0, run ends | pass | pass | pass |
| B1 | not graded (no grid row below D 146) | same | same |
| B2 final od F; k* rc 0; err_xcheck_M / err_sum | 3.1e-53; 0; 1.000 | 1.7e-50; 0; 0.997 | 1.0e-52; 0; 1.000 |
| B3 err_sum <= 1e-19 | 1.4423e-23: pass | 2.4136e-23: pass | 1.7022e-22: pass |
| controls (grade_t3b/controls.txt) | steps + 3 fails S2; F x 1e20 fails B2a; err_sum x 1e3 fails B2d; start distance x 1e3 fails G; jump iterations + 3 fails R2 | same | same, and err_sum x 1e3 fails B3 too (1.7e-19) |

Wall (min): gate + h5-h11 8.1, h13 2.9, tail 32.6, k* 0.7 at D 78; 7.3, 3.2, 28.4, 0.8 at D 92; 7.6, 6.0, 28.3, 0.8 at D 120.

Delta, from the record of each run:

| D | Delta | direct minus the chain row (hp/data/delta_all.csv) | row err | ratio |
|---|---|---|---|---|
| 78.0 | 1.772694823851426658561794696877508248449 | +5.369e-15 | 2.0e-14 | 0.268 |
| 92.0 | 1.753593540719058296655080240177235323765 | +1.066e-13 | 5.0e-13 | 0.213 |
| 120.0 | 1.728511242950407631175371861492219445802 | +5.319e-13 | 4.2e-12 | 0.127 |

The prediction of sections 25 to 27 (|direct - chain row| / err below 1, B3 passes, D 78 wall 40 to 50 min) holds at all three. D 78 has D 74's held-system offset (-1.86e-8, which the h5 release undoes); D 92 and D 120 start 8.5e-10 and 5.2e-13 away. The correction in this grader's controls: err_sum x 1e3 reaches B3 only where err_sum exceeds 1e-22, so "fails B3 and B2d" stated for D 74 above holds for B2d alone there (grade_t3b/README.md).

# Erratum, 8 Dec 2026 (t2b): the err_sum x 1e3 control

The sections of D 100, D 125 and D 74 (and the criteria sections 16 to 24) say "err_sum x 1e3 fails B3 and B2d". The mutation fires B3 only where err_sum x 1e3 exceeds 1e-19, that is where err_sum > 1e-22. It fires B2d at every D. The registered text above stands; this is the correction (criteria.md carries the same note after its line 158).

| D | err_sum | err_sum x 1e3 | fires | source |
|---|---|---|---|---|
| 74.0 | 3.5e-24 | 3.5e-21 | B2d | arithmetic on the record |
| 78.0 | 1.4e-23 | 1.4e-20 | B2d | grade_t3b/controls.txt |
| 92.0 | 2.4e-23 | 2.4e-20 | B2d | grade_t3b/controls.txt |
| 100.0 | 3.0e-23 | 3.0e-20 | B2d | arithmetic on the record |
| 120.0 | 1.7e-22 | 1.7e-19 | B3 and B2d | grade_t3b/controls.txt |
| 125.0 | 4.3e-22 | 4.3e-19 | B3 and B2d | arithmetic on the record |
