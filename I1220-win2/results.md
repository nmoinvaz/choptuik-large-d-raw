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
