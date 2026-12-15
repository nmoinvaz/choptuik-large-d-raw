# h22 desk: forecasts before the runs and their scoring

## Setup (written 2026-12-14 02:51 UTC)
Order of t5 (hc 02:47 UTC 14 Dec): the 22-node layout (one node at x 0.9875, node_half.py --side horizon) passed its null test on mm5 at D 3.016 (1 call, Delta moved 7.5e-23 against a 1e-14 bar). Option (a): venv-1153's kernel and my worktree's pilot and driver, plus one file from main 9781a75f4, `hp/i1153/node_half.py`; if it fails to import or to call into my pilot, stop and report, no patch. Option (b) (venv-main) is off. Queue after D 3.0150 of the 21-node walk ends (about 05:45 UTC), each step with README and forecast first:
(i) null test on this kernel at M 320: node_half.py `nh_D3.0160_M320.npz` start --side horizon, then pilot.py start dir --tag nh3160h22d --tol 1e-26 --min_cut 0 --it_max 3, no --D, no --Delta0. Pass: N1-N3 pass, converged, |Delta22 - Delta21| <= 1e-14 (Delta21 2.1522138118427589401711647786727944500936712308618). Also report Delta22 minus mm5's Delta22 (2.1522138118427589401712396995261506220218657180598), information. Fail: stop and report.
(ii) the converged M 384 state at 3.0150 -> node_half.py --side horizon -> pilot.py at the same D (no --D), the floor calls as the walk does. Report Delta22 - Delta21(M 384) and the block between x 0.975 and 0.9875.
(iii) the walk on from (ii)'s state with 22 nodes: 3.0145, then as i1153walkj2's list, the same rule (|M 384 - M 320| <= 5e-6 at each point, where M 320 is the 21-node row; say so in each report).
Units: `i1153walkj2` and `i1153floorj2` stopped unstarted (02:48 UTC); the unit `i1153h22` (run_h22.sh) waits for `i1153walkj`. The 21-node floor calls (run_floor384j_all.sh) are not queued by t5's order; open question to t5.

My readings, to be corrected if wrong:
- (ii)'s pilot: `--junk 8 --tol 1e-15 --floor_cut 10 --it_max 4`, no --start_max, no --D, no --Delta0 ("the floor calls as your walk does": the floor rule of t5's earlier floor call, `--junk 8 --tol 1e-15`, with the walk's `--floor_cut 10`). M 384 needs the junk removal at D 3.0150 (the removed sigmas are 9e-15 and below).
- (ii) passes if N1-N3 pass, converged (reason tol or floor), at most 4 calls and |F| at most 1e-12. There is no bar on Delta22 - Delta21 (reported; t5's forecast 1e-9).
- (iii) needs four states in one layout (`march_rn.py --build` takes Z1's nodes and refuses another layout). Z1 is the 22-node solved state of the point above; for 3.0145 the three others are the converged 21-node states of 3.0155, 3.0160, 3.0170 given the node by node_half.py and not solved again (their residual is node_half's N2/N3 block; the 22-node state of a converged 21-node state is a solution to the block between the new node and x0, 3e-9 forecast by t5). From 3.0125 on all four are solved 22-node states. The build and the bars are those of run_walk384j_ext.sh.
- The 21-node walk's floor calls (cont384j) are not run by this chain.

## Rulings of t5 (hc 02:52 UTC 14 Dec; recorded 02:53 UTC 14 Dec)
- (a) right: the (ii) flags are --junk 8 --tol 1e-15 --floor_cut 10 --it_max 4 at M 384.
- (b) right: one layout for the predictor; Z1 the solved 22-node state, Z2-Z4 the 21-node states given the node and not solved again (their new block is the horizon mismatch, about 1e-10 to 1e-9 at M 384, far below a copy step's error).
- (c) the 21-node floor calls of 3.018 to 3.0150: never, unless a quoted number needs them (at |F| 1e-13 their Delta are good to about 1e-13, far below the 3e-7 they are compared at). `run_floor384j_all.sh` stays unstarted.
- A trip of the 5e-6 bar in (iii): before ending the walk, check whether a 22-node M 320 row exists for that D (mm5 re-solves the 21-node rows from about 3.013 down if its 3.01090625 test moves Delta by more than 1e-10; t5 says by about 06:00). If one does, compare against it as well and report both differences; the walk ends only if the bar trips against the 22-node row, or no 22-node row exists.
Done as: `walk_check3.py` (selftest 13 cases ok) replaces walk_check2.py in stage 3. It reads `m320_22node_rows.csv` (columns D,Delta,source; Delta a decimal string; I write a row there by hand when t5 gives one, the file is data and may change while stage 3 runs). Pass: converged in at most 6 calls with |F| below 1e-12 and (inside the bar of the 21-node row, or a 22-node row of D exists and the point is inside the bar of it). Both differences are printed. A trip with no 22-node row of D ends the walk (the pilot's result is kept, a rerun of stage 3 skips the finished work and checks again, so a row added later restarts it).

## Forecasts (mine unless marked t5)
(i) null test, M 320, D 3.0160 (about 40 to 100 min):
- node_half's call into venv-1153's kernel works (series with which = 1, plan, set_segs) P 0.85; if it does not, it fails at the first call with an AttributeError or a bad shape, and I stop and report.
- `--mutate shift` exits 1 (N2 fails) P 0.95.
- N1-N3 pass P 0.85 (given the call works P 0.95).
- The pilot converges in 1 call P 0.65, 2 calls P 0.2, 3 calls or none P 0.15 (tol 1e-26 against a floor near 1e-27 on this platform).
- |Delta22 - Delta21| <= 1e-14 P 0.9 given a converged run (mm5: 7.5e-23); Delta22 minus mm5's Delta22 within 1e-20 P 0.7 (two kernels, same equations; the number is the size of the kernels' difference, a guess).
(ii) D 3.0150, M 384, 22 nodes (about 100 min: node_half about 5 min, calls of 2650 to 2800 s):
- t5: block between x 0.975 and 0.9875 about 3e-9 (1e-11 to 1e-7), |dDelta| about 1e-9 (1e-12 to 1e-7), 2 calls.
- Mine: N1-N3 pass P 0.85; 2 calls P 0.4, 3 calls P 0.25, 1 call P 0.1, 4 or more or a miss P 0.25; |Delta22 - Delta21| in 1e-12 to 1e-7 P 0.7 (the guess is t5's 1e-9; my band is not narrower: nothing in this machine's data says more); the block between within 1e-11 to 1e-7 P 0.7.
(iii) walk 22 nodes, 3.0145 to 3.0110 (about 3 h per point, calls of 2700 to 2800 s: 22 nodes against 21 adds about 5% by node count, a guess):
- Per point 4 to 5 calls P 0.65 (t5: 4 to 5 calls to 3.0115). The start |F| from the build at 3.0145 is near that of 21 nodes at the same step (2.3e-3 at 3.0150) P 0.7.
- M 384 (22) - M 320 (21 nodes) at 3.0145 about -5.1e-7 + dDelta22 (my 21-node trend x1.53 per 0.001, plus t5's (ii) forecast), so about -5e-7; every point inside 5e-6 down to 3.0125 P 0.8, down to 3.0115 P 0.45: the M 320 row is a 21-node row whose horizon series is cut by the same radius (t5's finding: M 320's last term 4.9e-5 at 3.0115), so the difference may grow with its error, and a miss of the bar then reads as M 320's horizon error, not M 384's failure. This is a guess (no number of mine bounds the M 320 error).
- The walk reaches 3.0115 P 0.4 and 3.011 P 0.3 (it ends at a miss, a non-converged point or a stop by t5).
- Timing: stage 1 ends about 06:30 UTC, stage 2 about 08:20, 3.0145 about 11:30, 3.0115 about 08:30 UTC 15 Dec at 3 h per point.

## 3.0150 departs from the pattern (read 05:08 UTC 14 Dec; the pilot log was not read at calls 1 and 2, 03:36 and 04:27: my lapse)
Call 1 (2935 s): 8 directions removed (sigma 1.1e-14, 2.2e-15, 5.1e-16, 3.8e-16, 1.6e-16, 8.6e-17, 3.7e-17, 4.3e-18; not a pair), max|dz| 1.2e4 -> 12.4, lam 1, |F| 2.32e-3 -> 6.44e-4, dDelta -3.4e-7. Call 2 (3027 s): 0 removed, the 8 weakest (8.8e-14, 7.7e-15, 1.0e-15, 7.1e-16, 3.7e-16, 1.6e-16, 1.2e-16, 2.0e-17) all with a Delta component of 1e-9 or more; max|dz| 125, lam 1/16, max|F| 6.44e-4 -> 8.18e-4, dDelta +6e-8. Earlier points after calls 1 and 2: 3.0160 8.3e-6, 5.0e-7; 3.0155 1.5e-6, 4.1e-8; step after removal 0.51, 0.14 (3.0170: 0.08).
My guess: the window of 8 is too small. t5's guess (hc 05:05): M 384's horizon radius (0.0280 against M 320's 0.0302 at D 3.016, falling about 0.001 per 0.001 of D) is reached by the 21-node layout near D 3.013-3.015; the residual then collects in the horizon block and no junk window helps; the 22-node layout does.
t5's rule (hc 05:05 and 05:07): at the end of call 3 (about 05:20): cut of max|F| by 10x or more -> no stop. Otherwise stop i1153walkj at that boundary, run fblocks.py on the checkpoint (--threads 8, residual only; report each block's largest |F| and top-band share). 2a (the horizon block holds the largest |F|): node_half --side horizon on the checkpoint, pilot on 22 nodes at D 3.0150 with the walk's junk flags (my one change: --start_max 1e-1); this is stage 2, stage 3 starts from it. 2b (any other block): 21 nodes from the checkpoint with --junk 16, --junk_delta_max 1e-9. Order (t5 05:07): stage 2 first, stage 1 (the M 320 null test) after stage 3's first point (mm5's null test at 3.016 M 320 passed: dDelta +7.5e-23, raw 7f8716dc5). Chain 2 (run_h22b.sh, STAGE2 names the stage 2 file; mock-tested: order and stop on a failing stage) replaces run_h22.sh.
Forecasts: call 3 does not cut max|F| by 10x P 0.75 (t5 0.75); 2a P 0.55 (t5 0.6).

## Call 3 of 3.0150 and the rule (05:21 UTC 14 Dec)
Call 3 (3021 s?): 0 removed, 8 weakest 1.2e-13 ... 1.9e-16 all with Delta content, max|dz| 45, lam 0.125, dDelta +1.1e-5; |F| 8.18e-4 -> 1.06e-3; the pilot ended itself at 05:17:34 (stop_lam: line-search factors 0.0625, 0.125); walk_check2 MISS (not converged, |F| 1.06e-3, Delta 1.07e-5 above the M 320 row); the walk unit ended and the chain unit i1153h22 was stopped. 3 calls, 9046 s.
fblocks.py (main 8b0eae05, sha 626cfd5df35949ed) on the call-3 checkpoint (h22/fblocks/ckpt3_D3.0150.out; controls plant:10 pass and noplant:10 exit 1 on converged 3.0155): largest |F| in block 0 (node 0, x 7.85e-5, f2) 1.06e-3, then block 14 (x 0.5) 5.3e-4, block 6 (x 0.005) 4.6e-4, block 15 (x 0.6) 3.6e-4; the horizon block 1.8e-7. Start state of the point (h22/fblocks/start_D3.0150.out): largest block 6 (2.3e-3), horizon block 7.7e-4. Converged 3.0155 (conv_D3.0155.out): blocks at 1e-17 to 1e-15 and 7e-14 at the last two nodes.
Scoring of forecasts: call 3 does not cut 10x (mine 0.75, t5 0.75): happened. 2a (horizon block largest; mine 0.55, t5 0.6): did not happen; rule 2b applies. t5's mechanism (the horizon series' radius, horizon block) is not what holds the largest |F| at call 3, but the horizon block was 7.7e-4 at the start (it may have been what call 1 cut).
2b started 05:20:52: i1153w16 (cont384j/run_walk384j_3150b.sh), pilot from the call-3 checkpoint, --junk 16. Forecast: first call about 3000 s (the window doubles the weak-subspace work: +5%? a guess); max|F| after call 1 below 1e-4 P 0.4; passes within 6 calls P 0.3; if not, the next suspects are junk_delta_max (Delta-bearing mixtures) and the 22-node layout for blocks near the horizon.

## 3.0150 restart from the start state (05:22 UTC 14 Dec; t5's hc 05:21)
i1153w16 (restart from the call-3 checkpoint, tag cj30150w16) was stopped at 05:21:54 after 1 min at t5's order: the checkpoint's Delta is 1.1e-5 off and the start would change together with the window. Started 05:22:08: unit i1153v16, cont384j/run_walk384j_3150c.sh, pilot from c30150qs (sha 438eda6e59899d2f, F 2.32e-3), --junk 16 (junk_delta_max 1e-9), tag cj30150v16, all other flags as the walk's; walk_check2 bar 1e-6.
Forecast (mine, written 05:23, before call 1 ends): call 1 ends 06:12 +-0:08 (the old call 1 took 2934 s; 16 weak directions instead of 8 cost a few percent); its state matches the old one up to the junk set, |F| after call 1 below 1e-3 P 0.8, below 1e-4 P 0.35; call 2 removes at least one direction P 0.6 (the old call 2 removed 0, its 8 weakest all carried Delta content at or above 1e-9); |F| below 1e-6 by call 3 P 0.3; converged in 6 calls P 0.25; stop_lam P 0.4. t5's rule: a miss (|F| not below 1e-6 by call 3, or stop_lam) goes to D 3.01525 from the converged 3.0155 state, --junk 16.

## 3.0150 with --junk 16, call 1 (06:12 UTC 14 Dec)
Call 1 of cj30150v16 ended 06:11:53 (2929 s from 05:22:40): 16 directions removed (sigma 2.0e-9, 2.0e-9, 1.9e-10, 1.8e-10, 6.8e-12, 6.8e-12, 1.6e-13, 1.6e-13, 1.1e-14, 2.2e-15, ... 4.3e-18), no weak direction with Delta content left, max|dz| 1.2e4 -> 4.0e-1, |F| 2.32e-3 -> 8.78e-7, Delta 2.1386198294712533 (5.28e-7 below the M 320 row). The first 8 of the 16 are the ones the junk 8 window left in (the old call 1 removed those of sigma 1.1e-14 and below).
Scoring: call 1 end 06:12 +-0:08 hit (06:11:53); |F| below 1e-3 P 0.8 hit, below 1e-4 P 0.35 hit (8.78e-7). The window of 8 was too small at D 3.0150; the window-hypothesis P 0.5 holds so far. Call 2 forecast (written 06:12): ends 07:01 +-0:08; |F| below 1e-12 after it P 0.5; converged within 3 calls P 0.7.

## Orders of t5, hc 06:15 UTC 14 Dec: window rule, junk_edge, stage 2 after the 21-node pass
- Pilot: main e1e775d8b's pilot.py (--junk_edge K; log only), installed beside the worktree's pilot as i1153/pilot_e1e775d8b.py (sha256 2ff52b08...; with main's nleq.py, which it imports; at the defaults it differs from fcf6368e's only in logging, replan_all, jac and damping options, all off). hp rev in its log lines still reads fcf6368e, the worktree's. node_half.py keeps importing the worktree's pilot.py.
- Window rule (replaces my 06:14 'step 8 per point'): start at 24, edge 8. For the next point, grow by 8 when some call's window is full and has no gap (junk_edge_sigma's value after the window under 100x the window's largest); keep it otherwise. At 40, full and no gap: stop at the call boundary and report. First call: the first w values of junk_edge_sigma must agree with sorted(junk_sigma + weak_kept_sigma) to 1e-2 relative, else drop --junk_edge and report. window_log.py --next implements it (selftest 7 cases, three mutants fail).
- Queue after the 21-node 3.0150 passes: stage 2 (run_h22_s2c.sh: node_half --side horizon on cj30150v16, pilot --junk 24 --junk_edge 8 --tol 1e-15 --floor_cut 10 --it_max 4; its Delta22 - Delta21 measures the 21-node row's horizon error at M 384), stage 3 first point 3.0145 (run_h22_s3c_walk.sh, window from window_next.txt), stage 1, the rest. Chain run_h22c.sh, unit i1153h22c, waits for i1153v16 to end and for 'point 3.0150 restart PASS'; mock-tested (order and failing stage).
- The stop at the call boundary at w 40 is enforced by me, reading each call's jsonl with window_log.py --next while a point runs.

## 3.0150 with --junk 16, call 2 (07:01 UTC 14 Dec)
Call 2 of cj30150v16 ended 07:01:02 (2949 s from 06:11:53; t_call 2902 s, t_jac 2887, t_lu 2.0, t_solve 0.08): 16 directions removed again (sigma 2.0e-9, 2.0e-9, 1.9e-10, 1.5e-10 ... 4.4e-17; no weak direction with Delta content), max|dz| 157 -> 6.9e-3, lam 1, |F| 8.78e-7 -> 2.21e-10 (cut 4000), Delta 2.1386199299278550 (M 384 - M 320 row 2.138620357629386 = -4.28e-7, bar 1e-6).
Near-null counts at call 2 (sigma below): 1e-15 6, 1e-14 7, 1e-13 8, 1e-12 10, 1e-11 12, 1e-9 14, 16 in all: the same as call 1, the window of 16 full again, so the count at D 3.0150 is at least 16 (censored).
Scoring: call 2 end 07:01 +-0:08 hit (07:01:02). |F| below 1e-12 after call 2 (mine P 0.5) did not happen (2.2e-10). Converged within 3 calls (P 0.7): decided by call 3.
Call 3 forecast (written 07:02): ends 07:50 +-0:08 (call 2 took 2949 s); |F| below 1e-12 after it P 0.7 (floors of earlier points 9e-14 to 5e-13; call 2's cut was 4000 at a full step); then walk_check2 passes (Delta within 1e-6 of the M 320 row) P 0.9 given convergence (-4.3e-7 now, the trend 3.018 -1.2e-7, 3.017 -1.8e-7, 3.016 -2.8e-7, 3.0155 -3.4e-7 extends to about -4.3e-7); the window stays full P 0.8 (no junk_edge in this run: its pilot is fcf6368e's, so the count stays censored).

R2 (D 3.011) received from t5 (hc 07:16 UTC): 22-node M 320 Delta 2.0803002094870903081684386516497209865793377161059 (|F| 1.134e-16, last dDelta +1.22e-11), added to m320_22node_rows.csv; Delta22 - Delta21 at 3.011 = -3.842e-7 (checked: -3.8417e-7 against the 21-node row 2.080300593658387).

## 3.0150 with --junk 16, call 3 (07:50 UTC 14 Dec)
Call 3 of cj30150v16 ended 07:50:09 (2947 s from 07:01:02): 16 directions removed (sigma 2.0e-9, 2.0e-9, 1.9e-10, 1.8e-10, 6.9e-12, 6.8e-12, 2.0e-13, 1.5e-13, 4.9e-14, 1.6e-15 ... 4.4e-17; none with Delta content), max|dz| 150 -> 3.86e-6, |F| 2.21e-10 -> 3.18e-11 (cut 6.94, the pilot logs 'not a floor': max|dz| above 1e-12), Delta 2.1386199299267861 (call 2 -> 3: -1.07e-12; M 384 - M 320 row -4.277e-7).
Near-null counts at call 3 (sigma below): 1e-15 6, 1e-14 7, 1e-13 8, 1e-12 10, 1e-11 12, 1e-9 14, 16 in all: the same at all three calls.
Scoring: call 3 end 07:50 +-0:08 hit. |F| below 1e-12 after call 3 (mine P 0.7) did not happen (3.18e-11). The window stayed full (P 0.8 happened). The cut is 6.9 per call from call 2 on, linear, not quadratic: F components along the 16 removed directions stay and are not reduced by the step (a guess).
Call 4 forecast (written 07:51; the first text said 07:52, the clock read 07:50:44 at the push): ends 08:39 +-0:08; |F| after call 4 about 4.6e-12 (rate 6.9; between 1e-12 and 1e-11), below 1e-12 P 0.15; converged (|F| < 1e-12) by call 5 P 0.65, by call 6 P 0.85; Delta moves by less than 1e-11 in the later calls P 0.9 (it moved 1.1e-12 in call 3).

## 3.0150 with --junk 16, call 4 (08:41 UTC 14 Dec): the point stalls at |F| 3.18e-11
Call 4 of cj30150v16 (07:50:09 to 08:41:02, 3053 s) computed its step (16 directions removed, max|dz| before the removal 149.8) and found no step: all 11 halvings of the junk-removed step failed the Armijo test, so the pilot ended 'line search, converged False' at state 3: |F| 3.18e-11, Delta 2.1386199299267858544..., 3 steps, 11934 s. walk_check2: converged False, M 384 - M 320 -4.277e-07 (bar 1e-6) -> MISS (run.out 08:41:02). Chain unit i1153h22c ended itself at 08:41:59 ('did not pass: no h22 chain'); nothing else runs.
Scoring: call 4 end 08:39 +-0:08 hit (08:41:02, 3053 s: 100 s later than call 3). |F| after call 4 about 4.6e-12 (P below 1e-12 0.15): there was no step, so |F| stayed 3.18e-11: miss. Converged by call 5/6 (P 0.65/0.85): did not happen.
fblocks.py (main 8b0eae05) on cj30150v16_D3.0150_M384_fail.npz (h22/fblocks/final_v16_D3.0150.out): largest |F| per block 1.5e-14 (node 0) ... 3.3e-14 (x 0.6), 6.2e-14 (x 0.7), 1.09e-13 (x 0.8), 1.07e-12 (x 0.9), 8.0e-12 (x 0.95), 3.18e-11 (x 0.975 and the horizon block, all four fields, top share 1.000 in f0 f1); the Delta row 1.35e-13. The residual grows toward the horizon and the floor is there: the horizon series (t5's 01:48 hypothesis), not the centre.
The window of 16 stayed full at every call (counts of sigma below 1e-15, 1e-14, 1e-13, 1e-12, 1e-11, 1e-9: 6, 7, 8, 10, 12, 14), so the count is censored at 16.
Open decision (t5): accept the state-3 point as the 21-node row at its floor and run stage 2 from it (cj30150v16_D3.0150_M384_fail.npz and .json: stage 2's script reads the converged name), or t5's D 3.01525 rule (its trigger, 'not below 1e-6 by call 3 or stop_lam', did not occur: |F| was 8.8e-7 after call 1 and the stop is a line-search stall at 3.2e-11).

## t5's word, 08:4x UTC 14 Dec: accept state 3 at its floor, run stage 2 now (A)
t5: state 3 stands as the 21-node 3.0150 M 384 reading at its floor (|F| 3.18e-11, horizon-limited; Delta moved 1.07e-12 between calls 2 and 3), not a table row. Run stage 2 from its _fail.npz with run_h22_s2c.sh as staged, then stage 3 from 3.0145 and stage 1 after stage 3's first point, as chain i1153h22c orders them, with the window rule; the PASS gate is replaced by this word; no D 3.01525. Only change: the staged s2c names the converged .npz, which does not exist, so I run run_h22_s2d.sh (a diff of one input name and two log texts) from chain run_h22d.sh (unit i1153h22d, the same stage order, no wait for a PASS line).
Forecasts (written before the start, clock 08:4x; all guesses unless said):
- node_half at M 384 on the 21-node state (the horizon-side series call has not run at M 384 on this kernel; stage 1's M 320 null test runs only after stage 3's first point): N1-N3 pass P 0.85; ends in 3-8 min.
- The pilot's start |F| (state 0): at least 3e-11, from the block between the new node and x0 (the stored node at x0 against the series' sum at the new node); above 1e-9 P 0.35.
- Calls: 3100 s each (22 nodes and window 24 against 21 and 16, +5%?), 4 calls at most. First call: first 24 values of junk_edge_sigma agree with sorted(junk_sigma + weak_kept_sigma) to 1e-2 P 0.8; window of 24 full P 0.5 (if the 24th removed sigma is far above the 16th's 2e-9 the count is closed). |F| after call 1 below 1e-9 P 0.7.
- h22_check conv (converged in <= 4 calls and |F| <= 1e-12) passes P 0.5: the 22-node layout should lower the horizon floor but the F in the blocks x 0.9 and 0.95 (1e-12, 8e-12) must fall too. Stage 2 ends 11:50 +-0:50 UTC if it uses 3 or 4 calls.
- |Delta22 - Delta21| (M 384, D 3.0150): below 1e-10 P 0.6, below 1e-8 P 0.9 (at M 320: D 3.016 7.5e-23, D 3.011 -3.84e-7; the 21-node |F| floor 3e-11 caps what the nodes can say).
- Stage 3's first point 3.0145 (22 nodes, window from the rule): converged in <= 6 calls P 0.5; |M384 - M320 21-node row| <= 5e-6 P 0.9.
Rule I follow: window_log.py --next after each point and by hand at each call boundary; at width 40 full with no gap stop at the call boundary; EDGE_MISMATCH drops --junk_edge and reports.

## Stage 2 (22 nodes, D 3.0150, M 384), call 1 (09:38 UTC 14 Dec)
node_half --side horizon rc 0 at 08:46:30; the pilot's start state has |F| 2.23e-8 (forecast above 1e-9, P 0.35: hit). Call 1 ended 09:38:19 (2955 s from 08:47:04; t_call 3012 s, t_jac 2997, t_lu 2.1): |F| 2.826e-11 (cut 790), Delta 2.1386199299347184 (dDelta +7.93e-12), lam 1.
Window of 24: 19 directions removed (sigma 7.0e-8 ... 9.1e-18), 5 kept with Delta content (sigma 2.8e-8, 1.7e-8 and three printed 1.0e+150). The window is not full, so the near-null count at D 3.0150 is 19 (sigma below 1e-7), not a bound. Counts below 1e-15, 1e-14, 1e-13, 1e-12, 1e-11, 1e-9: 8, 8, 8, 10, 12, 14 (the 21-node window of 16 read 6, 7, 8, 10, 12, 14: it was cut off below 1e-13). Next window (window_log.py --next): 24.
Edge check: it cannot be made. junk_edge_sigma is computed in junk_call but the pilot's step dict (pilot_e1e775d8b.py, the tuple that starts "dz", "lam", "dDelta") does not copy it, so neither the jsonl nor the log holds it (grep 'edge': 0 hits in all three files). No decision of this call depends on it (window not full). The gap test of the window rule needs it for any full window. Fix for a new copy, one word (not applied; the pinned file is in use and its sha256 is quoted):
  -  "junk_sigma", "weak_kept_sigma", "dz_full", ...
  +  "junk_sigma", "weak_kept_sigma", "junk_edge_sigma", "dz_full", ...
Preliminary Delta22 - Delta21 = +7.93e-12 (Delta21 2.13861992992678585, state 3 of 3.0150; the 22-node start is that state, so this is call 1's dDelta alone; calls 2-4 will move it).
fblocks.py on the call 1 checkpoint (h22/fblocks/stage2_call1_D3.0150.out): largest |F| per block 5.1e-13 (node 0), 1.5e-12 (x 0.05 to 0.8), 2.2e-12 (x 0.9), 8.3e-12 (x 0.95), 2.83e-11 (x 0.975), 2.32e-11 (x 0.9875), 2.32e-11 (horizon block); top-band share 1.00 at the last four. The new node does not lower the floor at the horizon end after one call: the residual sits in x 0.975 to the horizon, as with 21 nodes (3.18e-11 at x 0.975).
Call 2 forecast (written 09:43; all guesses): ends 10:29 +-0:08 (calls take 2950-3050 s); |F| after call 2 below 1e-11 P 0.35, below 1e-12 P 0.08; a line-search stall (no step) at call 2 or 3 P 0.4; window not full again (19 removed) P 0.8; |Delta22 - Delta21| after call 2 below 1e-10 P 0.7.

## t5's hc (about 09:45 UTC 14 Dec): (a), main 4348563d, the agreement rule corrected
t5: the missing field was t5's bug. Main 4348563d copies junk_edge_sigma into the logged step (pilot.STEP_KEYS) and logs it on the "junk-frozen step" line (pilot.py blob 6dca4730). Stage 2 runs on as it is; stage 3 uses a pilot copy made from 4348563d. Agreement rule corrected: only the step's window values sigma_j below 1e-2 x edge[w-1] are compared (each to edge[j], 1e-2 relative, at least one); the window's top for the rule is edge[w-1]; gap if edge[w] >= 100 x edge[w-1], else grow by 8.
Done (09:50): main fetched; the diff e1e775d8b..4348563d in hp/i1153 is pilot.py (STEP_KEYS and the edge print), junk_call_check.py and fblocks.py; nleq.py is the same blob. i1153/pilot_4348563d.py = main's pilot.py (blob 6dca4730, sha256 982c62f1...), --help lists --junk_edge. junk_call_check.py of 4348563d (h22/junk_call_check_4348563d/): plain PASS rc 0, --mutate=keep, nocopy, edge each FAIL rc 1.
window_log.py (v1 kept as window_log_v1.py): top = e[w-1], agreement set sigma_j < 1e-2 x top, EDGE_MISMATCH also on a not-full window with an edge (the old code checked full windows only), empty set = EDGE_MISMATCH, columns agree_n added. A value >= 1e100 (junk_subspace's 1/sqrt(1e-300) for a non-positive Ritz value; three of the window of 24 at D 3.0150 call 1) is not a sigma: left out of the set; if edge[w-1] is one, the top is the largest finite value of edge[:w] and edge[w] counts as a gap. That last part is my addition, not t5's rule. Selftest: 13 cases (new: top quarter unconverged x3 still agrees, empty set, edge top rather than the window's top, lost Ritz values, not-full mismatch); mutants full_any, nogap_ignore, agree_skip, agree_all (agreement over all w), top_own (the window's own top) each exit 1 (plain exit 0). First version of the top-quarter case put its boundary inside the set (the selftest itself failed): fixed in the case, not the rule.
Stage 3: run_h22_s3e_walk.sh (the c script with PILOT=i1153/pilot_4348563d.py, the pilot and window_log sha256 in its start line, Z1FAIL=1 takes the 22-node _fail.npz as Z1). Chain 4 calls run_h22_s3c_walk.sh by name and its bash is not reading that file yet (stage 2 runs), so run_h22_s3c_walk.sh is now a shim (exec bash run_h22_s3e_walk.sh), the old text kept as run_h22_s3c_walk_orig.sh; run_h22d.sh and run_h22_s2d.sh, which bash is reading, are untouched. DRY plans through the shim and the e script agree. If stage 2 ends at its floor (|F| above 1e-12, h22_check conv FAIL), s2d logs "stage 2 FAIL" and exits 7 and chain 4 ends before stage 3: I then report and start stage 3 by hand on t5's word.
Note for the stage 2 run itself (old pilot, no edge): its post step runs the new window_log.py --next on a jsonl without edge: a not-full window gives its width, a full one NOEDGE (exit 4).

## t5's hc (about 09:55 UTC 14 Dec): 3) agreed; 5) stage 3 starts at once from a stage 2 floor
t5: sigma >= 1e100 (a non-positive Ritz value) is lost, out of the agreement set, and a lost edge[w] counts as a gap (as in window_log.py). 5) If stage 2 ends at its floor (the floor rule or a failed line search, not a rising |F|) with |F| below 1e-9 and Delta moving less than 1e-10 between its last two calls, start stage 3 at once from the 22-node _fail state (Z1FAIL=1), stage 1 after its first point. Report stage 2's end with Delta22 - Delta21, |F|, where the floor sits (fblocks) and the window line; if any of the three fails, stop and report. The floor's top-band share of 1.00 at the horizon end says angular resolution there, not the radial chart: a hypothesis for the report, nothing to act on.
Done (09:55): h22_floor_gate.py holds the conditions as G1 reason floor_cut or line search, G2 |F| < 1e-9, G3 |F| not rising at the last call, G4 |Delta| moved < 1e-10 between the last two states (the jsonl's last two accepted records; "calls" read as the states they end). Selftest 9 cases, plain exit 0; mutants noreason, noF, norise, nodelta each exit 1. On real data: the 21-node v16 floor run (line search, 3.18e-11, rising no, Delta moved -1.07e-12) PASS; the 21-node junk-8 run of the same D (reason stop_lam, |F| 1.06e-3) FAIL on all four, the control that fires on real data.
Chain 5 (run_h22e.sh, unit i1153h22e, started 09:55, waiting): when unit i1153h22d has ended and the last "chain 4 ends" line is "run_h22_s2d.sh exit 7" it runs the gate, fblocks on the floor state (h22/fblocks/stage2_final_D3.0150.out, 10 threads), window_log --next on the stage 2 jsonl, then PTS=3.0145 Z1FAIL=1 run_h22_s3e_walk.sh, run_h22_s1_null.sh, Z1FAIL=1 run_h22_s3e_walk.sh. A gate FAIL ends it (exit 4, pushed, log "stop and report"). Another chain 4 end (stage 2 passes and chain 4 goes on, a node_half failure) ends it with nothing started. Dry tests with fake logs (DRY=1, P5, RUNOUT): the three stages planned when the gate passes; the junk-8 files stop it at exit 4 with no stage; a chain 4 end by run_h22_s3c_walk.sh exit 9 and no end line each exit 0 with nothing started.
Window when the gate passes: window_log.py --next on the stage 2 jsonl, which has no edge (old pilot): a full window at any call gives NOEDGE (rc 4), and then chain 5 sets 32 (my choice: no gap test is possible, and a wider window loses nothing); otherwise the width it prints (24 if no call's window is full).
Forecast for stage 2 (10:00; the percentages are guesses): call 2 ends about 10:29; its |F| about 1.5e-11 (a cut of about 2), which with max|dz| <= 1e-12 trips floor_cut and ends the stage at 10:29 with reason floor_cut (60%); the other 40% a cut above 10 and call 3 at 11:19. Delta22 - Delta21 about +8e-12 (Delta moved after call 1 by under 1e-11). Gate PASS 90%.

## Stage 2 call 2 (ended 10:31:10), forecast scored
Read from the log and jsonl at 10:31 (my reading). Call 2: 52.5 min (call 1 51 min), 17 of 24 removed, 7 Delta-content kept of which 4 lost (1e150), line search lam 0.0625, |F| 2.83e-11 -> 2.67e-11 (cut 1.06), Delta 2.1386199299334283976 (call 1 minus call 2 = +1.29e-12), max|dz| 4.160e-01 -> 4.544e-04. Delta22 - Delta21 = +6.6425e-12 (the start state's Delta equals the last 21-node state's, difference 0).
Forecast of 10:00 against it: end time about 10:29, actual 10:31:10 (+2 min, in the guess). |F| about 1.5e-11, actual 2.67e-11 (missed). floor_cut 60%, did not fire: the forecast took max|dz| <= 1e-12 for granted, and the junk-window step stays at 4.5e-04, so the floor rule's dz condition fails while the cut (1.06) is far below 10. Delta22 - Delta21 about +8e-12, actual +6.6e-12 (ok). Gate PASS 90%: the gate on these two states passes G2-G4 and decides on the reason at the run's end: line search PASS, it_max FAIL (G1).
Next (guesses): call 3 ends about 11:24; a failed line search there 40% (the 21-node v16 run's call 4 was one), else call 4 ends about 12:17 with it_max and the gate FAILS on G1 alone. Asked t5 at 10:32 for a ruling by 11:20: (1) keep the letter, (2) accept it_max when G2-G4 hold and the last cut is below 10. No change to the gate before an answer.

## t5's hc (10:3x UTC 14 Dec): gate G1 widened, twice (it_max, then stop_lam and stall); window_log columns
t5 chose (2) at 10:33: an it_max end with G2-G4 holding and a last cut below 10 is the same flat floor as a failed line search. Installed by mv at 10:33 (gate v2, sha256 0b415719...; v1 kept as h22_floor_gate_v1.py). Reading the pilot's end order (e1e775d8b lines 574-602) at 10:34: stage 2 is more likely to end by stop_lam (two consecutive line-search factors <= 0.125; call 2 had 0.0625; call 3 at about 11:24) or by stall (three accepted steps without |F| halving; call 4 at about 12:17, |F| above 1.4e-11) than by it_max, which is only reached when no other reason fired. My 10:32 report said it_max; corrected to t5 at 10:34. Guess: stop_lam at call 3 55%, failed line search 10%, stall at call 4 30%, it_max 5%.
t5 agreed at 10:35 (same reasoning for stop_lam and stall): gate v3 installed by mv at 10:35 (sha256 5c70423077d63083...; v2 kept as h22_floor_gate_v2.py). G1 passes floor_cut and line search, and it_max, stop_lam or stall when the last call's cut is below 10; G2-G4 as before. Selftest 17 cases (stop_lam or stall at a cut of 100 fail; nonfinite start and tol fail), mutants noreason, noF, norise, nodelta, nocut exit 1. Dry chain 5 (DRY=1, fake logs in fresh directories) on stage 2's own jsonl: it_max, stop_lam, stall each gate PASS and the chain goes on; it_max at a cut of 99.9 gate FAIL and "chain 5 ends".
window_log.py v3 (sha256 9bf7d80bc6ebfed0, v2 kept as window_log_v2.py): columns lost_kept (kept Delta-content directions carrying the 1e100 sentinel) and lam; selftest case with 4 lost of 7 kept; mutant lost_zero exits 1. On stage 2: call 1 lost_kept 3 of 5, lam 1; call 2 lost_kept 4 of 7, lam 0.0625. So a lost count alone does not give a small lam (call 1 has 3 lost at lam 1). Stage 3's first point report carries both per call (t5's request).
Raw: restore commit 414346c84; pushraw.sh refuses a push that deletes a tracked file. Pushed cf5e3f936 (gate v1-v3, window_log v2-v3, this file).
House rule, noted at 10:35: no rm with a variable path, tests included. I had used rm -rf with variables in two test setups earlier today (the toy remote of the pushraw guard test, the first chain 5 dry directories); t5 stopped the third. New test directories come from mktemp -d and old ones stay.

## Stage 2 call 3 (ended 11:23:56), forecast scored
Call 3: 53 min (11:23:56 against my 11:24). |F| 2.673e-11 -> 2.730e-11 (cut 0.979, a 2.1% rise), Delta22 - Delta21 +8.07e-12 (Delta +1.43e-12 at the call), lam 0.25, max|dz| 3.50e-01 (dz_full) -> 2.21e-04, 17 removed and 7 kept of 24 (not full); lost (1e150) 2 of the 7 kept and 1 of the 17 removed. Per call lost kept/removed and lam: call 1 3/0, 1; call 2 4/0, 1/16; call 3 2/1, 1/4.
Forecast of 10:34 against it: stop_lam at call 3 55% missed (lam 0.25: the last two lams, 0.0625 and 0.25, are above 0.125); a failed line search 10% missed. The run goes to call 4 (about 12:17), where stall (|F| above 1.41e-11, 95%) or it_max ends it.
Gate v3 on the records through call 3: G2 ok, G3 FAIL (2.1% rise), G4 ok. Asked t5 at 11:24 whether G3 may tolerate a rise up to 10%: gate v4 staged in ~/Source/scratch1153/h22_floor_gate_v4.py (selftest 20 cases, mutants incl. notol exit 1), not installed. No reply by 12:10: v3 stays. Guess: call 4 above 2.730e-11 45%.

## Gate v4 (t5's hc, 11:2x UTC 14 Dec): G3 against the run's lowest |F|
Installed by mv 11:25:40 (sha256 738a92e53251ab73...; v3 kept as h22_floor_gate_v3.py). The final rule, which stage 3's reader needs:
- G1  the run ended at its floor: reason floor_cut or line search, or it_max, stop_lam or stall with the last call's cut |F|prev / |F|last below 10.
- G2  the last state's |F| is below 1e-9.
- G3  the last state's |F| is at most 1.1 x the lowest |F| of the run's states (not the call before: a creep of 9% a call would pass that every time).
- G4  Delta moved by less than 1e-10 between the last two states.
Selftest 22 cases ok (the 20 of v3 plus the creep 2.67, 2.85, 3.05e-11 = 1.142 x lowest, which must FAIL, and 2.67, 2.85, 2.90e-11 = 1.086 x, which must PASS); six mutants (noreason, noF, norise, nodelta, nocut, notol) each exit 1; norise and notol flip the creep case to WRONG, so that case can fail. On the call-3 records: G3 2.730e-11 = 1.0213 x the lowest 2.673e-11, PASS. Dry chain 5 (fake chain-4 line, test dirs by mktemp): real records go on to stage 3 (window 24 from the stub), the creep records end chain 5 "the floor gate failed: stop and report".
Call 4 passes G3 when its |F| is at most 1.1 x 2.673e-11 = 2.940e-11. Guess: 85%.
Raw hygiene: two empty directories nh/h22 of the push clone (from a 01:43 PST pushraw test of mine) removed by rmdir; make_index still exits 1 (tolerated by pushraw.sh) because I1236-macm3 has no top-level README.md (not mine), so INDEX.md is not regenerated by any push until it has one.

## Stage 2 call 4 and the end (12:18:48 UTC 14 Dec), forecasts scored
Call 4: 3183 s (11:23:56 to 12:18:48; my guess was the end at 12:16 to 12:17, so 1 to 2 min late, with an hp build at nice 19 and 4 jobs beside it from 11:58). State 4: |F| 2.753e-11 (cut 0.992, lam 1/2), Delta22 - Delta21 +6.994e-12 (Delta moved -1.08e-12 at the call), 18 removed of 24, 6 kept with Delta content, 3 of the 6 lost (1e150). Ended `stall`, converged False, 4 steps, 12738 s in all. Guess "stall at call 4, 95%": hit. Guess "G3 passes, 85%" (|F| at most 2.940e-11): hit, 1.0298 x the lowest.
Per call (|F|, Delta22 - Delta21, removed, kept with Delta content, lost kept / lost removed, lam, seconds): 1: 2.826e-11, +7.93e-12, 19, 5, 3/0, 1, 3012; 2: 2.673e-11, +6.64e-12, 17, 7, 4/0, 1/16, 3059; 3: 2.730e-11, +8.07e-12, 17, 7, 2/1, 1/4, 3080; 4: 2.753e-11, +6.99e-12, 18, 6, 3/0, 1/2, 3183.
Gate v4: G1 stall (last cut 0.992) ok, G2 ok, G3 1.0298 x lowest ok, G4 -1.08e-12 ok: PASS. Chain 4 ended exit 7 (h22_check conv FAIL, as expected at the floor), chain 5 ran the gate, fblocks (`fblocks/stage2_final_D3.0150.out`, rc 0), `window_log --next` (24, rc 0) and started stage 3 at 12:19:27 (PTS=3.0145 Z1FAIL=1, window 24).
Window: w 24, removed 19, 17, 17, 18, so no call full; the gap test only applies to a full window, so NOEDGE never arose and the 32 I had reserved was not used.
Floor (fblocks): max|F| 2.753e-11 at node 20 (x 0.975), field f0; node 21 (x 0.9875, the new one) 2.253e-11 and the horizon block 2.253e-11; node 19 7.57e-12; node 18 1.28e-12. The 21-node state's max at node 20 was 3.184e-11. Top-band share is 1.000 in all four fields at nodes 19 to 22 (t5's hypothesis: angular resolution at the horizon end, not the radial chart; recorded, nothing to act on). Interior blocks 0 to 18 are 10 to 17 times higher than the 21-node state's (node 10: 5.3e-13 against 3.3e-14; node 0: 1.8e-13 against 1.5e-14); the max is the horizon end in both.
Delta22 - Delta21 wanders +6.6e-12 to +8.1e-12 over the four calls (about 1e-12), so a Delta22 quoted to better than 1e-12 is not supported by this run.
#1153 comment 7677028662 patched by id at 12:20:33Z (local copy scratchpad/live_comment4.md).
Next: stage 3's first point (3.0145): at its first call run `window_log.py` on its jsonl, check `junk_edge_sigma` is present and agrees (rc 2 EDGE_MISMATCH: drop --junk_edge and report), read each call's lost kept and lam (t5's 1e150 reading), then stage 1 after the point.

## Stage 3, first point D 3.0145 (22 nodes): forecast written 12:23 UTC 14 Dec, before its build and any call (guesses unless marked)
Data. M 384 - M 320 of the walk (21 nodes, the table's row), D: change: 3.0180 -1.224e-7; 3.0170 -1.835e-7; 3.0160 -2.786e-7; 3.0155 -3.447e-7; 3.0150 -4.277e-7 (22-node floor reading -4.27696e-7, 21-node -4.27703e-7). Checked t5's numbers (hc 12:2x): 2.1386199299337798 - 2.1386203576293860 = -4.277e-7; his re-noded changes double per 0.002 in D (x1.82, x1.89, x1.98 between 3.028, 3.026, 3.024, 3.022), which gives -3.09e-7 at 3.015, and the reading is 1.38 times that. The walk's own series doubles faster: |change| per 0.002 in D is x2.28 (3.018 to 3.016) and x2.33 (3.017 to 3.015). The log-slope of |change| (per unit D) is 404.6, 417.6, 426.0, 431.5 at D 3.0175, 3.0165, 3.01575, 3.01525 and rises by 10900 to 13000 per unit D (so about 5 to 6 over the next 0.0005).
Forecast of the M change at 3.0145 against the table's M 320 row (I1153-dh610/nh/D3.0145h/nh3145hr_D3.0145_M320.json, Delta 2.1316864635191638170, converged tol, |F| 2.4e-29; the earlier nh3145h file agrees to 1e-28, so the row is exact for this purpose): -5.32e-7. Range -5.25e-7 to -5.40e-7 (my guess: the four extrapolations of the log-slope, constant, as measured, mean, twice, give -5.307e-7 to -5.336e-7, and I widened that about 3 times because it is one step past the data and its anchor, 3.0150, is a floor reading good to about 1e-12). Outer bracket, if the rise of the slope stalls or doubles: -5.09e-7 (t5's rule of x2 per 0.002 from the 3.0150 anchor) to -5.5e-7. Ratio to the 3.0150 change: 1.244 (1.19 by t5's rule). Delta(M 384) forecast: 2.1316859315 (2.1316859235 to 2.1316859385), the row plus the change. The bar of walk_check3.py is 5e-6 against the 21-node M 320 row: passes with a margin of 9 (guess 95%).
Process (guesses). Start |F| 3e-3 to 4e-3 (3.0155's was 3.2e-3); build, controls and blockF about 2 min (3.0155: 97 s); calls 2900 to 3300 s each at 10 threads (stage 2's were 3012 to 3183 s; the 21-node points took 2700 s); the hp build of 937cee01c beside it (nice 19, 4 jobs) ends before about 12:55 (guess). The 22-node point ends at its floor like stage 2, not below 1e-12: final |F| 3e-11 (1e-11 to 2e-10), 4 to 6 calls (4: 35%, 5: 25%, 6 with it_max: 25%, a converged tol 1e-12 stop: 15%). So the point ends about 15:30 to 17:30 UTC, and the stage 1 null test follows. Window: the calls remove 17 to 20 of 24 (not full: 65%; one call full: 35%, and then the rule grows the next point to 32).
Controls that must fire: the point's sign and zero build controls exit 1; window_log on its first call needs junk_edge_sigma present and rc not 2.

## Stage 3, D 3.0145 call 1 (ended 13:29:15 UTC 14 Dec; written 13:30 UTC), forecast scored
Read. Start |F| 2.115e-3 (forecast 3e-3 to 4e-3, taken from 3.0155's 3.2e-3: MISS, low). Call 1: t_call 3648 s, t_jac 3632 s (forecast 2900-3300 s: MISS, high; 1.237 s per tilted step at 2949 steps, against 1.12 at stage 2's 2692 steps and 1.11 at 3.0155's 2379; cause not found, nothing else was running: unit list shows only chain 5, load 1.7-2.4 at the end). The hp build had ended at 12:23:54.
The step: dz_full 2183.6, junk 14 of 24 removed (sigma 1.68e-7 down to 9.5e-16), 10 kept with Delta content (sigma 4.64e-7, 4.56e-7, 1.66e-7, 5.75e-11, 5.72e-11, 3.55e-14, 3.02e-14, 1.66e-14, 9.24e-15, 4.14e-16), lost (1e150) kept 0. max|dz| 2184 -> 2182: removing the 14 did not touch the step. lam 1/512 (9 halvings): |F| 2.115e-3 -> 2.111e-3, Delta 2.1316860826 -> 2.1316860964 (+1.39e-8; the full step would move it +7e-6). Forecast Delta(M 384) 2.1316859315, so the start is 1.5e-7 above it.
window_log.py: rc 0, junk_edge_sigma present, agree_rel 7.97e-4 over 16 values (bar 1e-2), no gap, window not full (14 of 24), next window 24.
The pilot's rule: a second lam <= 0.125 ends the point by stop_lam, and then walk_check3 has no converged state, the walk ends (exit 7) and chain 5 ends before stage 1. The 21-node walk's first try at 3.0150 went the same way (call 1 lam 1, |F| 2.3e-3 -> 6.4e-4; call 2 lam 1/16; call 3 lam 1/8; a miss).
Forecast for call 2 (guess): ends about 14:33; lam <= 0.125 again 70%; so the point ends at stop_lam with |F| about 2e-3 (a miss) 65%; |F| falls below 1e-3 at call 2 25%.

## Stage 3 half step, D 3.01475: forecast written 13:33 UTC 14 Dec, before it is built (guesses; it starts only if D 3.0145's call 2 ends the point)
Order (t5, hc after the call 1 report): reading of call 1: lam 1/512 with dz_full 2184 is a step along the kept directions (sigma 4e-16 to 1e-14, Delta content), the start is too far for them, not a window problem. At call 2's end: lam <= 1/8 again (or stop_lam) -> solve D 3.01475 from stage 2's 22-node 3.0150 floor state, window 24, the same flags and stop rules; lam >= 1/4 and |F| cut >= 10 -> let stage 3 run. Stop written: 3.01475's call 1 with lam <= 1/8 and dz_full above 10 ends the M 384 walk below 3.015, report; if it converges, report Delta and |F| only (no M 320 row at 3.01475), then try 3.0145 from it. Stage 1 stays off.
My reading of "copy start": the build is the one of stage 3 (march_rn.py --build with the 22-node 3.0150 state as z1 and the node_half'd 3.0155, 3.0160, 3.0170), at D 3.01475; march_rn has no other start. Script run_h22_s3f_half.sh (syntax checked, dry run plans the right four states; a new file, chain 5's scripts untouched; it refuses to start while unit i1153h22e is active).
Forecast. Start |F|: the starts at step 5e-4 were 3.2e-3 (3.0155), 2.3e-3 (21-node 3.0150), 2.1e-3 (3.0145). At half the step: 1.1e-3 if the error is linear in the step, 5e-4 if quadratic, 2.6e-4 if cubic. Guess 6e-4, range 2.5e-4 to 1.1e-3. Build, controls and blockF about 2 min. The kept directions are the same kind (Delta content at sigma 1e-15 to 1e-14 is a property of the 22-node state, not of the start), so dz_full scales with the start residual at best: about 1e3 (range 3e2 to 2.2e3), above 10 in any case. Call 1: lam <= 1/8: 55%, and then the stop rule fires and the walk ends below 3.015. lam >= 1/4: 45%, and then |F| cut: below 10 (30%), above 10 (15%). If the point converges, the floor is the stage 2 floor (|F| 3e-11) in 4 to 6 calls (a guess at 25% of the whole). Call time 3300-3900 s (3.0145's was 3648 s at 2949 steps; the half-step plan has about the same count). Start about 14:34 if call 2 ends the point, so call 1 ends about 15:35.

## Stage 3, D 3.0145 ended 14:25:35 UTC by stop_lam (MISS), forecasts scored (written 14:27 UTC)
Result. Two calls, 7253 s. |F| 2.115e-3 (start), 2.111e-3 (call 1, lam 1/512), 2.045e-3 (call 2, lam 1/32, cut 1.03). dz_full 2184 then 102.7. Delta 2.1316860826 -> ...0964 -> ...1533, not a result (forecast end 2.1316859315). walk_check3: converged False, "M 384 - M 320 (21) -3.102e-07" at the stopped state: a distance from the start, not the M change. The script exited 7, so chain 5 ended before stage 1 (unit i1153h22e state failed, as that exit gives).
Call 2: the window of 24 removed 0 and kept all 24 with Delta content (sigma 4.5e-7, 4.4e-7, 1.7e-7 x2, 4.7e-8, 4.6e-8, 7.6e-9, 7.5e-9, 6.9e-10, 6.6e-10, 5.9e-11, 5.7e-11, 1.4e-12 x2, 2.4e-13, 7.2e-14, 6.3e-14, 3.7e-14, 3.1e-14, 2.0e-14, 1.8e-14, 1.1e-14, 2.3e-15, 5.0e-16), lost (1e150) kept 0; window_log rc 0: agree 1.93e-5 over 16, next sigma 4.96e-7 (ratio 1.10, no gap), not full. Call 2 took 3245 s (call 1 3648 s).
Scoring. Call 2 ends about 14:33 (guess): read 14:25:35, 7 min early. lam <= 0.125 again 70%: yes (1/32). The point ends at stop_lam with |F| about 2e-3, 65%: yes. The start |F|, call 1's time and the call count of the first forecast: scored at call 1 (misses on start |F| and time).
The half step D 3.01475 started 14:26:05 as unit i1153h22f (run_h22_s3f_half.sh), by t5's order; its forecast is above.

## Stage 3 half step, D 3.01475 call 1 (ended 15:22:28 UTC 14 Dec; written 15:23 UTC), forecast scored
Read. State 0 |F| 6.38e-4 (forecast 6e-4, range 2.5e-4 to 1.1e-3: hit; 0.30 of 3.0145's 2.115e-3: error goes as the step^1.7). Call 1: lam 1, |F| 6.38e-4 -> 2.313e-6 (cut 276), dz_full 246.7 (forecast about 1e3, range 3e2 to 2.2e3: just below) -> dz 0.2998 after the junk step: 18 of 24 removed (sigma 1.2e-8 down to 7.6e-17), 6 kept with Delta content (1e150 (lost), 7.1e-7, 2.4e-7, 1.9e-7, 6.7e-8, 6.1e-8), lost kept 1. Delta 2.1351647045 -> 2.1351646636 (-4.09e-8). t_call 3151 s (forecast 3300-3900: miss low by 5%). window_log rc 0: junk_edge_sigma present, agree 1.06e-3 over 16, no gap, not full, next window 24.
The stop rule (call 1 lam <= 1/8 with dz_full above 10) did not fire: lam 1. Forecast: lam >= 1/4 45%, with |F| cut above 10 15%: the cut above 10 branch it is.
Next (guess): call 2 ends about 16:15; |F| 2.3e-6 -> about 1e-9 to 1e-7 (the 21-node 3.0155 went 1.5e-6 -> 4.1e-8 -> 2.4e-10 -> 9e-14; stage 2's 22-node calls sat at 3e-11 after the first call). The point ends at the floor (about 3e-11) or at tol 1e-12; 4 to 6 calls: about 17:30 to 19:30 UTC.

## Chain 6 and D 3.0145 from the 3.01475 state: forecast written 15:51 UTC 14 Dec, before any of it runs (guesses)
Order (t5, hc after call 1 of 3.01475): no need to wait for t5. If 3.01475 converges, or ends at its floor and passes h22_floor_gate v4, start 3.0145 from it at once and report both together; if it fails the gate, stop and report. Chain 6 (run_h22e6.sh, unit i1153h22g6, new files; tested on copies: floor pass, a doubled last |F| fails with exit 4, a converged json skips the gate) waits for unit i1153h22f, takes converged or the gate, pushes raw, then runs run_h22_s3g_from475.sh (D 3.0145 in D3.0145b, z1 = the 3.01475 state, z2 = the 22-node 3.0150 floor state, z3, z4 = node_half'd 3.0155, 3.0160; window 24, same flags; the dry run refuses without a 3.01475 state).
3.01475 (guess): call 2 ends 16:15-16:17, |F| 2.3e-6 -> 1e-9 to 1e-7 (median 2e-8); calls 3 to 5 follow; it ends at the floor, not at tol: 55%; converged at tol 1e-12: 20%; stop_lam or a rising |F| at a gate-failing state: 25%. Ends 17:50 to 19:10 UTC.
3.0145 from it (guess): the step is the same 2.5e-4, so the start |F| is about 7e-4 (3e-4 to 1.5e-3), 2819-2950 tilted steps, call 3100-3700 s. Call 1: lam >= 1/4 with a cut above 10: 55% (like 3.01475's call 1); lam <= 1/8: 35%, and then stop_lam at call 2 like the first try 25%; other 10%. If it reaches its floor, Delta(M 384) - M 320 row (2.1316864635191638170) is about -5.32e-7 (range -5.25e-7 to -5.40e-7, as forecast at 12:23; the floor's own error about 1e-11 is negligible); passing the bar 5e-6: 95% given a floor state. Probability the point ends at its floor or at tol: 45%; at a miss: 40%; other 15%.

## D 3.01475 call 2 (ended 16:16:56 UTC 14 Dec; written 16:17 UTC), forecast scored
Read. Call 2: lam 1/4, |F| 2.313e-6 -> 1.521e-6 (cut 1.52), dz_full 2.885 and dz 3.140 after the junk step (it did not lower the step), Delta 2.1351646636 -> ...6673 (+3.7e-9), 3174 s. Window 24: 16 removed (sigma 6.7e-8 down to 1.3e-16), 8 kept with Delta content (1e150 lost, 5.6e-7, 2.2e-7, 1.8e-7, 1.2e-8, 2.3e-15, 2.6e-16, 5.5e-17), lost kept 1. window_log rc 0: agree 3.4e-3 over 16 (bar 1e-2), no gap, not full, next sigma 4.18e-7 (ratio 1.26). Three kept directions sit at sigma 2e-15 and below (call 1 had none below 6e-8).
Scoring. Call 2 end 16:15-16:17: hit. |F| 1e-9 to 1e-7 (median 2e-8): MISS, read 1.5e-6, no recovery. lam 1/4 does not count for stop_lam (<= 0.125), so the pilot goes on to call 3 (ends about 17:10).
Forecast for the rest (guess). The kept tiny-sigma directions make the step noisy as at 3.0145's first try, but dz is 3 here, not 2184. Call 3: |F| below 1e-6: 60%; below 1e-8: 20%. The point ends at a state passing gate v4 (|F| < 1e-9 at a floor or at tol): 25%; ends at stall, stop_lam or it_max with |F| above 1e-9, so gate G2 fails and chain 6 ends exit 4: 75%. Ends by 18:30 to 20:00 UTC if it runs all 6 calls (call 6 ends about 19:55).

## The junk_sigma_floor A/B, D 3.01475f: forecast written 16:29 UTC 14 Dec, before call 3 ends and before the start (guesses)
Order (t5, hc after call 2): when call 3 of D 3.01475 ends (about 17:10) stop its unit; restart 3.01475 from call 3's checkpoint with the same flags plus --junk_sigma_floor 1e-12, main 3841a12a's pilot.py and driver.py over venv-1153's kernel (t5 agreed: one change at a time). Planted check with the overlay: PASS; --mutate=nofloor exit 1 (|F| sticks at 4.77e-3, lam None); the walk's old driver exit 1 (TypeError, no sigma_floor). The driver differs from the walk's in timing bookkeeping only.
Machinery (new files, tested on copies with a failing control each): stop_h22f_at_call4.sh (unit i1153h22stop) stops i1153h22f when 'Newton call 4 of' is logged; run_h22e7.sh (unit i1153h22g7) waits for i1153h22f and chain 6, checks that the checkpoint is call 3's (it 3, last |F| equal to the jsonl's: a wrong call count or a jsonl missing its last state stops with exit 5), runs run_h22_s3h_floor.sh (D3.01475f, tag cj301475fh22), then converged or floor gate v4, then run_h22_s3i_from475f.sh (D3.0145f, with the floor). t5's stop rule, by hand: call 1 with a cut under 2 means the floor does not help on real data: stop unit i1153h22g7 and report.
Forecast of call 1, X = |F| at call 3's end (call 3 itself: |F| below 1e-6 60%, below 1e-8 20%). Reasoning: in call 2 the step after the junk removal had max|dz| 3.14 against 2.885 for the full step, so the three kept directions below 1e-12 did not carry the step: a step along sigma 1e-16 with any F component would be above 1e3. The floor removes them but the step is mostly the others, so I expect a modest change from call 2's lam 1/4, cut 1.5.
  removed 19 (18 to 21), kept 5 (3 to 6; 4 to 5 of them with sigma 1e-8 to 1e-6, which are rounding Ritz values by t5's reading, one a lost 1e150); kept below 1e-12: 0 (by construction); lost kept 1: 70%.
  lam: 1: 15%, 1/2: 20%, 1/4: 40%, 1/8 or below: 25%.
  |F| after call 1: 0.3 X to 0.9 X (median 0.65 X). Cut (X over |F| after) at least 2: 40%, under 2: 60%, which stops the A/B by t5's rule; a cut of 10 or more: 8%.
  call 1 time 3000 to 3400 s (the 3.01475 calls took 3151, 3174 s).
If the A/B goes past call 1: ends at the floor and passes gate v4: 20%; converged at tol 1e-12: 5%.

## D 3.01475 call 3 (ended 17:12:06 UTC) and the A/B start; written 17:15 UTC 14 Dec, forecast scored
Call 3 read: lam 1/4, |F| 1.521e-6 -> 1.679e-6 (it ROSE, cut 0.906; max|dz| 3.27, dz_full 3.70), Delta 2.1351646753241447 (+8.1e-9), 3221 s. Window 24: 8 removed (sigma 1.1e-9 down to 5.5e-16), 16 kept with Delta content (3.4e-6, 5.2e-7, 2.1e-7, 2.1e-7, 6.7e-8, 6.6e-8, 1.2e-8, 1.2e-8, 1.0e-10, then 4.7e-14, 2.9e-15, 2.7e-15, 1.5e-15, 1.3e-15, 1.4e-16, 9.8e-17), lost kept 0; window_log rc 0 (agree 3.3e-3 over 16, no gap, not full). Seven kept directions sit below 1e-12, and call 2 had three. Without the floor the point made no progress in calls 2 and 3 (|F| 2.3e-6, 1.5e-6, 1.7e-6, lam 1/4 twice).
Scoring. Call 3 end 17:10 (guess): read 17:12:06, hit. Call 3 |F| below 1e-6 (60%): MISS, 1.68e-6. The stopper stopped i1153h22f at 17:12:09 (call 4 logged 17:12:06), chain 6 ended exit 7 at 17:12:36 as designed, chain 7 started D3.01475f at 17:12:48: checkpoint check ok (it 3, last |F| equal to the jsonl's).
A/B start read (17:13:22): state 0 |F| 1.68e-06, Delta 2.1351646753241447, 2819 tilted steps: the same as the half step's state 3 to every digit printed. Call 1 of the A/B ends about 18:07 (guess, 3150-3250 s).
Note after the start (written 17:15, the 17:12 forecast stands unchanged): the window's composition moves from call to call (removed/kept 18/6, 16/8, 8/16), so my forecast of 19 removed and 5 kept, built on call 2, is weak. Given call 3's 8 removed and 7 kept below 1e-12, the floor would have removed 15 and kept 9 there. For the A/B's call 1 the count is: removed 8 to 20, kept 4 to 16, kept below 1e-12: 0.

## Forecast: the f64g call at D 3.01475, written 17:27 UTC 14 Dec before any line of it (t5's hc, on top of the floor A/B)
Order. If the A/B's call 1 cuts under 2 (my stop), run ONE junk call (--it_max 1) on state 0 of D3.01475f with --jac f64g, no floor, the other flags as the A/B's, and log the GMRES correction against the f64 step. If the cut is 2 or more, chain 7 stays and t5 gets this estimate only. Script run_h22_s3j_f64g.sh (unit i1153h22j; refuses while any h22 unit is active; its end check exits 1 when products < 2, tested). Out dir D3.01475g, tag cj301475gh22.
Disclosure: written after I read mm5's D3.010875g (M 320, I1153-mm5/frontier): products 2, gmres_converged True, changes [1.0, 2.54e-11], t_prod 80.4 s for two products (40.2 s each, 1.0 x its 39.6 s state build), the call 1990 s. No f64g product has been timed on dh610 at M 384: every number below for the product time is a guess from the state builds (dh610 M 384: 26-29 s at 10 threads).
What the record gives (read from the code, not tested on this run): changes[0] = 1.0 is the f64 step itself, changes[1] = the first correction relative to the step, as mm5's 2.54e-11; products; gmres_converged (30 products, step_tol 1e-10, confirm 1); t_prod; dz_full is the refined step's norm, to compare with the A/B call 1's dz_full (the f64 step's, the same LU). The correction is for the whole step, not the part off the removed directions; a projected number needs a code change that I will not make unless ordered.
Why more than 2 products may be needed here: the f64 LU's weak singular values reach 1e-16 (mm5's weakest at M 320 was 7e-7), and below about 2e-15 a vector of the f64 LU is rounding. In the old call 3, the removed directions carried sqrt(3.698^2 - 3.272^2) = 1.72 of the step's 3.70, so the f64 step's weak part is not small.
| Quantity | Guess (range) |
|---|---|
| time per product at M 384, 10 threads | 30 s (25 to 60) |
| products | 2 at P 0.35; 3 to 10 at 0.30; the cap of 30 reached at 0.35 |
| extra time | 2 products 60 s; 6 products 180 s; 30 products 900 s (750 to 1800) |
| the call | 3200 to 3250 s (the A/B-style call, t_jac 3200 s) plus the products: 55 to 70 min |
| changes[1] at or above 0.1 | P 0.45 (then the f64 LU is the limit) |
| changes[1] below 1e-6 | P 0.30 (then the stall is the nonlinearity) |
| gmres_converged | P 0.40 |
| dz_full within 5% of the A/B call 1's | P 0.5 |
| the call's cut (|F| before / after) at or above 2 | P 0.10 |
| RSS | below 4 GB (the vectors are small against 3.3 GB) |

Reading rule amended by t5 (17:28 UTC 14 Dec, hc): GMRES here has no deflation, so along the removed junk directions its exact solve is (u.F)/sigma and changes[1] grows from junk alone. A small changes[1] still means the f64 step was fine (the nonlinearity limits). A large one is ambiguous (junk or the f64 LU) and does not by itself say the f64 LU is the limit; my "P(changes[1] >= 0.1) 0.45, then the f64 LU is the limit" above is read as "ambiguous". No projected-number change by me: t5 writes a deflated f64g in junk_call (GMRES right-preconditioned by P M^-1, P removing the window's junk) with a planted check, and will send the commit. The run goes as written if the A/B's call 1 cuts under 2.

Pilot for the f64g call changed (17:32 UTC 14 Dec, t5's hc correction): junk_call did not record its line-search trials; main 2c5abb04f's pilot.py does (field trials: lam, F2, F2_0 per trial; logging only). The f64g call takes it (hp/i1153/pilot_2c5abb04f.py in the walk worktree, cmp equal to main's file); the driver of overlay_floor is byte equal to main's at 2c5abb04f; the running A/B keeps pilot_3841a12a.py. Planted check at 2c5abb04f with the overlay: plain PASS; --mutate=notrials, nofloor and keep each exit 1 (python without -I: with -I the overlay is ignored and the check dies in the old driver, exit 1). run_h22_s3j_f64g.sh now prints trials (lam, |F|_2, the start's |F|_2) and its end check still exits 1 when products < 2 (planted record, tested). The record's other fields as forecast: dz_full, changes, products, gmres_converged, t_prod.

## Floor A/B, call 1 of D3.01475f scored (18:08 UTC 14 Dec; read 18:07:27 from the log and the jsonl by me)
Read: lam 1, |F| 1.679e-6 -> 3.044e-7 (cut 5.52), Delta 2.1351646792967941 (dDelta +3.973e-9), t_call 3179 s, wall 3279 s, RSS 2095 MB. Window 24: 15 removed (1.1e-9, 1.1e-9, 1.1e-10, 3.4e-12, 3.3e-12, 4.9e-14, 4.6e-14, 2.1e-15, 1.9e-15, 1.2e-15, 1.1e-15, 6.8e-16, 5.2e-16, 2.5e-16, 2.2e-16), 9 kept with Delta content (1.2e-6, 4.6e-7, 2.1e-7, 2.1e-7, 6.7e-8, 6.6e-8, 1.2e-8, 1.2e-8, 1.1e-10), lost kept 0, none kept below 1e-12; full f64 step max|dz| 1.187, after the removal 0.159. window_log: full 0, no gap, agree 2.42e-3 over 16, --next 24.
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| removed | 19 (8-20 revised) | 15 | hit (revised range) |
| kept | 5 (4-16 revised) | 9 | hit (revised range) |
| kept below 1e-12 | 0 | 0 | hit |
| lam | 1/4 most likely (40%) | 1 | MISS |
| cut under 2 (t5's stop) | 60% | 5.52 | MISS |
| call end 18:07 | 3000-3400 s after start | 3198 s (17:13:22 to 18:07:27 incl. state build) | hit |
Reading. With the floor the same state that stalled the old run (lam 1/4 in calls 2 and 3, |F| 2.3e-6, 1.5e-6, 1.7e-6) takes a full step and cuts |F| 5.5x: the sub-1e-12 kept directions were what spoiled the step, not a minor part of it. My reasoning (dz 3.14 above the full step's 2.885 in call 2 meant they did not carry the step) was wrong; the check was between different calls' numbers and the removal changes the line search's accepted point, not only dz. The f64g call is not run: t5's stop rule did not fire. Chain 7 continues: call 2 started 18:07:27.

## Forecast: floor A/B call 2 of D3.01475f, written 18:08 UTC 14 Dec, after the call started at 18:07:27 and before any line of it
Disclosure: call 1's result (lam 1, cut 5.52, 15 removed, 9 kept) was read first. Guesses.
| Quantity | Guess (range) |
|---|---|
| lam | 1 at P 0.55; 1/2 at 0.25; 1/4 or below at 0.20 |
| |F| after (3.04e-7 before) | 8e-8 (1e-8 to 2.5e-7); cut of 2 or more at P 0.75; the |F| rises at P 0.10 |
| removed / kept | 15 (12-20) / 9 (4-12); none kept below 1e-12 (the floor) |
| max|dz| full -> after removal | 1.0 (0.2-3) -> 0.15 (0.03-0.5) |
| Delta change | 1e-9 (1e-10 to 2e-8) |
| call end | 19:01 (3150-3300 s after 18:07:27) |
| the run | converges to tol 1e-12 within the 6 calls: P 0.10; ends at a floor that passes gate v4: P 0.45; fails the gate: P 0.45 |
Window rule as before: grow by 8 when full with no gap, at 40 full stop, EDGE_MISMATCH drops --junk_edge.

## Delta WATCH on the floor A/B (t5's hc, 18:09 UTC 14 Dec; a watch, not a gate)
Prediction for D 3.01475, M 384: 2.1351646625658 (M 320 rows at D 3.0135-3.016, degree-5 interpolation, leave-one-out <= 4.8e-10, giving 2.1351651389839, plus the M change -4.764e-7 extrapolated from 3.0155 and 3.015). Bar 5e-8 either side. delta_watch.py PILOT.jsonl prints every state's Delta minus the prediction and exits 1 above the bar; planted +5.74e-8 and -6.3e-8 exit 1, -2.6e-9 exits 0.
State 0 (the end of old call 3, no floor): +1.276e-8. State 1 (A/B call 1, floor): +1.673e-8, within. I run it at every state as it lands. Chain 7 starts 3.0145f by itself when the gate passes, so a last state above the bar is read within minutes of the pilot's end, while 3.0145f is still building its state (its first call takes about 53 min); I would stop that unit and report.

## Floor A/B, call 2 of D3.01475f scored (read 19:01:33 from the log, jsonl, window_log and delta_watch by me; written 19:02 UTC)
Read: lam 1, |F| 3.044e-7 -> 2.243e-8 (cut 13.57), Delta 2.1351646792829256 (dDelta -1.387e-11), t_call 3182 s, wall 6525 s, RSS 3348 MB (call 1: 2095). Window 24: 14 removed (1.1e-9, 1.1e-10, 3.4e-12, 3.3e-12, 4.8e-14, 4.7e-14, 4.5e-16, 3.5e-16, 9.9e-17, 6.7e-17, 5.2e-17, 3.7e-17, 1.5e-17, 6.9e-18), 10 kept with Delta content (two carry the lost-Ritz sentinel 1e150, then 4.3e-8, 2.4e-8, 1.9e-8, 1.3e-8, 1.1e-8, 6.4e-9, 1.1e-9, 1.0e-10); max|dz| 1.579 full -> 0.0806 after removal. The edge window of 32 holds 7 sentinels (call 1: 1). window_log: lost_kept 2, full 0, no gap, agree 2.6e-4 over 14, --next 24. Delta watch: +1.672e-8 against 2.1351646625658, within the 5e-8 bar.
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| lam | 1 at P 0.55 | 1 | hit |
| \|F\| after | 8e-8 (1e-8 to 2.5e-7) | 2.243e-8 | in range, low half |
| cut of 2 or more | P 0.75 | 13.57 | hit |
| removed / kept | 15 (12-20) / 9 (4-12) | 14 / 10 | hit |
| none kept below 1e-12 | yes | 2 kept carry the sentinel, which is the strong end (see the correction below) | hit |
| max\|dz\| full -> after | 1.0 (0.2-3) -> 0.15 (0.03-0.5) | 1.579 -> 0.0806 | hit |
| Delta change | 1e-9 (1e-10 to 2e-8) | -1.387e-11 | MISS (far smaller) |
| call end | 19:01 | state 2 at 19:01:33 | hit |
Reading. The cut is 13.6 at lam 1, so the step is no longer spoiled. Delta moved 1.4e-11 while |F| fell 13x: Delta has settled at 2.13516467928, which is +1.67e-8 above t5's prediction. The two sentinel directions are kept and solved along; see the correction below for what the sentinel means. No harm in this call (lam 1, cut 13.6). The pilot is not changed.

## Forecast: floor A/B call 3 of D3.01475f, written 19:02 UTC 14 Dec, after the call started at 19:01:33 and before any line of it
Disclosure: calls 1 and 2 (cuts 5.5 and 13.6, both lam 1) were read first. Guesses.
| Quantity | Guess (range) |
|---|---|
| lam | 1 at P 0.70 |
| \|F\| after (2.24e-8 before) | 2e-9 (4e-10 to 8e-9); cut of 5 or more at P 0.75 |
| removed / kept | 14 (10-20) / 10 (4-14); lost_kept 0-3 |
| max\|dz\| full -> after removal | 1.5 (0.2-3) -> 0.1 (0.02-0.4) |
| Delta change | 1e-11 (1e-12 to 1e-9) |
| call end | 19:55 (3150-3300 s after 19:01:33) |
| the run | tol 1e-12 reached by call 6 at P 0.25 (cut 13 a call gives 8e-13 after call 6); floor_cut ends it earlier at P 0.40; passes gate v4: P 0.70 |

## Correction to call 2's reading of the sentinel (t5's hc, 14 Dec 2026, 19:0x UTC; checked against the log by me)
My reading above (sentinel = sigma below rounding, so the floor should take it) was wrong. The Ritz values come from the eigenvalues ev of V^T (J^T J)^-1 V, sigma = 1/sqrt(ev).
With sigma_min 6.9e-18 in the window, ev's scale is 1/sigma_min^2 ~ 2e34 and its rounding about 2e34 x 1e-16 ~ 1e18, so every direction with 1/sigma^2 below ~1e18, that is sigma above
~1e-9, has an unresolved ev, and some come out <= 0: the 1e150 sentinel. The sentinels are the STRONG end of the window, which the f64 LU resolves. Removing them would freeze resolvable
Delta-carrying directions and bias Delta. The pilot stays as it is. More sentinels as sigma_min falls (1 -> 2 kept, 7 of 32 at the edge) is the same effect, not a defect.
Check against the record: in call 2's solved list the two 1e150 stand first, ahead of the descending 4.3e-8, 2.4e-8, ..., 1.0e-10, and in the ascending edge window all 7 stand last, after 1.39e-07,
so they sit at the top of the sigma order. Consequence for the log: the logged kept sigmas above ~1e-9 are rounding (call 2: 4.3e-8, 2.4e-8, 1.9e-8, 1.3e-8, 1.1e-8, 6.4e-9, 1.1e-9; call 1's
1.2e-6 to 1.1e-9 likewise), so read the kept sigmas as ordering, not as values, above 1e-9.

## Floor A/B, call 3 of D3.01475f scored (read 19:55:21 from the log, jsonl, window_log and delta_watch by me; written 19:56 UTC)
Read: lam 1, |F| 2.243e-8 -> 1.922e-9 (cut 11.67), Delta 2.1351646792734386 (dDelta -9.49e-12), t_call 3165 s, wall 9753 s, RSS 3372 MB. Window 24: 14 removed (1.1e-9 down to 2.2e-18), 10 kept with Delta content, 3 of them sentinels (the strong end, per t5); max|dz| 0.652 full -> 0.0168 after removal. Delta watch: +1.671e-8, within the 5e-8 bar. window_log: lost_kept 3, full 0, no gap, agree 1.42e-2 over 14, --next EDGE_MISMATCH (rc 2).
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| lam | 1 at P 0.70 | 1 | hit |
| \|F\| after | 2e-9 (4e-10 to 8e-9) | 1.922e-9 | hit |
| cut of 5 or more | P 0.75 | 11.67 | hit |
| removed / kept | 14 (10-20) / 10 (4-14) | 14 / 10 | hit |
| lost_kept | 0-3 | 3 | hit (at the edge of the range) |
| max\|dz\| full -> after | 1.5 (0.2-3) -> 0.1 (0.02-0.4) | 0.652 -> 0.0168 | full: hit; after removal: MISS (below range) |
| Delta change | 1e-11 (1e-12 to 1e-9) | -9.49e-12 | hit |
| call end | 19:55 | state 3 at 19:55:21 | hit |
EDGE_MISMATCH. The pair that sets agree_rel 1.42e-2 is j13, window 1.0631e-10 against edge 1.0783e-10, the upper of a pair 1.4% apart (j12: 1.0488e-10 against 1.0502e-10, 1.3e-3). Every value below 1e-11 agrees to 1e-6 or better. My reading (an estimate, not tested): the same effect t5 gave for the sentinel. With sigma_min 2.2e-18 the rounding of ev, about 1/sigma_min^2 x 1e-16 ~ 2e19, is 20% of ev at sigma 1.06e-10 (ev 8.9e19), so a Ritz value there is unresolved at the 1e-2 level, and its drift between the two windows is rounding, not a window that is too small. Agreement at that pair was 2.6e-4 in call 2 (sigma_min 6.9e-18: rounding 2e18, 2.4% of ev, so a bound of 1.2% in sigma, while the pair agreed to 5.3e-6 and 2.6e-4; call 3's bound is 11% against the 1.4e-2 read. The bound is a worst case and overshoots both, so it explains the trend, not the size). No window is full, so the width rule does not need the edge here: --next would stay 24.
Standing rule on EDGE_MISMATCH: drop --junk_edge and report. s3i (3.0145f) has EDGE=${EDGE:-8}. The running A/B keeps its flags (the edge is log only). Conflict named to t5: the literal rule drops the edge log for 3.0145f, where shallower windows may fill and need it.

## Forecast: floor A/B call 4 of D3.01475f, written 19:56 UTC 14 Dec, after the call started at 19:55:21 and before any line of it
Disclosure: calls 1-3 (cuts 5.5, 13.6, 11.7, all lam 1) were read first. Guesses.
| Quantity | Guess (range) |
|---|---|
| lam | 1 at P 0.65 |
| \|F\| after (1.92e-9 before) | 2e-10 (3e-11 to 1e-9); cut under 10 (floor_cut ends the run) at P 0.50 |
| removed / kept | 14 (10-20) / 10 (6-14); lost_kept 3-5 |
| max\|dz\| full -> after removal | 0.3 (0.05-1) -> 0.01 (0.003-0.05) |
| Delta change | 1e-11 (1e-12 to 1e-10) |
| call end | 20:48 (3150-3300 s after 19:55:21) |
| the run | ends at call 4 by floor_cut P 0.50; reaches tol 1e-12 by call 6 P 0.15; passes gate v4 P 0.75 |

## window_log.py: the resolution scope (t5's hc 14 Dec 2026, 19:59 UTC; installed in place, the old file kept as window_log_pre_scope.py)
Rule: ev = 1/sigma^2 carries rounding of about eps/sigma_min^2, so a Ritz value is resolved only below sigma_min x 6.7e7. In --next the agreement set is cut to the values below a tenth of that bound (sigma_min x 6.7e6, sigma_min of that call's window), the 1e-2 bar stays for them, and the rest that the top rule would compare are listed as unresolved with the bound (stderr; the CSV has unres_n and res_bound at its end). The stdout of --next is still the width alone, which the chain scripts capture.
Controls (rc): the real 19:55 call 3 (sigma_min 2.2e-18, bound 1.5e-10): "24", rc 0, stderr "call 3: 2 unresolved ... 1.0488e-10, 1.0631e-10; bound 1.497e-10"; the old script printed EDGE_MISMATCH rc 2 on it. The same pair moved to 1.0e-12 (both window values and their edge partners scaled by 1.0e-12/1.0631e-10, same drifts, window and edge re-sorted together; moved_pair): EDGE_MISMATCH, rc 2. Both also run as selftest cases on planted records and with --real on the call 3 record. Mutations: noscope (no scope) and scope10 (scope at the bound, not a tenth of it) each make the unresolved-pair cases fail, selftest rc 1; full_any, nogap_ignore, agree_skip, agree_all, top_own and lost_zero still exit 1.
Old against new --next on the stored points (each file alone): see below.
    D3.0150/cj30150h22_D3.0150_M384.jsonl: old 24 rc 0  | new 24 rc 0 
    D3.0145/cj30145h22_D3.0145_M384.jsonl: old 24 rc 0  | new 24 rc 0 
    D3.01475/cj301475h22_D3.014750_M384.jsonl: old 24 rc 0  | new 24 rc 0 
    D3.01475f/cj301475fh22_D3.014750_M384.jsonl: old EDGE_MISMATCH rc 2  | new 24 rc 0 

## Floor A/B, call 4 of D3.01475f scored (read 20:49:33 from the log, jsonl, window_log and delta_watch by me; written 20:50 UTC)
Read: lam 1, |F| 1.922e-9 -> 2.906e-11 (cut 66.1), Delta 2.1351646792828375 (dDelta +9.40e-12), t_call 3187 s, wall 13004 s, RSS 3459 MB. Window 24: 14 removed (1.1e-9 down to 9.0e-19), 10 kept with Delta content, 3 of them sentinels; max|dz| 0.836 full -> 0.00202 after removal. Delta watch: +1.672e-8, within the bar. window_log (scoped): lost_kept 3, full 0, e[w] lost so gap 1, agree 1.04e-6 over 12 with 2 unresolved (1.0495e-10, 1.0628e-10; bound 6.0e-11), --next 24 rc 0. The run goes on (cut 66 is not a floor).
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| lam | 1 at P 0.65 | 1 | hit |
| \|F\| after | 2e-10 (3e-11 to 1e-9) | 2.906e-11 | MISS (below the range) |
| cut under 10 (floor_cut ends the run) | P 0.50 | 66.1 | MISS |
| removed / kept | 14 (10-20) / 10 (6-14) | 14 / 10 | hit |
| lost_kept | 3-5 | 3 | hit |
| max\|dz\| full -> after | 0.3 (0.05-1) -> 0.01 (0.003-0.05) | 0.836 -> 0.00202 | full: hit; after removal: MISS (below range) |
| Delta change | 1e-11 (1e-12 to 1e-10) | +9.40e-12 | hit |
| call end | 20:48 | state 4 at 20:49:33 | hit |
Pattern: the three |F| forecasts of this run (calls 2, 3, 4) were too high by 3.6, 1.0 and 6.9, and the post-removal max|dz| too high in calls 3 and 4. The cut grew from 11.7 to 66 in call 4, as a Newton step does once the junk no longer limits it.

## Forecast: floor A/B call 5 of D3.01475f, written 20:50 UTC 14 Dec, after the call started at 20:49:33 and before any line of it
Disclosure: calls 1-4 (cuts 5.5, 13.6, 11.7, 66, all lam 1) were read first. Guesses.
| Quantity | Guess (range) |
|---|---|
| lam | 1 at P 0.85 |
| \|F\| after (2.91e-11 before) | 4e-13 (5e-14 to 5e-12); below tol 1e-12 (converged) at P 0.60 |
| removed / kept | 14 (10-20) / 10 (6-14); lost_kept 3-5 |
| max\|dz\| full -> after removal | 0.1 (0.01-0.8) -> 3e-4 (3e-5 to 5e-3) |
| Delta change | 2e-12 (1e-13 to 2e-11) |
| call end | 21:43 (3150-3300 s after 20:49:33) |
| the run | converged at call 5 P 0.60; floor_cut or stall at call 5 P 0.30; call 6 needed P 0.10 |
| Delta watch at the end | within 5e-8 of the prediction P 0.95 (call 4: +1.672e-8) |
Chain 7 starts 3.0145f by itself at a converged or gate-pass end; the 3.0145 M 320 row is read by hand (nh/D3.0145h/nh3145hr_D3.0145_M320.json), not by the pilot.

## Floor A/B, call 5 of D3.01475f scored (read 21:45:09 from the log, jsonl, window_log and delta_watch by me; written 21:46 UTC)
Read: lam 1/32 (the first call with lam below 1 since the floor), |F| 2.906e-11 -> 2.760e-11 (cut 1.05), Delta 2.1351646792835113 (dDelta +6.74e-13), t_call 3203 s, wall 16341 s, RSS 3519 MB. Window 24: 12 removed (3.4e-12 down to 3.9e-19), 12 kept with Delta content, 5 of them sentinels (9.1e-9, 1.9e-9, 1.2e-9, 9.4e-10, 8.1e-10, 1.1e-10, 1.1e-10 below them); max|dz| 9.392 full -> 0.0228 after removal (call 4: 0.836 -> 0.00202). The 1.1e-9 and 1.1e-10 directions, removed in calls 1-4, are kept now. Delta watch: +1.672e-8, within the bar. window_log (scoped): lost_kept 5, full 0, e[w] lost so gap 1, agree 1.45e-9 over 10 with 2 unresolved (3.3418e-12, 3.3856e-12; bound 2.6e-11), --next 24 rc 0. The pilot: cut 1.05 with max|dz| 2.3e-2 above 1e-12 is not a floor; the run goes to call 6, the last.
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| lam | 1 at P 0.85 | 1/32 | MISS |
| \|F\| after | 4e-13 (5e-14 to 5e-12) | 2.760e-11 | MISS (above the range) |
| converged at call 5 | P 0.60 | no | MISS |
| floor_cut or stall at call 5 | P 0.30 | no stop yet; the cut is 1.05 at a level near 2.7e-11 | not scored (the pilot's rule did not fire) |
| removed / kept | 14 (10-20) / 10 (6-14) | 12 / 12 | hit |
| lost_kept | 3-5 | 5 | hit |
| max\|dz\| full -> after | 0.1 (0.01-0.8) -> 3e-4 (3e-5 to 5e-3) | 9.392 -> 0.0228 | MISS both |
| Delta change | 2e-12 (1e-13 to 2e-11) | +6.74e-13 | hit |
| call end | 21:43 (3150-3300 s) | state 5 at 21:45:09 (3336 s) | MISS by 36 s |
| Delta watch within the bar | P 0.95 | +1.672e-8 | hit |
Reading. |F| stopped at about 2.8e-11, the level of D 3.0150's stage 2 (2.67e-11 to 2.73e-11), so I read it as the floor of this 22-node M 384 build and not a failure of the floor option (a reading, not tested). The full step jumped from 0.84 to 9.4 and the line search took 5 halvings, with the window's composition changed (the 1.1e-9 and 1.1e-10 directions kept, 5 sentinels). My Newton-regime forecast (a cut that grew from call 3 to call 4) was wrong in kind: I did not forecast a floor at 3e-11.

## Forecast: floor A/B call 6 of D3.01475f (the last, it_max 6), written 21:46 UTC 14 Dec, after the call started at 21:45:09 and before any line of it
Disclosure: calls 1-5 were read first. Guesses.
| Quantity | Guess (range) |
|---|---|
| lam | 1/32 or lower at P 0.40; 1/8 to 1/4 at 0.25; 1/2 or 1 at 0.35 |
| \|F\| after (2.76e-11 before) | 2.7e-11 (2.2e-11 to 3.3e-11); a rise above 1.1 x 2.76e-11 = 3.04e-11 at P 0.20 |
| removed / kept | 12 (10-16) / 12 (8-14); lost_kept 3-6 |
| max\|dz\| full -> after removal | 3 (0.05-15) -> 0.01 (1e-3 to 0.05) |
| Delta change | 1e-12 (1e-13 to 2e-11) |
| call end | 22:40 (3250-3400 s after 21:45:09) |
| end reason | it_max (call 6) or stop_lam (two consecutive lam <= 1/8): either is a floor reason at a last cut below 10 |
| floor gate v4 | passes at P 0.75 (G1 and G2 and G4 sure; G3 fails if |F| rises more than 10% over the lowest); the run does not reach tol 1e-12 (P 0.97) |
| Delta watch at the end | within 5e-8 at P 0.97 (flat +1.672e-8 over states 2-5) |

## Floor A/B, call 6 of D3.01475f scored, and the A/B closed (read 22:39:35 from the log, jsonl, window_log, delta_watch and the gate by me; written 22:40 UTC)
Read: lam 1, |F| 2.760e-11 -> 2.678e-11 (cut 1.03), Delta 2.1351646792908237 (dDelta +7.31e-12), t_call 3202 s, wall 19606 s, RSS 3519 MB, end reason it_max, converged False. Window 24: 13 removed (1.1e-10 down to 3.8e-19), 11 kept with Delta content, 4 of them sentinels; max|dz| 9.213 full -> 0.00227 after removal. window_log (scoped): lost_kept 4, full 0, agree 2.44e-10 over 10, 5 unresolved (3.3e-12, 3.4e-12, 1.05e-10, 1.06e-10, 6.3e-10; bound 2.57e-11), --next 24 rc 0. Floor gate v4: G1 ok (it_max, last cut 1.03), G2 ok (2.678e-11), G3 ok (1.0000 x the lowest), G4 ok (7.3e-12): PASS. Delta watch at the end: +1.673e-8 against 2.1351646625658, bar 5e-8: within.
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| lam | 1/32 or lower 0.40; 1/8-1/4 0.25; 1/2 or 1 0.35 | 1 | hit (the 0.35 bucket) |
| \|F\| after | 2.7e-11 (2.2e-11 to 3.3e-11) | 2.678e-11 | hit |
| removed / kept | 12 (10-16) / 12 (8-14) | 13 / 11 | hit |
| lost_kept | 3-6 | 4 | hit |
| max\|dz\| full -> after | 3 (0.05-15) -> 0.01 (1e-3 to 0.05) | 9.213 -> 0.00227 | hit |
| Delta change | 1e-12 (1e-13 to 2e-11) | +7.31e-12 | hit |
| call end | 22:40 (3250-3400 s) | 22:39:35 (3266 s) | hit |
| end reason | it_max or stop_lam | it_max | hit |
| floor gate v4 | PASS at P 0.75 | PASS | hit |
| Delta watch within the bar | P 0.97 | +1.673e-8 | hit |
The A/B as a whole (6 calls, 19606 s = 5 h 27 min). |F| 1.679e-6, 3.044e-7, 2.243e-8, 1.922e-9, 2.906e-11, 2.760e-11, 2.678e-11; lam 1, 1, 1, 1, 1, 1/32, 1. Without the floor the unfloored D 3.01475 run stopped at call 3 (its |F| 1.679e-6). The floor option removed 12-18 directions a call and took lam 1 at calls 1-4 with cuts 5.5, 13.6, 11.7, 66; the end sits at the floor of 22-node M 384 stage 2 (2.67e-11 to 2.73e-11, D 3.0150). Delta over states 1-6: +1.673, +1.672, +1.671, +1.672, +1.672, +1.673e-8 above t5's prediction: flat to 2e-11, which says the freezing did not move Delta; it does not say whether the +1.67e-8 is the prediction's error or a bias common to all the states (state 0, from before the floor, already stood at +1.276e-8). It is 33% of the 5e-8 bar. Not tested here: Delta from a run with fewer frozen directions.
Forecast scoring over the run: the |F| forecasts of calls 2 and 4 were too high by 3.6 and 6.9 times, call 3's was on the mark (1.0), call 5's was below the read by a factor 70 (4e-13 against 2.76e-11), call 6's hit; I forecast a Newton rate until the floor showed, and call 5's floor at 2.8e-11 was the miss in kind.

## Forecast: D 3.0145f, the first call from the A/B state (stage 3 of chain 7), written 22:40 UTC 14 Dec, after the floor gate passed and the sign control started (22:39:40), before any line of the build or the pilot
Disclosure: guesses; the bases are the half step D 3.01475 (state 0 |F| 6.38e-4, call 1 lam 1, |F| 2.31e-6, 3200-3300 s of the junk solve plus a 53 min call) and the old D 3.0145 from 3.0150 (state 0 |F| 2.12e-3, call 1 lam 1/512, dz_full 2184). Differences: the step is 0.00025 as the half step's, the three nodes are the A/B state, 3.0150 and 3.0155, and the floor is in.
| Quantity | Guess (range) |
|---|---|
| build controls sign and zero | each exit 1 (as at 3.01475) at P 0.97; the HOLD line passes at P 0.95 |
| state 0 \|F\| | 7e-4 (2e-4 to 3e-3); at most 1e-2 (start_max) P 0.97 |
| call 1 lam | 1 at P 0.65; 1/2 to 1/8 at 0.2; below 1/8 at 0.15 |
| call 1 \|F\| after | 3e-6 (3e-7 to 3e-4) |
| call 1 removed (floor 1e-12 on top of the Delta-content rule) | 17 (12-24) |
| call 1 max\|dz\| full | 0.3 (0.05-20); the old D 3.0145 call 1's 2184 not repeated P 0.9 |
| call 1 Delta change | 1e-7 (1e-9 to 1e-6) |
| call 1 timing | the pilot starts about 22:43 (the half step's controls, build and blockF took 14:2x to 14:28:18, read from run.out) and call 1 ends 55-65 min later (the half step's call 1 took 53.6 min), about 23:40-23:50 |
| the run | converges or gate passes within 6 calls P 0.55; the walk's M 384 - M 320 bar of 5e-6 is read by hand from nh/D3.0145h/nh3145hr_D3.0145_M320.json |
Read by hand at each state of the new point; the 21-node M 320 row is Delta 2.1316864635191638 (converged True), and this is a 22-node M 384 point against it, with the old miss -3.102e-07 (M 384 - M 320, 21-node) as the base.

## D 3.0145f, build and state 0 read (22:42:45 UTC 14 Dec, by me from run.out, the build log and the pilot log; written 22:43)
Controls: sign rc 1 and zero rc 1 (each must be 1), build rc 0 (HOLD pass: Delta0 bit for bit the parabola's 2.1316860019802931098; B1 margin 5.835e-04, bar 4e-4; B2 kernel margin 5.835e-04, difference 1.92e-10), blockF rc 0, pilot start 22:42:06 (forecast 22:43: hit). State 0: |F| 1.09e-03 (forecast 7e-4, range 2e-4 to 3e-3: hit; under start_max 1e-2), Delta 2.1316860019802930, 3295 tilted steps. Against the 21-node M 320 row (2.1316864635191638): M 384 state 0 - M 320 = -4.62e-7, a start, not the result; the old 21-node 3.0145 end stood at -3.102e-07, bar 5e-6. Call 1 started 22:42:45; with 3295 steps in place of 2819 the call may run longer than the half step's 53.6 min: end 23:40 (23:35-23:55), guess.

## D 3.0145f, call 1 scored (read 23:44:25 from the log, jsonl and window_log by me; written 23:45 UTC)
Read: lam 1, |F| 1.0924e-3 -> 3.988e-4 (cut 2.74, not a floor), Delta 2.13168488541107 (dDelta -1.117e-6), t_call 3629 s, wall 3739 s, RSS 2114 MB. Window 24: 10 removed (9.8e-14 down to 5.2e-16, all below the 1e-12 floor), 14 kept with Delta content (4.0e-7 down to 1.4e-12; no sentinel); max|dz| 45.03 full -> 2.141 after removal. window_log: lost_kept 0, full 0, agree 3.53e-4 over 16, 0 unresolved (bound 3.5e-8), --next 24 rc 0. M 384 - M 320 (the 21-node row 2.1316864635191638): state 0 -4.62e-7, state 1 -1.578e-6 (bar 5e-6, not converged). The Delta watch of the A/B (prediction, bar 5e-8) belongs to D 3.01475 and does not apply here.
| Quantity | Forecast | Read | Score |
|---|---|---|---|
| lam | 1 at P 0.65 | 1 | hit |
| \|F\| after | 3e-6 (3e-7 to 3e-4) | 3.988e-4 | MISS (above the range) |
| removed | 17 (12-24) | 10 | MISS (below the range) |
| max\|dz\| full | 0.3 (0.05-20); the old 2184 not repeated at P 0.9 | 45.0 | MISS (above the range); the 2184 not repeated: hit |
| Delta change | 1e-7 (1e-9 to 1e-6) | -1.117e-6 | MISS (just above the range, 12%) |
| call end | 23:40 (23:35-23:55) | 23:44:25 | hit |
| state 0 \|F\| and start time | 7e-4 (2e-4 to 3e-3), 22:43 | 1.09e-3, 22:42:06 | hit |
Reading. The half step's call 1 cut |F| 276 times from 6.4e-4; this one cut it 2.7 times from 1.1e-3 with a step 45 times the half step's after the junk removal (2.14 against 0.0024). That is the regime of the old D 3.0145 call 1 (dz_full 2184, lam 1/512) at a smaller size, so a Newton rate for call 2 is not a safe forecast; the floor removed all 10 directions below 1e-12 and no Delta-carrying direction. This is a reading, not tested.

## Forecast: D 3.0145f call 2 of 6, written 23:45 UTC 14 Dec, after the call started at 23:44:25 and before any line of it
Disclosure: call 1 was read first. Guesses; the cut 2.74 at a step of 2.1 says the quadratic regime is not yet here.
| Quantity | Guess (range) |
|---|---|
| lam | 1 at P 0.50; 1/2 to 1/8 at 0.30; below 1/8 at 0.20 |
| \|F\| after (3.99e-4 before) | 1.5e-4 (2e-5 to 3.5e-4); a cut over 10 at P 0.25 |
| removed / kept | 10 (7-16) / 14 (8-17); lost_kept 0-2 |
| max\|dz\| full -> after removal | 15 (1-200) -> 0.8 (0.05-5) |
| Delta change | -3e-7 (|change| 1e-8 to 2e-6, sign unknown) |
| call end | 00:45 (3500-3800 s after 23:44:25: 00:43-00:48) |
| the run | converges or passes gate v4 within 6 calls P 0.40; the walk stops (stop_lam, line search) at P 0.30; ends at it_max with |F| above 1e-9 P 0.30 |

## 3.0145f and the half step: what state 0 was built from (14 Dec 23:5x UTC, t5's desk questions; no new compute)

Sources: the build logs, the pilots' jsonl, the inputs' logs, `pilot.extrapolate_poly` run on the nodes (the weights below are its own output, not my hand values).

### Input states (all M 384, 22 nodes, same layout; |F| is the 22-node state's)

| state | D | tilted steps | margin | |F| | made by |
|---|---|---|---|---|---|
| 3.01475f floor | 3.01475 | 2819 | 5.854e-4 | 2.68e-11 | A/B, state 6, ended at it_max |
| 3.0150 floor | 3.0150 | 2692 | 5.839e-4 | 2.75e-11 | stage 2, state 4, stall |
| 3.0155 | 3.0155 | 2379 | 5.821e-4 | 2.19e-9 (9.1e-14 at 21 nodes) | converged, node_half'd |
| 3.0160 | 3.0160 | 2076 | 5.738e-4 | 3.93e-11 (5.5e-13 at 21 nodes) | converged, node_half'd |
| 3.0170 | 3.0170 | 2049 | 5.741e-4 | 7.2e-14 (6.0e-14 at 21 nodes) | converged, node_half'd |

The 22-node |F| of 3.0155 sits in the block between the new node and x0 (2.19e-9, field a), not in the 21-node part.

### The three builds at D 3.0145 and 3.01475 (cubic through four states, nearest first; z1 = 1 - sum of the others)

| build | D | nodes (nearest first) | weights | sum abs | floor states | B1 margin / min x_xi | B2 diff | tilted steps | state 0 |F| |
|---|---|---|---|---|---|---|---|---|---|
| old 3.0145 | 3.0145 | 3.0150f, 3.0155, 3.0160, 3.0170 | 3.75, -5, 2.5, -0.25 | 11.5 | 3.0150 (w 3.75) | 5.827e-4 / 0.776 | 3.05e-11 | 2949 | 2.12e-3 |
| half step | 3.01475 | 3.0150f, 3.0155, 3.0160, 3.0170 | 2.109, -1.875, 0.844, -0.078 | 4.91 | 3.0150 (w 2.11) | 5.854e-4 / 0.781 | 1.81e-10 | 2819 | 6.38e-4 |
| 3.0145f | 3.0145 | 3.01475f, 3.0150f, 3.0155, 3.0160 | 3.2, -3.0, 1.0, -0.2 | 7.4 | 3.01475 (w 3.2), 3.0150 (w -3.0) | 5.835e-4 / 0.776 | 1.92e-10 | 3295 | 1.09e-3 |

All three: HOLD passed (hold_k 60, only m_h and a_h changed; max change 1.78e-3, 6.7e-4, 1.07e-3), B1 bar 4e-4 and 0.2, B2 bars 3.5e-4 and 5e-5, Delta0 the cubic's own.

### Premise corrections

* 1.68e-6 is not a build. It is state 3 of the half step's run (after three Newton calls). The half step's build, state 0, was 6.38e-4.
* 3.01475's build was not from converged states only. Its z1 was the 3.0150 floor state, weight 2.11.
* No build in the record starts near 1e-6. The converged-only builds of the 21-node era (parabolas through three converged states, nearest 0.0004-0.001 away) started at 1.08e-3 to 9.17e-3. A converged-only cubic at 3.01475 (3.0155, 3.0160, 3.0170, 3.0180) has distance product 6.86e-12 against 0.527e-12 for the half step, so it would start about 13 times higher, near 8e-3.

### Calls so far (jsonl)

| run | it | |F| after | lam | dz_full | dz after removal | removed | largest removed sigma | next kept sigma |
|---|---|---|---|---|---|---|---|---|
| half | 1 | 2.31e-6 | 1 | 246.7 | 0.30 | 18 | 1.2e-8 | 6.1e-8 (and a lost value) |
| half | 2 | 1.52e-6 | 1/4 | 2.89 | 3.14 | 16 | 6.7e-8 | lost values |
| half | 3 | 1.68e-6 | 1/4 | 3.70 | 3.27 | 8 | 1.1e-9 | 3.4e-6 |
| old 3.0145 | 1 | 2.11e-3 | 1/512 | 2184 | 2182 | 14 | | |
| 3.0145f | 1 | 3.99e-4 | 1 | 45.0 | 2.14 | 10 | 9.8e-14 | 1.4e-12 edge, 4.0e-7 first kept weak |

### State 0's |F| split into strong and weak part: not available

* `F` in the jsonl is a max-norm. It is not additive in a split, and the jsonl and window_log hold no left vectors and no projections of F onto them.
* An exact split needs one junk solve at state 0 with the left vectors kept (about 55 min of heavy compute). Not run.
* What the data bound (linear model, labeled as such): a lam 1 step through the kept directions removes the kept part of F and leaves the removed-direction part plus nonlinear terms. After call 1 the 3.0145f residual is 3.99e-4 of 1.09e-3, 37% in max-norm. The weak part is at most that, so at least about 86% of state 0's squared norm is in the kept directions (if max-norm ratios stand in for 2-norm ratios). For the half step it is 2.31e-6 of 6.38e-4, 0.4%.
* The removed directions of 3.0145f are all below sigma 1e-13: a change of the state by 1e3 along them moves F by under 1e-10. So whatever F they hold cannot be cured by Newton there, and the 3.99e-4 that call 1 left is where the weak part, if any, sits.

### Scoring t5's guess

* The weights on the floor states are 3.2 and -3.0 (3.0145f), 3.75 (old), 2.11 (half). Not 4 to 10. The sum of abs weights is 7.4.
* Distance-product scaling of the cubic interpolation error (product of the |D - node| in units of 1e-3): old 1.875, half 0.527, 3.0145f 0.1875. State 0 |F| divided by it: 1.13e-3, 1.21e-3, 5.81e-3. Old and half agree to 7%. 3.0145f is 4.8 times above that line: pure interpolation error does not account for it. This agrees with t5's direction: the extra comes from the floor states.
* A floor-state model: each floor state i contributes its frozen weak error times w_i times its distance d_i to the new D (the weak error is invisible at its own D and shows up through J(D) - J(D_i), which grows with d_i). Units w_i d_i in 1e-4: old -18.75, half -5.27, 3.0145f -8.0 (3.01475f) and +15.0 (3.0150). One constant k = 1.13e-4 from the old build gives half 5.96e-4 against 6.38e-4 observed (7%). For 3.0145f it gives 7.9e-4 (the two errors fully correlated) to 1.9e-3 (uncorrelated); observed 1.09e-3 needs a correlation of about 0.8. That is plausible, since the 3.01475f floor state was itself built from the 3.0150 floor state, so it inherited its weak error. But it is one constant fitted on one point, checked on another, with a bracket on the third. It does not prove the mechanism. It does not distinguish "some directions are no longer weak" from other readings of the excess.
* A test the model can fail, no run done: build D 3.0145 from 3.01475f, 3.0155, 3.0160, 3.0170 (one floor state, weights 1.778, -1.667, 1.0, -0.111, w d = -4.44). The floor model says state 0 near 5.0e-4. Distance-product scaling says 1.1e-3 (product 0.937). The two differ by 2.2 times. The build and one residual evaluation take about 2 min of 10 threads.
* The exact split (one junk solve at state 0) is the direct test of the guess. 55 min.

## Why call 1 of 3.0145f cut 2.7x and the half step's cut 277x: the window (14 Dec 23:5x UTC, t5's question; desk only)

Source: call 1's jsonl record and log line (`junk_sigma`, `weak_kept_sigma`, `junk_edge_sigma`), and `driver.junk_subspace` (overlay_floor): a direction of the 24-wide window is removed when |Delta component| < 1e-9 or sigma < 1e-12 (the floor); otherwise it is kept.

| call | removed | largest removed sigma | kept weak | kept below 1e-10 | kept below 1e-9 | dz_full | dz after removal | |F| cut |
|---|---|---|---|---|---|---|---|---|
| half step, call 1 | 18 | 1.2e-8 | 6 (one lost) | 0 | 0 | 247 | 0.30 | 277x |
| A/B call 1 | 15 | 1.1e-9 | 9 | 0 | 1 | 1.19 | 0.16 | 5.5x |
| 3.0145f, call 1 | 10 | 9.8e-14 | 14 | 4 | 6 | 45.0 | 2.14 | 2.74x |

Kept weak sigmas of 3.0145f call 1: 1.43e-12, 1.44e-12, 5.29e-11, 5.42e-11, 8.06e-10, 8.21e-10, 7.95e-9, 8.62e-9 (log: 8.0e-9), 4.4e-8, 4.2e-8, 1.8e-7, 1.8e-7, 3.8e-7, 4.0e-7 (the log line rounds these to two digits).

* Kept below 1e-10: four, in two near-degenerate pairs (1.43e-12 and 1.44e-12; 5.29e-11 and 5.42e-11). Below 1e-9 six (add the pair at 8.1e-10 and 8.2e-10). Below 1e-7 twelve.
* Their Delta components are not stored: `junk_subspace` returns only the sigmas. What the rule fixes: each of the four has |Delta component| of at least 1e-9 and sigma of at least 1e-12, or it would have been removed. The values need the window recomputed, which means the state's Jacobian again (call 1's t_jac was 3611 s of 3669 s), about an hour of 10 threads. Not run.
* The kept pairs sit on the ladder of pairs the half step removed: half step removed pairs at 1.2e-8, 1.1e-9, 1.1e-10, 3.4e-12; 3.0145f's pairs at 7.9e-9 and 8.6e-9, 8.1e-10, 5.4e-11, 1.4e-12 are each 0.4 to 0.7 times those. A match by sigma, not by vector. If it holds, those pairs now have Delta content of 1e-9 or more and are no longer junk, and the 1e-12 floor lets the pair at 1.4e-12 through by a factor 1.4.
* The step after removal is 2.14 against 0.30 in the half step: 7 times larger. The F component along a kept direction is at most sigma times the step's 2-norm (at most 188 times its max-norm, 400): at most 6e-10 for the 1.4e-12 pair and 2.2e-8 for the 5.4e-11 pair, against |F| 1.09e-3. So in the linear model these four carry nothing of F. They can carry the step: a step of size 2 along sigma 1.4e-12 is a component of F, or of the LU's rounding, of about 3e-12. The jsonl does not tell which of the 14 kept directions made the 2.14.
* Candidate reading, not shown: the step in the kept space is large because it includes the pairs between 1e-12 and 1e-8, which the half step removed; the nonlinear remainder of a step of size 2 is the 3.99e-4 left after call 1. The f64g call (unrun) separates a rounding-made step (a refinement correction near the step's size) from a nonlinear one. The removal of the pairs below 1e-9 by sigma (floor 1e-9 instead of 1e-12) is the other test: one call at state 0, an hour.
* Kept below 1e-9 in the A/B: one in calls 1-3, two in call 4, four in call 5 (lam 1/32, dz_full 9.39), three in call 6 (dz_full 9.21). Calls 5 and 6, the A/B's two calls with dz_full above 9, have the most. Their step after removal was small (0.023 and 0.0023), so they do not reproduce 3.0145f's 2.14. Six calls is a count, not a rule.

## Test build D 3.0145 from 3.01475f, 3.0155, 3.0160, 3.0170 (unit i1153h22t, started 23:54:48 UTC, 1 thread, nice 19; t5's bars)

Forecast written at 23:57, before the kernel's |F| line: floor model 5.0e-4, distance-product scaling 1.1e-3. Bars t5 set: below 7e-4 favours the floor model, above 9e-4 the scaling, between no verdict. My odds: below 7e-4 0.45, between 0.25, above 9e-4 0.30. The scaling already missed 3.0145f by 4.8x, but the floor model's constant comes from one build.

Result (build ended 00:01:45 UTC, 417 s, rc 0; kernel on the new chart 331 s at 1 thread). D 3.0145 from 3.01475f, 3.0155, 3.0160, 3.0170: state 0 |F| 1.072e-3, B1 5.835e-4, B2 passed (difference 6.85e-11), HOLD passed (768 unknowns changed, all m_h and a_h). Delta0 2.13168603780 (3.0145f's build: 2.13168600198; 3.6e-9 apart, against the 1.1e-6 call 1 moved it).

| build of D 3.0145 | nodes | product (1e-3 units) | floor model | distance product | state 0 |F| observed |
|---|---|---|---|---|---|
| old (D3.0145) | 3.0150, 3.0155, 3.0160, 3.0170 | 1.875 | fitted | fitted | 2.115e-3 |
| 3.0145f | 3.01475f, 3.0150, 3.0155, 3.0160 | 0.1875 | 7.9e-4 to 1.9e-3 | 2.1e-4 | 1.092e-3 |
| this test | 3.01475f, 3.0155, 3.0160, 3.0170 | 0.937 | 5.0e-4 | 1.06e-3 to 1.1e-3 | 1.072e-3 |

Score against t5's bars: 1.072e-3 is above 9e-4, so the distance-product scaling is favoured, and my floor-model forecast (5.0e-4, odds 0.45 below 7e-4) missed by 2.1 times. The scaling hit the test within 2%.
Read: the test does not settle it. The scaling missed 3.0145f by 4.8 times (2.1e-4 against 1.092e-3), and the floor model misses the test by 2.1 times. Neither model has now been right on both new builds. What the data show: two builds with interpolation products 5 times apart and one different node (3.0150 against 3.0170) give state 0 |F| 1.092e-3 and 1.072e-3, within 2%, while the old build on the same four nodes as the half step gave 2.1e-3 and the half step 6.4e-4. The common part of the two new builds is the three nodes 3.01475f, 3.0155, 3.0160. Hypothesis, not tested: state 0's |F| at 3.0145 is set by something those three share (the floor state 3.01475f's weak error is one candidate) and not by the weights. A test that could fail: a build without 3.01475f, from 3.0150 (floor), 3.0155, 3.0160, 3.0170, is the old build and gave 2.1e-3, so it cannot separate the readings. A build from three converged nodes only (3.0155, 3.0160, 3.0170) and the floor state taken out of the cubic would, but it is an extrapolation of 1e-3 and not proposed. No further build without t5.

## Second test: D 3.0145 from 3.01475f, 3.0150f, 3.0155, 3.0170, with no 3.0160 (t5's hc 00:0x UTC 15 Dec; unit i1153h22u, 1 thread, nice 19)

t5's reading: state 0 |F| is about 1.08e-3 times the weight of the 3.0160 node (weights 1, 1, 2.5, 0.844 for 3.0145f, the test, old, half). Check against the builds table above: 3.0160's weight in 3.0145f is -0.2 (3.2, -3.0, 1.0, -0.2), not 1; the 1.0 there is 3.0155's. With 0.2 the reading gives 2.2e-4 for 3.0145f against 1.092e-3 observed (4.9 times low). For the other three it gives 1.08e-3 (obs 1.072e-3), 2.7e-3 (obs 2.12e-3), 0.91e-3 (obs 0.64e-3). So three of four fit and 3.0145f does not. Weights of the new build, from the nodes at 0.25, 0.5, 1.0, 2.5 (units 1e-3 from D): 2.963, -2.5, 0.5556, -0.0185 (sum 1; hand values, `extrapolate_poly` prints its own in the build log). Product of distances 0.3125, so distance scaling 3.5e-4 (c = 1.13e-3).
Bars, written before the run (t5's): below 4e-4, 3.0160's state carries the excess; above 7e-4 rejects that; between no verdict.
Readings and what each gives here: (A) 3.0160's state carries it: weight 0 here, so near the interpolation line, 3.5e-4 or below. (B) the floor pair 3.01475f and 3.0150f carries it, as 3.0145f's 1.09e-3 does: the pair's weights here (2.96, -2.50) are close to 3.0145f's (3.2, -3.0), so about 0.9e-3. (C) the interpolation line alone: 3.5e-4. Forecast 8e-4, range 3e-4 to 1.4e-3. Odds: below 4e-4 0.25, between 0.20, above 7e-4 0.55.

### 3.0160's provenance against the other nodes (t5's hc 15 Dec; read from the five npz metas, the node_half jsons and logs, the 21-node walks' jsonl; no run)

| node | file (under nh/h22/ unless stated) | made how, where, when | D in meta | |F| at its own D | segs: valley, last | its own start: nodes, product of the distances (1e-3 units), state 0 |F|, Newton steps |
|---|---|---|---|---|---|---|
| 3.01475f | D3.01475f/cj301475fh22_D3.014750_M384_fail.npz | 22-node native, half step's pilot (pilot_4348563d, junk 24 edge 8), dh610, 14 Dec | 3.01475 | 2.68e-11 | 2819, 276 | 3.0150f, 3.0155, 3.0160, 3.0170: 0.527, 6.38e-4 at state 0, then the half step's calls and the floor A/B |
| 3.0150f | D3.0150/cj30150h22_D3.0150_M384_fail.npz | node_half of cont384j/D3.0150/cj30150v16 (21-node, 3.18e-11), then pilot_e1e775d8b junk 24, dh610, 14 Dec | 3.015 | 2.75e-11 | 2692, 276 | 3.0155, 3.0160, 3.0170, 3.0180: 3.0, 2.32e-3 (21-node), junk 16 restart ended at its floor |
| 3.0155c | conv/cj30155h22c_D3.0155_M384.npz | node_half (12:20 UTC 14 Dec, 60 s) of cont384j/D3.0155 (junk 8, dh610, 13 Dec); not re-solved | 3.0155 | 2.19e-9 (was 9.13e-14 at 21 nodes) | 2379, 246 | 3.0160, 3.0170, 3.0180, 3.0184: 5.44, 3.23e-3, 4 steps |
| 3.0160c | conv/cj30160h22c_D3.0160_M384.npz | node_half (12:21, 56 s) of cont384j/D3.0160 (junk 8, dh610, 13 Dec 21:01); not re-solved | 3.016 | 3.93e-11 (was 5.49e-13) | 2076, 216 | 3.0170, 3.0180, 3.0184, 3.0193: 15.84, 9.17e-3, 4 steps |
| 3.0170c | conv/cj30170h22c_D3.0170_M384.npz | node_half (12:22, 46 s) of cont384j/D3.0170 (junk 8, dh610, 13 Dec); not re-solved | 3.017 | 7.20e-14 (was 6.04e-14) | 2049, 190 | 3.0180, 3.0184, 3.0193, 3.0202: 10.3, 4.36e-3, 3 steps |

Same in all five: M 384, 22 nodes with the same positions (the 22nd, x_new 0.9875, is the node_half node, x0 0.975; in the 3.01475f and 3.0150f states it is a native node of the solve), kt 36, kc 100, ks 250, A 0.00145, kappa 5.5, valley [0.005, 0.02], 35329 unknowns, `mutate` empty, D a double whose repr is the decimal of the name (3.016, 3.0155, 3.017, 3.015, 3.01475). node_half's checks N1, N2 and N3 passed on the three conv files (the other blocks found again bit for bit).
Plan: 21 segments in each. Nineteen have the same step counts in all five; only the valley segment and the last one differ (table). No plan hash is logged in meta; sha256 of json.dumps(segs)[:12] by me: ce38f90bf92a, 081cf149c44f, 03972277f851, 66d84bd09171, ccdc81731af4 (in the order of the table). Valley steps against D, per 1e-3: -508 (3.01475 to 3.0150), -626 (to 3.0155), -606 (to 3.0160), -27 (to 3.0170): the plan size follows a steep line up to 3.0160 and flattens between 3.0160 and 3.0170. 3.0160 is the last point on the line, not an outlier of it. Last segment: 276, 276, 246, 216, 190.
Chart: each file carries its own h and hp (designed on its own march; meta h, hp, design). Max |h - h(3.01475f)| per 1e-3 of distance in D: 1.007e-4 (3.0150f), 1.009e-4 (3.0155c), 1.035e-4 (3.0160c), 1.096e-4 (3.0170c); the same for hp: 9.2e-4, 8.3e-4, 7.9e-4, 6.9e-4 (smooth). 3.0160's chart is on the trend.
Resampling: none. `march_rn.build` loads the five unknown vectors, `in_layout` returns them unchanged when the nodes are equal to Z1's (they are), and `pilot.extrapolate_poly` forms z1 + sum L_i (z_i - z1) on the 35329 unknowns directly. The plan of each node is not used; the new state's plan is marched on the predicted state in Z1's chart (2819 points in x, 3136 tilted steps for the two tests). Each node's unknowns were converged on that node's own chart and plan, and the combination takes no account of that, the same for all five.
What sets 3.0160 apart (facts, not a verdict): (1) its own 21-node start was the farthest extrapolation of the five (product 15.84 against 0.53 to 10.3) and the worst start: |F| 9.17e-3 against 2.3e-3 to 4.4e-3 (3.0150 2.32e-3, 3.0155 3.23e-3, 3.0170 4.36e-3, 3.01475 6.38e-4). Its start's weights were -15.2, 13.1, -1.78 (3.0170c's -11.4, 4.25, -0.90; 3.0155c's -2.6, 2.7, -1.4); the hold of harmonics |k| >= 60 changed it by 2.2e-3, against 0.59e-3 to 1.5e-3 for the others. (2) Of the three walk nodes its 21-node floor was the highest: 5.49e-13 (3.0155 9.13e-14, 3.0170 6.04e-14), with the series block at 1.09e-15, so its residual sat in the other blocks. (3) After node_half 3.0155 has the largest |F|: 2.19e-9 against 3.93e-11 here, and its weights in the builds are -5, -1.875, 1.0, -1.667 and 0.556 (old, half, 3.0145f, test, this one). Nothing in the file or in node_half's three checks is wrong in 3.0160 specifically.
A converged state keeps the weak-direction part of the error of its start (the Newton step does not move it when sigma is below the junk floor), so the node with the worst start is the one that would carry the most. That is t5's reading in the form the files support; it does not use the weights of the builds. Same leave-one-out idea as a test: not possible here, since with five states the 4th divided difference is a single number and every held-out error is proportional to the product of the distances (I ran it; err/product 2.480 at the same unknown for all five, as it must be).

Result of the second test (build ended 00:17:39 UTC, 758 s at 1 thread beside call 2; rc 0; kernel on the new chart 695 s): D 3.0145 from 3.01475f, 3.0150f, 3.0155, 3.0170 (weights from the hand values: 2.963, -2.5, 0.5556, -0.0185; extrapolate_poly's own are not printed in the log): state 0 |F| 9.664e-4. HOLD passed (768 unknowns changed, all m_h and a_h, max change 8.58e-4), B1 5.835e-4 / 0.776, B2 difference 1.78e-10. Delta0 2.13168600795 (test3 2.13168603780, 3.0145f 2.13168600198; spread 3.6e-9).
Scored on t5's bars: above 7e-4, so "3.0160's state carries the excess" is rejected. Without 3.0160, |F| is 9.66e-4 against 1.07e-3 with it (test3) and 1.09e-3 in 3.0145f: a drop of 10%, where reading A needed a drop to below 4e-4. My forecast 8e-4 (range 3e-4 to 1.4e-3, odds above 7e-4 0.55): hit, 21% low. Reading B (the floor pair, 0.9e-3) 7% low; reading C, the interpolation line alone (3.5e-4), 2.8 times low. t5's reading A also had the weight of 3.0160 in 3.0145f wrong (-0.2, not 1).

| build | D | Z1, distance d (1e-3) | other nodes | state 0 |F| | |F| / d |
|---|---|---|---|---|---|
| old | 3.0145 | 3.0150f, 0.50 | 3.0155, 3.0160, 3.0170 | 2.115e-3 | 4.23e-3 |
| 3.0145f | 3.0145 | 3.01475f, 0.25 | 3.0150f, 3.0155, 3.0160 | 1.092e-3 | 4.37e-3 |
| test3 | 3.0145 | 3.01475f, 0.25 | 3.0155, 3.0160, 3.0170 | 1.072e-3 | 4.29e-3 |
| test4 | 3.0145 | 3.01475f, 0.25 | 3.0150f, 3.0155, 3.0170 | 9.664e-4 | 3.87e-3 |
| half step | 3.01475 | 3.0150f, 0.25 | 3.0155, 3.0160, 3.0170 | 6.38e-4 | 2.55e-3 |

Read: at D 3.0145 the four builds, with three different sets of three other nodes, weights from -5 to +2.96 on the same node, and Z1 at two distances, give |F| / d between 3.87e-3 and 4.37e-3 (+-6%). The other nodes do not matter at that level: dropping any one of 3.0150f, 3.0160 or 3.0170 moved |F| by under 12%. What is common is the distance from Z1 to D, and |F| is linear in it (0.25 to 0.5 doubles it, 2.115 / 1.08). The half step's 2.55e-3 per unit sits lower: another D and Z1 at 3.0150f.
Hypothesis (not tested): the cubic's correction terms do not lower state 0's max |F| below what Z1 copied to the new D would have, the error is first order in d and sits in a part of the state the interpolation of the nodes does not follow. Two builds would test it, build only, no pilot call, the same start-state code with fewer states: Z1 copied (3.01475f at D 3.0145; ~10 min at 1 thread) and the secant through 3.01475f and 3.0150f. If the copy gives about 1.0e-3 the three further nodes add nothing at the |F| level. Not run: t5's call.

## Controls (i) and (ii) at D 3.0145: 3.01475f copied, and the secant through 3.01475f and 3.0150f (t5's hc 15 Dec, UTC)

Setup (script run_h22_s3n_ctl.sh, unit i1153h22v, 1 thread, nice 19, build only; builds started 00:25): build_ctl_b3.py wraps march_rn.py --build (rev fcf6368e) with the start state replaced and prints state 0's residual by block beside the plans' step counts. Its table was checked on a planted spike in block 7 (named correctly) and with the blocks read one off (fails, exit 1). Block b of the residual: b = 0 the condition at the first node, b = s + 1 the end of segment s (s = 0..20; the valley is segment 6, block 7; the last is segment 20, block 21), b = 22 the horizon (the rule of hp/i1153/fblocks.py). Chart.F keeps the residual and returns the stored value for the build's second call on the same unknowns: the same number from one evaluation where the build made two.
A first run (s3m) started with the copy keeping Z1's Delta (2.1351646792908237), stopped after 40 s: Delta moves 14 per unit D here, so that copy sits 3.5e-3 off the cubic's 2.13168600198 in Delta alone, which is not t5's "copied to D". Order now: (i) Z1's unknowns with Delta replaced by 3.0145f's cubic Delta0 (dir D3.0145v), (ii) the secant, its own Delta (D3.0145w), and as an extra (iii) Z1 copied whole, Delta included (D3.0145x), to size Delta's part. About 12 min each; (i) ends about 00:37, (ii) 00:50, (iii) 01:02.
Bars (t5, written first): (i) and (ii) both 0.8e-3 to 1.3e-3: the interpolation adds nothing at the max|F| level; (i) above 2e-3: the cubic was helping, the hypothesis is out; else no verdict. Plan reading (t5): max|F| in the blocks of the segments whose step count differs (blocks 7 and 21, and 22 if the horizon's counts) supports it; elsewhere is against it.
Forecast (written 00:26, before any control kernel line): 
- (i) |F| 1.0e-3 (range 0.3e-3 to 4e-3): P(0.8 to 1.3e-3) 0.30, P(below 0.8e-3) 0.25, P(1.3 to 2e-3) 0.20, P(above 2e-3) 0.25. Reason for the spread: at first order a copy leaves (dF/dD) times 2.5e-4, whose size I do not know; the cubic removes it in principle, and the data (|F| linear in d, independent of the other nodes) says it does not remove the part that sets max|F|.
- (ii) the secant, weights 2 and -1: 1.0e-3 (0.5e-3 to 3e-3).
- (iii) Z1 whole with its own Delta: above 3e-3 at P 0.7 (Delta alone is 3.5e-3 off).
- Where max|F| sits: the 3.0145f start's blockF had blocks 22 (horizon, 1.092e-3), 5 and 6 (1.06e-3) and 4 (3.2e-4), the rest below. For (i) and (ii): the largest block is 22, 5 or 6 at P 0.65; block 7 (valley) or 21 (last segment) at P 0.20; another at 0.15. So the plan reading is supported at P 0.2.

Control (i) result (build ended 00:32:10 UTC, 417 s; D3.0145v, copy of 3.01475f's unknowns with the cubic's Delta0): state 0 max|F| 1.019e-1 (forecast 1.0e-3: 100 times off; my P for above 2e-3 was 0.25). B1 and B2 passed (kernel margin 5.8503e-4), plan 3047 steps in the valley (Z1's 2819; the cubic builds 3136 and 3272), end rel 8.2e-3 (cubic builds 1.6e-7). On t5's bar: above 2e-3, so the cubic was helping and "the interpolation adds nothing" is out. The cubic cuts the copy's max|F| by 100 (1.02e-1 to 1.07e-3 at the same Z1 and d).
Where it sits: block 7 (the end of the valley segment), field f2, row 124, 1.019e-1. By block: 3.8e-5 (0), 1.2e-4, 4.0e-4, 1.3e-3, 3.7e-3, 1.0e-2, 3.0e-2 (block 6), 1.02e-1 (7), 5.0e-2 (8), 2.1e-2, 1.1e-2, 6.7e-3, 4.4e-3, 4.3e-3, 3.1e-3, 2.4e-3, 1.9e-3, 1.6e-3, 1.4e-3, 6.3e-4, 4.7e-4, 4.7e-4 (21), 2.1e-4 (22, horizon); phase row 5e-14. The step counts differ only in segment 6 (2819 -> 3047), so block 7 is a differing segment, but blocks 1 to 6, whose plans are identical to Z1's, rise by 2.9 to 3.4 per block into it and 8 falls to half of it: a smooth curve through the valley, not a spike in the differing segment. Same reading for the last segment (block 21, 276 -> 276: no difference): 4.7e-4, on the tail.
Not the plan, then, as far as this table goes, but the table cannot tell a plan jump from the D-dependence, since both live in the same segment. A direct test: Z1's own converged state (D 3.01475) on the chart and plan of the new D (valley 3136) with D unchanged. If the plan or chart mattered at 1e-3, |F| jumps from 2.7e-11 to about that; if the Taylor marches are accurate it stays near 1e-11. Unit i1153h22p, three one-thread evaluations in parallel (own: the control, must give 2.7e-11; new; coarse: the new plan with every other valley point dropped, which must come out far above own's or the test cannot see a plan). Forecast (00:34): own 2.7e-11 (P 0.9 within a factor 3); new below 1e-8 P 0.70, between 1e-8 and 1e-4 P 0.15, about 1e-3 or more P 0.15; coarse above 1e-6 P 0.75. If coarse stays near own's the test is void.

## Test (iv): W9's start (D 3.010625, M 320) from mm5's W7, W6, W5, W4 (t5's hc 15 Dec)

Files read at 00:36: W7, W6, W5, W4 and W9 of the push clone's I1153-mm5/frontier/h22: all M 320, 22 nodes (the same as each other), 29441 unknowns, designed chart (h in meta), valley 2431 steps in all five, A 0.00145, kappa 5.5, kt 36, kc 100, ks 250: the layout march_rn.py --build takes. D 3.0106875, 3.01071875, 3.01075, 3.01078125 (equally spaced, 3.125e-5), W9 at 3.010625 = two spacings below W7. W9's walk: state 0 |F| 4.0531e-2, then 2.37e-4 (call 1), 1e-6, 0 (4 calls of about 2000 s). Cubic weights at x = 2, 3, 4, 5 spacings: 10, -20, 15, -4 (norm 27.6; 3.0145f's were 3.2, -3.0, 1.0, -0.2, norm 4.5). Same flags as my 3.0145 builds (--delta0 quad --hold_k 60), one thread, nice 19; script run_h22_s3p_iv.sh, unit i1153h22q, build_ctl_b4.py --ctl cubic (the build unchanged; it adds the residual table), then iv_truth_b4.py compares the built state with W9's converged state by block of unknowns (the copy W7 beside it).
Bars (t5): below 4e-3: the walk should build its starts; 4e-3 to 2e-2: no verdict; above 2e-2: the copy is as good at this distance.
Forecast (written 00:36, before any kernel line): state 0 max|F| 2e-3 (range 2e-4 to 1.5e-2). P(below 4e-3) 0.65, P(4e-3 to 2e-2) 0.30, P(above 2e-2) 0.05. Two scalings bracket it: my 3.0145 builds gave |F| about 4.1e-3 per 1e-3 of the distance to Z1 (here 0.0625e-3: 2.6e-4), or proportional to the weight norm (1.07e-3 x 27.6 / 2.6 for test 1: 1.1e-2). The copies: my 3.0145 copy gave 408 per unit D, W9's walk start 648 per unit D, so the copy is worse here per distance. B1 and B2 pass at P 0.9 (the chart is designed on the predicted state's march at each build); a refusal of the layout at P 0.03.

### Plan test result (units i1153h22p 00:33:50 to 00:36:55, i1153h22r 00:38 to 00:42:53; read 00:43 by me; D3.0145p/plan_*.json)

Z1 = 3.01475f's converged unknowns at its own D (3.01475), evaluated on three plans, one thread each:
| mode | valley steps | max abs F | largest block |
|---|---|---|---|
| own (Z1's chart and plan) | 2819 | 2.678e-11 | 14 |
| new (chart h, hp and plan of 3.0145f's start) | 3295 | 2.0645e-05 | 7 |
| coarse (new, every other valley point) | 1648 | 2.0645e-05, bit for bit new's | 7 |
| drop:1 (new, harness control) | 3295 | equals new bit for bit | 7 |
| drop:3 | 1099 | 2.0645365199564e-05 (new: ...199560e-05) | 7 |
| drop:8 | 412 | NaN (the march fails) | 7 |
Every block but 7 is identical in own and new to the printed digits (block 8 stays 2.37e-12): only the valley segment sees the new chart and plan, as it should. Own is the control and holds (2.7e-11 against the 2.68e-11 of the run's record).
Coarse equalled new to the last bit, so as designed it showed nothing about the plan (my 00:34 pass criterion, "coarse far above own's", was met by new's own 2e-5 and was no test of the plan). The drop runs fix that: the kernel does read the plan (drop:8 fails, drop:3 differs from new in the 12th digit), and a plan with a third of the steps leaves block 7 at 2.06454e-5 to 4e-17 absolute. So the valley's step count and point placement do not move the residual of a converged state; the chart (h, hp) of the new start moves block 7 by 2.06e-5, which is 1.9% of 3.0145f's start |F| 1.092e-3 and in a block (7) that is not the largest block of the cubic builds (22, 5, 6). The last segment's plan is the same 276 steps in own and new (no plan difference to test there).
Scoring: own 2.7e-11 within a factor 3 (P 0.9): hit. New below 1e-8 (P 0.70): missed; it is 2.06e-5 (my bin 1e-8 to 1e-4, P 0.15). Coarse above 1e-6 (P 0.75): met by value, void as a control. Reading for t5's plan candidate: against, at the 2% level, for the valley. Not tested: the plans of the other segments (they are identical in Z1 and the builds' starts).

## Test (iv) result: W9's start from W7, W6, W5, W4 (unit i1153h22q, build 00:36:33 to 00:42:30, 307 s; read 00:43 by me)

State 0 max|F| 1.283e-3 at D 3.010625, M 320, 22 nodes. Forecast 2e-3 (2e-4 to 1.5e-2): inside the range, off by 1.6. P(below 4e-3) 0.65: hit. B1 pass (margin 5.9552e-4, bar 4e-4; min x_xi 0.699, bar 0.2), B2 pass (kernel margin 5.9552e-4, difference 2.12e-10). Valley plan 2431 steps in W7 to 1969 in the new start. HOLD passed (640 unknowns, all m_h and a_h; max change 1.316e-3). W9's walk start (copy two steps up, Delta extrapolated): 4.053e-2, so the build is 32 times lower. On t5's bars: below 4e-3, the walk should build its starts.
Where max|F| sits: block 22 (horizon), f1, row 151, 1.283e-3. Next: block 7 (valley, 1969 steps against 2431) 2.67e-4, then block 6 4.2e-5; every other block is below 1.1e-5 (segment 20, the last, block 21: 9.5e-7, steps 324 = 324). Full table D3.010625iv/h3010625ivq_blocks.md.
Against W9's converged state (iv_truth_b4.py; a state of the weak-direction family, so a bound on the distance to that one solution): built minus W9 by block of unknowns, with W7 (the copy) beside it: nodes 1.5e-6 to 5.4e-5 (copy 7e-4 to 8.5e-2: ratios 0.0002 to 0.0036), centre 5.5e-2 (copy 9.0), Delta 3.3e-12 (copy 9.8e-4), horizon 1.29e-3 (copy 1.47e-2, ratio 0.088). The horizon is the one block the cubic helps little.
hold_split_b4.py: the horizon block is m_h and a_h only. For m_h, built minus W9 is 1.291e-3 with 1.291e-3 at |k| >= 60 and 3.7e-7 below; the copy's high part is the same 1.291e-3 (the hold takes |k| >= 60 from Z1, so the built state's high part is the copy's), its low part 2.6e-3. a_h: 9.0e-6 high, 1.9e-8 low. So the whole 1.283e-3 of max|F| is the held high harmonics of m_h (F against the m_h error: 0.99).
hold_noise_b4.py (M 320, mm5's walk): those harmonics are smooth in D there: consecutive differences m_h 6.77e-4, 6.62e-4, 6.65e-4 per 3.125e-5, and 1.291e-3 over two spacings. The extrapolation to W9 in that part: copy 1.29e-3, secant 4.8e-4, parabola 1.8e-4, cubic 4.9e-5 (26 times below the hold's). The hold's docstring says the harmonics are noise-like in D and the parabola amplifies them; on this walk they are not. Estimate, not measured: a build with --hold_k 0 would leave state 0 near the valley block's 2.7e-4 (the horizon block near 5e-5).
At M 384 on our own states the docstring holds (hold_noise_m384_loo.out, 3.01475f predicted from 3.0150f, 3.0155, 3.0160, 3.0170): the high part of m_h differs by 3.5e-4, 3.8e-4, 3.3e-4, 2.1e-4 between neighbours at dD 2.5e-4, 5e-4, 5e-4, 1e-3 (no trend with dD), and the extrapolation error grows with the order: copy 3.5e-4, secant 5.1e-4, parabola 7.2e-4, cubic 9.2e-4. So the hold is right there, and wrong on mm5's M 320 walk (smooth). It does not explain 3.0145f's horizon block, 1.092e-3, since the copy's horizon block at 3.0145 is 2.1e-4 with the same held part: that excess is open.

## Secant (ii) result at D 3.0145 (unit i1153h22v, build 00:32:11 to 00:49:54, 17 min; read 00:50 by me)

State 0 max|F| 6.046e-3 (forecast 1.0e-3, range 0.5e-3 to 3e-3: missed, 6 times). B1 pass (5.8321e-4), B2 pass (diff 2.62e-10), valley plan 3168 steps (Z1's 2819). The secant's Delta0 2.13170942865 (the cubic's 2.13168600198). Weights 2, -1 from 3.01475f and 3.0150f.
Where it sits: block 6 (end of segment 5, x 0.0025 to 0.005), f0, row 205, 6.046e-3; then block 7 (valley) 3.6e-3, block 5 1.3e-3, block 8 1.2e-3, horizon (22) 3.6e-4, last segment (21) 9.5e-6. Plans differ only in segment 6 (block 7), so the max is in a segment whose plan is the same as Z1's (91 = 91). On t5's plan reading: against. On the bar for (i) and (ii): (ii) is not near 0.8e-3 to 1.3e-3, so the interpolation of higher order adds: copy 1.02e-1, secant 6.0e-3, cubic 1.09e-3 at the same Z1 and D (a factor 17 and 5.5 per order step, with the weights' norm 1, 2.2, 4.5 and the distance to Z1 fixed). Full table D3.0145w/h30145wq_blocks.md.

## Test (iv0): W9's start with --hold_k 0 (t5's hc 15 Dec, after the plan test and test (iv); unit i1153h22s, script run_h22_s3r_iv0.sh, 1 thread, nice 19)

Bars (t5, written first): below 6e-4 the walk builds with --hold_k 0 at M 320; above 1e-3 it keeps --hold_k 60; between, --hold_k 60 (the tested one).
Forecast (written 00:50 UTC 15 Dec, before any line of this build): state 0 max|F| 3e-4 (range 1.5e-4 to 1.5e-3). Basis: test (iv)'s blocks other than the horizon are unchanged by the hold (it only touches m_h and a_h), the largest of them is block 7 at 2.67e-4, and the unheld cubic's m_h error against W9 is 4.9e-5 high and 3.7e-7 low (hold_noise_m320.out), with F tracking the m_h error 0.99:1 in test (iv). P(below 6e-4) 0.80, P(6e-4 to 1e-3) 0.08, P(above 1e-3) 0.12 (the risk: F's response to the unheld harmonics is not the 0.99 of the held ones, since a shifted high part also enters the march from node 21). Block of max|F|: 7 (valley) P 0.70, 22 (horizon) P 0.20, other 0.10.

The exact commands (the build_ctl_b4.py wrapper in run_h22_s3p_iv.sh and run_h22_s3r_iv0.sh passes its arguments to march_rn.main() unchanged; it replaces nothing in the state (--ctl cubic) and only keeps the residual vector for the block table, so the plain command gives the same state; the wrapper was not run against a plain march_rn.py here). From hp/ of main fcf6368e, with R = the raw-data repository's I1153-mm5/frontier/h22 and RAW = the clone for the output and refs:
test (iv), --hold_k 60:
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 ~/Source/venv-1153/bin/python3 -I -u i1153/march_rn.py --build $RAW/I1153-dh610/nh/h22/D3.010625iv $R/W7/nh3106875h22w_D3.010687_M320.npz $R/W6/nh31071875h22w_D3.010719_M320.npz $R/W5/nh31075h22w_D3.010750_M320.npz 3.010625 --tag h3010625ivq --threads 1 --delta0 quad --hold_k 60 --z4 $R/W4/nh31078125h22w_D3.010781_M320.npz --refs ~/Source/choptuik-large-d-raw-push
test (iv0), --hold_k 0:
  the same with D3.010625iv0 for the output, --tag h3010625iv0q and --hold_k 0.
(positional: out z1 z2 z3 D, then z1..z4 = W7, W6, W5 and --z4 W4, the states in order of increasing D; --delta0 quad takes Delta0 from the parabola through z1..z3 (the cubic's own with --z4: see the HOLD line, "Delta0 bit for bit the plain parabola's"); --refs holds the series files series_at.py reads.)

### Test (iv0) result (build 00:50:40 to 00:53:42, 77 s of kernel; read 00:54 by me; D3.010625iv0)

State 0 max|F| 2.673e-4 at D 3.010625 (forecast 3e-4, range 1.5e-4 to 1.5e-3: hit, 11% low). With --hold_k 60 it was 1.283e-3: 4.8 times lower; against the walk's copy (4.053e-2) 152 times lower. B1 pass (5.9552e-4, min x_xi 0.699), B2 pass (difference 2.12e-10); the plan is the same 1969 steps (the hold does not touch the march of the valley's nodes). On t5's bars: below 6e-4, so the walk builds with --hold_k 0 at M 320. P(below 6e-4) 0.80: hit.
Where: block 7 (the valley, f1, row 280) 2.673e-4, as forecast (P 0.70); the horizon block (22) fell from 1.283e-3 to 9.575e-7, block 6 4.2e-5, the rest as in (iv) (every block but 22 is the same number as (iv)'s). hold_split: built minus W9 in m_h 4.95e-5 (4.95e-5 at |k| >= 60, 3.7e-7 below), a_h 4.0e-7. The horizon block's residual (9.6e-7) is 50 times smaller than the m_h error (4.95e-5): F does not track the unheld error 1:1 (my forecast assumed the 0.99 of the held case). Same as (iv): the other unknowns by block, built minus W9, are node 6 3.2e-5 and below, centre 5.5e-2, Delta 3.3e-12; the valley block's 2.67e-4 is 8 times node 6's error.
Caveat for the rule: at M 320 on mm5's walk the held harmonics are smooth in D. At M 384 on our states (hold_noise_m384_loo.out) they are not, and the unheld cubic is worse than the copy there (9.2e-4 against 3.5e-4), so the choice of --hold_k follows the states' smoothness in those harmonics, which hold_noise_b4.py measures from the converged states before a build. Not tested here: what a call from this start does (the walk's W9 went 4.05e-2, 2.4e-4, 1e-6, 0 in calls 0 to 3).

## Control (iii) result: Z1 whole with its own Delta at D 3.0145 (unit i1153h22v, build ended 00:53:50, 156 s of kernel; D3.0145x; read 00:54)

State 0 max|F| 1.072e-1 (forecast above 3e-3 at P 0.7: hit). Block 7 (valley, f2, row 110) 1.072e-1, block 8 5.1e-2, block 6 2.9e-2, block 9 2.1e-2, horizon 1.4e-4; plan 2965 steps in the valley (Z1 2819; (i) 3047). Against (i) (Z1 with the cubic's Delta0, 1.019e-1): Delta's 3.5e-3 offset adds 5% to the max. The copy's error is the D-dependence of the unknowns (first order in d), not Delta. The four builds from the same Z1 (3.01475f, d 0.25e-3) and D 3.0145:
| build | state 0 max\|F\| | block of the max | valley steps |
|---|---|---|---|
| copy, own Delta (iii) | 1.072e-1 | 7 | 2965 |
| copy, cubic's Delta (i) | 1.019e-1 | 7 | 3047 |
| secant (ii) | 6.046e-3 | 6 | 3168 |
| cubic, 3.0145f | 1.092e-3 | 22 (5, 6 at 1.06e-3) | 3295 |
Each order cuts the max by 17 and 5.5. The max sits in the valley's block in the copies, in the block before it in the secant (segment 5, whose plan is Z1's), and in the horizon and segment 4 and 5 in the cubic. Reading, not tested: the error is the unknowns' smooth D-dependence (a Taylor series in d with the valley amplifying it), which each order removes one term of. The plan plays no part (plan test: 4e-17).

## D 3.0145f call 2 of 6 (ended 00:54:27, 4121 s after 23:44:25, t_call 4120.7; read 00:55)

lam 1, |F| 3.988e-4 -> 4.299e-7 (cut 928), Delta 2.1316860002269396 (dDelta +1.1148e-6 from call 1; from state 0 -1.75e-9), 13 directions removed (sigma 5.3e-11, 1.4e-12, 1.4e-12, 1.9e-14, 1.9e-14, 1.1e-16, 1.0e-16, 2.1e-17, 4.6e-18, 3.0e-18, 7.1e-19, 5.4e-19, 7.3e-20), 11 kept with Delta content (3.2e-9 down to 6.3e-11 and four more with the 1e150 sentinel: pairs from the solve), max|dz| 1.114e+2 (dz_full) -> 1.348e-1, 3295 tilted steps, margin 5.835e-4, end rel 7.5e-9, RSS 3240 MB.
Stop rule: lam 1 (a full step), dz_full 111.4: not a stop (the rule wants lam <= 1/8). h22_stop_rule.py --real prints "call 2: lam 1.0 dz_full 111.4 dz 0.1348 -> go on". The watcher i1153h22stop7 stays.
M 320 row: the 21-node row 2.1316864635191638; M 384 - M 320 = -4.63e-7 (bar 5e-6), at |F| 4.3e-7, not yet converged (provisional).
Scoring against the 23:45 forecast:
| quantity | forecast | result | |
|---|---|---|---|
| lam | 1 at P 0.50 | 1 | hit |
| \|F\| after | 1.5e-4 (2e-5 to 3.5e-4) | 4.30e-7 | MISS, 47 below the range's low end |
| cut over 10 | P 0.25 | 928 | hit (the unlikely side) |
| removed / kept | 10 (7-16) / 14 (8-17) | 13 / 11 | hit, hit |
| max\|dz\| full -> after | 15 (1-200) -> 0.8 (0.05-5) | 111 -> 0.135 | in range, centre missed 7 and 6 times |
| Delta change | -3e-7 (|change| 1e-8 to 2e-6) | +1.115e-6 | magnitude in range, sign wrong |
| call end | 00:45 (00:43-00:48) | 00:54:27 | MISS: 4121 s against call 1's 3629 (my side jobs shared the machine) |
The Newton step with 13 directions removed worked at |dz| 0.135: the cut came after the quadratic regime started (call 1's cut 2.7 at dz 2.14, call 2's 928 at dz 0.135). The old 3.0150 point (junk 16) went 8.8e-7 -> 2.2e-10 -> 3.2e-11, linear from call 2 on.

Call 3 forecast (written 00:55, before any line of it; call 3 started 00:54:27, no side job running except what t5 orders): ends 01:56 +-0:08 (3600-3700 s alone, call 1 was 3629 s); lam 1 at P 0.85; |F| after 1e-10 (1e-11 to 1e-8), below 1e-9 P 0.65, below 1e-12 P 0.03; removed 13 (11-16); dz_full 100 (20-300) -> 0.05 (0.002-0.3); |dDelta| 1e-9 (1e-12 to 1e-7); the stop rule fires P 0.05; the run ends by call 6 with |F| below 1e-11 P 0.5.

## wip branch and the second job (01:35 UTC 15 Dec)

wip/i1153-dh610-nh pushed to 6a55d147 (fcf6368e + node_half.py --side horizon, fblocks.py and nleq.py, the four pilot copies; all byte copies of main, see t5's hc reply). t5's rule for the pilot beside the #1274 gamma job (W3, rii.py, venv-1284, started 01:28, nice 10, 10 threads): renice the gamma job to 15 if call 3 or 4 of 3.0145f runs more than 10% over my forecast. Call 3's forecast was 01:56 +-0:08 from a start at 00:54:27 (61.5 min); 10% over is a call end after 02:03. Call 4's forecast is written at call 3's end. Load average read 20.6 at 01:35 on 20 threads.

Renice (02:03:15 UTC): call 3 of 3.0145f still running at 02:03:05 (forecast 01:56, +10% = 02:03), so all 49 threads of the #1274 rii.py python (pid 2755000) went from nice 10 to 15 (t5's rule). The first renice call also hit the /usr/bin/time wrapper (pid 2754998, 0 to 15) and its timeout (2754999, 10 to 15), which use no CPU. Pilot threads stay at 10.

Call 3 timing note (02:13 UTC): call 3 was still running at 02:13:06, 78.6 min after its 00:54:27 start. Its forecast end 01:56 (61.5 min) took call 1's 3629 s as the basis; call 2 took t_call 4121 s alone (68.7 min), so the basis was 12% low before the second job started. The renice at 02:03 followed t5's rule on the forecast as written. New waiter bxes1rms9 (60-min cap from 02:13).

## D 3.0145f call 3 result, scoring and call 4 forecast (read 03:00 UTC 15 Dec; jsonl and log)

Call 3 ended 02:58:53 (started 00:54:27), t_call 7208.6 s; the second job (#1274, rii.py W3, 10 threads) ran beside it from 01:28. Call 2's t_call was 4120.7 s alone, so the call took 1.75 times as long. The renice of the gamma job to 15 at 02:03 did not help: 20 runnable threads on 20 logical CPUs leave no run queue for nice to order, and the gamma threads sit on the SMT siblings of the pilot's physical cores (psr 1 3 5 7 10 12 14 16 17 18 of 20; CPU 0-15 are 8 P cores with two threads each, 16-19 four E cores).

| quantity | forecast (written 00:55) | actual | verdict |
|---|---|---|---|
| call end | 01:56 +-0:08 | 02:58:53 | MISS, +63 min: 61.5 min taken from call 1's 3629 s (call 2 alone 4121 s) and the second job; contention alone about +50% of 4121 s |
| lam | 1 at P 0.85 | 1.0 | hit |
| \|F\| after | 1e-10 (1e-11 to 1e-8) | 1.775e-8 | MISS above the range; cut 24.2 times (call 1 2.7, call 2 928) |
| \|F\| below 1e-9 (P 0.65), below 1e-12 (P 0.03) | | no, no | MISS, P 0.65 call |
| directions removed | 13 (11 to 16) | 14 | hit |
| dz_full | 100 (20 to 300) | 244.9 | in range, top end (45.0, 111.4, 244.9: doubles per call) |
| dz after removal | 0.05 (0.002 to 0.3) | 0.03797 | hit |
| \|dDelta\| | 1e-9 (1e-12 to 1e-7) | 9.925e-10 (Delta 2.1316859992344348, lo +1.61e-16) | hit |
| stop rule fires | P 0.05 | no (lam 1, go on) | hit |

Check against the M 320 bar: Delta(M 384, state 3) - Delta(M 320) = 2.1316859992344348 - 2.1316864635191638 = -4.643e-7, 0.093 of the bar 5e-6 (call 2: 2.1316860002269395, -4.633e-7).
Stop rule: h22_stop_rule.py --real lists calls 1 to 3 as go on.

Call 4 forecast (started 02:58:53; written at call 3's end, before call 4's state line):
| quantity | forecast | range |
|---|---|---|
| call end, with the gamma job as now | 04:59 (t_call 7200 s) | 04:35 to 05:25 |
| call end, with the gamma job stopped or off the pilot's cores | 04:15 (t_call 4500 s) | 04:05 to 04:30 |
| lam | 1 at P 0.8 | |
| \|F\| after | 1e-9 (cut 18 times) | 1e-10 to 1e-8; below 1e-9 at P 0.5, below 1e-10 at P 0.12 |
| directions removed | 14 | 12 to 17 |
| dz_full | 400 | 80 to 1500 (doubles per call) |
| dz after removal | 0.02 | 0.002 to 0.1 |
| \|dDelta\| | 3e-10 | 1e-12 to 1e-8 |
| stop rule fires | P 0.12 | lam at most 1/8 with dz_full above 10 |
| M 384 minus M 320 Delta within 5e-6 | P 0.97 | |
| run ends by call 6 with \|F\| below 1e-11 | P 0.3 | was 0.5 |

t5's decision (03:01 UTC): option (c), leave both running (together 1.14x one job's throughput, neither result waits on the other's time). The stop rule stays armed (unit i1153h22stop7). Report call 4 and the gamma job's Newton line 1 when they print. The gamma job stays at nice 15 (no effect). Call 4 forecast above stands: ends 04:59 (04:35 to 05:25).

Call 4 status (05:34 UTC): still running at 156 min (started 02:58:53). Forecast end 04:59 (04:35 to 05:25) MISSED so far. Process alive: 949% CPU, RSS 2.4 GB, the pilot prints between calls only. Revised end before 06:15 at P 0.8.

## D 3.0145f call 4 result, scoring and call 5 forecast (read 06:36 UTC 15 Dec; jsonl and log)

Call 4 ended 06:35:47 (started 02:58:53), t_call 12,793 s (call 2 alone 4,121 s; call 3 7,209 s). State 4: |F| 3.685e-11 (1.775e-8 before, cut 481 times), Delta 2.1316859992412267 (lo -1.39e-16), lam 1.0, dz_full 95.33, dz 1.218e-3, 15 directions removed (the first listed sigma is 1.0e+150; not interpreted here), dDelta +6.792e-12. Stop rule: go on. M384 - M320 Delta = -4.6428e-7, 0.093 of the 5e-6 bar.

| quantity | forecast (written 02:59) | actual | verdict |
|---|---|---|---|
| call end | 04:59 (04:35 to 05:25); sharing as now | 06:35:47 | MISS, +96 min: the call took 12,793 s, 1.77 times call 3's and 3.1 times call 2's alone; I took call 3's 7,200 s as the sharing cost, but call 3 had 34 min of its 120 alone |
| lam | 1 at P 0.8 | 1.0 | hit |
| \|F\| after | 1e-9 (1e-10 to 1e-8) | 3.685e-11 | MISS below the range (better); cut 481 times against my 18 |
| directions removed | 14 (12 to 17) | 15 | hit |
| dz_full | 400 (80 to 1500) | 95.33 | in range, bottom (45, 111, 245, 95: no longer doubling) |
| dz after removal | 0.02 (0.002 to 0.1) | 1.218e-3 | MISS below the range |
| \|dDelta\| | 3e-10 (1e-12 to 1e-8) | 6.792e-12 | in range |
| stop rule fires | P 0.12 (0.3 at 06:15 when the call ran long) | no | hit; the long call was not a backtracking |
| M384 - M320 Delta within 5e-6 | P 0.97 | -4.64e-7 | hit |

Speeds: the pilot's call 4 ran at 4,121 / 12,793 = 0.32 of call 2's alone-time (if its work equals call 2's; the work per call has grown 14% from call 1 to 2, so 0.35 to 0.40 if it grew a little more); during call 3 the 86 min after 01:28 ran at about 0.41. The gamma job's step 2 took 9,651 s against dh370's 7,869 s solo. The gamma job's solo speed on this machine is not measured, so the sum of the two speeds is 1.0 to 1.27 (not the 1.14 of the first estimate; the split is lopsided toward the gamma job).

Call 5 forecast (started 06:35:47, before its state line):
| quantity | forecast | range |
|---|---|---|
| call end, sharing with the gamma job's factor | 10:10 (t_call 13,000 s) | 08:30 to 11:30 |
| call end, gamma job stopped | 07:55 (t_call 4,500 s) | 07:40 to 08:20 |
| lam | 1 at P 0.8 | |
| \|F\| after | 3e-12 | 3e-13 to 1e-10; at most 1e-11 at P 0.7; below the tol 1e-12 (the run ends) at P 0.3 |
| directions removed | 15 | 12 to 18 |
| dz_full | 60 | 10 to 400 |
| dz after removal | 2e-4 | 3e-5 to 5e-3 |
| \|dDelta\| | 1e-12 | 1e-14 to 1e-10 |
| stop rule fires | P 0.08 | |
| M384 - M320 Delta within 5e-6 | P 0.98 | |
| run ends by call 6 with \|F\| below 1e-11 | P 0.8 | was 0.3 |

## 15 Dec 06:39 UTC: (c) changed to (a) by t5 (hc m360); the pilot's own timeout

t5 ordered the gamma job paused while the pilot runs. Done 06:38:59 UTC: SIGSTOP of rii.py pid 2755000 only (one process, 49 threads, no worker processes, all 49 threads in state T; the timeout and time wrappers run on). Resume: unit resume-h22-1274-dh610 waits for the pilot's python (pid 2724561) to exit, for any reason, and sends SIGCONT at once, then checks thread states and CPU (stamps.log of the gamma folder).

Gamma job's caps checked first: `timeout 48h` on rii.py (pid started 01:31:20, so it ends 01:31 on 17 Dec); the gate unit has ended itself; the chain and stamps units have no limit; rii.py's time.time() calls only log. Room: more than 24 h after the latest end in the forecast (22:00 on 15 Dec), so a pause of 2.5 h is safe.

THE PILOT'S CAP: the pilot runs under `timeout 36000` (run_h22e7.sh), started 22:42:06 on 14 Dec, so it is killed at 08:42:06 UTC 15 Dec. Under (c) call 5 (forecast end 10:10) would have been killed with no state 5. With the pause, call 5 ends about 07:55 (07:40 to 08:20), inside the cap. Call 6 cannot end inside it (07:55 plus 75 to 82 min is 09:10 to 09:17), so the cap kills a call 6 in progress at 08:42, and the last state stands at state 5. If |F| after call 5 is not below tol 1e-12, call 6 needs a restart from the state-5 checkpoint under a longer cap: t5 to say.

## 15 Dec 06:42 UTC: t5's m361, no call 6 and no restart

At call 5's end: |F| < 1e-12 ends the run itself. Otherwise SIGTERM to the pilot python (pid 2724561) once state 5 and its log lines are on disk, so call 6 does not start only for the 08:42 cap to kill it; the resume unit then sends the gamma job its SIGCONT. Gate for using state 5: |dDelta| of call 5 at most 4.6e-9 (1% of the M change -4.64e-7); a larger one stops nothing and is reported (a restart is then needed).

Done by unit term-h22-d30145f (term_after_call.py, this folder): waits for state 5 in the jsonl, then up to 180 s for the log line "Newton call 6 of at most 6" (it is printed after the checkpoint save, so its presence means the checkpoint is written); if the pilot ended itself (tol, floor, a stop rule) it does nothing; otherwise it checks that the checkpoint's meta holds it 5 and Fs[-1] equal to the jsonl's |F|, computes dDelta from the Delta_str of states 4 and 5, and sends SIGTERM only if |dDelta| <= 4.6e-9. Controls, run before it started: `--selftest` ok; `--mutate nogate` and `--mutate nockpt` exit 1 (the planted dDelta -1e-8 and the stale checkpoint are then wrongly allowed); dry runs on the real state 4 (would send SIGTERM; dDelta +6.792e-12), with `--gate 1e-13` (no kill, exit 2) and on state 3 with the state-4 checkpoint (no kill, exit 2). Their lines at 06:41 UTC are in run.out ("term watcher:", dry): they are tests. A SIGTERM'd pilot leaves no result json and no final npz: state 5 is the checkpoint `cj30145fh22_D3.0145_M384_ckpt.npz`, and run_h22_s3i_from475f.sh logs "pilot end rc 143" and "no result json" (exit 7) and starts nothing else.

## D 3.0145f call 5 result and scoring (read 07:42 UTC 15 Dec; jsonl, log, run.out)

Call 5 ended 07:40:44 (started 06:35:47; the gamma job was paused from 06:38:59, so all but 3 min ran alone), t_call 3,780 s. State 5: |F| 2.446e-11 (3.685e-11 before, cut 1.51), Delta 2.1316859992379938523 (lo +1.18e-16), dDelta -3.2327e-12, lam 0.125, dz_full 157.5, dz 0.01212 after 13 directions removed. M384 - M320 Delta = -4.6428117e-7 (M 320 Delta 2.1316864635191638), 0.0929 of the 5e-6 bar; |dDelta| of call 5 is 0.0007 of the gate 4.6e-9. |F| per state: 1.092e-3, 3.988e-4, 4.299e-7, 1.775e-8, 3.685e-11, 2.446e-11. Delta per state: 2.13168600198, 2.13168488541, 2.13168600023, 2.13168599923, 2.13168599924, 2.13168599924 (the last four agree to 1e-11).

The run did not reach tol 1e-12, so the pilot went on to log "Newton call 6 of at most 6" (07:40:44). term-h22-d30145f then checked the checkpoint (it 5, Fs[-1] = the jsonl |F|), found |dDelta| 3.233e-12 <= 4.6e-9, and sent SIGTERM at 07:40:45; the pilot ended (rc 143), run_h22_s3i_from475f.sh logged "pilot end rc 143" and "no result json", nothing else started. The stop rule read state 5 at 07:40:49 and fired (lam 0.125 <= 1/8, dz_full 157.5 > 10): its `systemctl stop` hit a unit already ending. The resume unit sent the gamma job SIGCONT at 07:40:45, after a pause of 1 h 01 min 46 s; at 07:40:55 its threads were 10 R and 39 S (none in T) and its CPU was 9.9 cores. State 5 is `D3.0145f/cj30145fh22_D3.0145_M384_ckpt.npz` (it 5, checked after the run) and the jsonl row it 5; there is no result json and no final npz.

| quantity | forecast (06:35) | actual | verdict |
|---|---|---|---|
| call end | 07:55 alone (07:40 to 08:20) | 07:40:44 | hit, at the low edge; t_call 3,780 s against my 4,500 s: call 5's work was 0.92 of call 2's, not more |
| lam | 1 at P 0.8 | 0.125 | MISS (the 0.2 case) |
| \|F\| after | 3e-12 (3e-13 to 1e-10) | 2.446e-11 | in range, 8 times above the forecast; cut 1.51 against my 12; tol 1e-12 not reached (P 0.3 was for it) |
| directions removed | 15 (12 to 18) | 13 | hit |
| dz_full | 60 (10 to 400) | 157.5 | in range |
| dz after removal | 2e-4 (3e-5 to 5e-3) | 0.01212 | MISS above, by 2.4 times the top (call 4: 1.2e-3) |
| \|dDelta\| | 1e-12 (1e-14 to 1e-10) | 3.233e-12 | in range |
| stop rule fires | P 0.08 | fired | MISS (the 0.08 case) |
| M384 - M320 Delta within 5e-6 | P 0.98 | -4.64e-7, 0.093 of the bar | hit |
| run ends by call 6 with \|F\| below 1e-11 | P 0.8 | call 6 cancelled by t5's m361; state 5 is 2.45e-11 | not scored |

Reading: call 4 cut |F| 481 times; call 5 with the same kind of step (13 to 15 directions removed) cut it 1.5 times at lam 1/8, with the step after removal 10 times larger than call 4's. Delta has not moved by more than 7e-12 in the last two calls, 3 orders below the M change and 3 below the gate, so the M change does not depend on the floor.

## D 3.01425f forecast (07:49 UTC 15 Dec, before the build; t5's m366 step 2)

Recipe of run_h22_s3i_from475f.sh shifted down one point: 22 nodes, M 384, start built by march_rn.py --build from Z1 `D3.0145f/cj30145fh22_D3.0145_M384_state5.npz` (|F| 2.446e-11), Z2 `D3.01475f/cj301475fh22_D3.014750_M384_fail.npz`, Z3 `D3.0150/cj30150h22_D3.0150_M384_fail.npz`, Z4 `conv/cj30155h22c_D3.0155_M384.npz`; pilot flags `--junk 24 --junk_edge 8 --junk_sigma_floor 1e-12 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10`, 10 threads, beside the gamma job (no pause). Sign and zero controls first, each must exit 1. Stop rule unchanged (call >= 2, lam <= 1/8, dz_full > 10). term_after_call.py ends the pilot after state 5 if call 6 starts with |dDelta| <= 4.6e-9. The cap is 100000 s: the old 36000 s would end the pilot in call 3 or 4 at the shared speed.

Earlier points, same recipe: state 0 |F| 2.23e-8 (3.0150), 1.68e-6 (3.01475f), 1.092e-3 (3.0145f); calls to the floor 1, 4, 4 to 5; floors 2.5e-11 to 2.8e-11. Alone a call takes 3,630 to 4,120 s; beside gamma 7,209 s (call 3, partly) and 12,793 s (call 4), speed 0.32 to 0.41 of alone.

| quantity | forecast | range |
|---|---|---|
| build | about 3 min | 2 to 8 min; pilot starts about 08:15 (08:10 to 08:50) |
| state 0 \|F\| | 3e-3 | 3e-4 to 3e-2; P 0.25 that it is not below start_max 1e-2 (the pilot then makes no call, reason start, and I report) |
| march_rn.py takes the state-5 checkpoint as input | P 0.9 | a refusal is reported at once with its message |
| calls to \|F\| below 5e-11 | 5 | 4 to 6 |
| \|F\| floor | 3e-11 | 2e-11 to 6e-11; tol 1e-12 reached P 0.03 |
| stop rule fires | P 0.3 | 3.0145f fired it once, at call 5 |
| call ends (UTC) | 1: 11:15, 2: 14:15, 3: 17:15, 4: 20:20, 5: 21:25 | gamma's factor ends about 19:20 at the shared speed (14:35 alone); the pilot is alone after gamma ends about 20:00 |
| end of the pilot | 21:30 (SIGTERM by the watcher after state 5 if call 6 starts) | 19:00 to 03:00 on 16 Dec |
| M 320 reference at 3.01425 | 2.1281839603 (quartic fit of M 320 rows at 3.0130, 3.0135, 3.0140, 3.0145, 3.0150) | cubic fits differ by +3.0e-9 and -5.0e-9 |
| M384 - M320 change | -5.0e-7 | -4.5e-7 to -5.6e-7 (3.0155 -3.447e-7, 3.0150 -4.277e-7, 3.0145 -4.643e-7); 0.10 of the 5e-6 bar; P 0.98 within the bar |
| M 384 Delta | 2.12818346 | 2.1281834 to 2.1281835 |

There is no M 320 row at D 3.01425, so the change is against the fit, with its 5e-9 (1% of the change) from the choice of degree. Calls beyond the shared speed's range, or a start_max stop, are not scored as a miss of the physics.

## D 3.01425f result of the build and the start check (read 08:03 UTC 15 Dec; run.out, D3.01425f/*.log, blockF_3.01425.md)

Unit i1153h22k from 07:49:51: controls sign (07:51:31) and zero (07:52:36) both rc 1; the build accepted the state-5 checkpoint as Z1 (no refusal), rc 0 at 07:59:00 (383 s for the real build, beside gamma); blockF 08:00:19; the pilot started 08:00:19 and ended 08:02:45 with reason `start`: state 0 |F| 1.784e-02 (3327 tilted steps, plan 3295 at Z1, margin 5.862e-04 against the bar 3.5e-04, Delta0 2.1281835443461961, parabola of the three states) is not below `--start_max` 1e-2, so no Newton call. The three watcher units ended by themselves (nothing to stop). The cap 100000 s was not reached.

| quantity | forecast (07:49) | actual | verdict |
|---|---|---|---|
| march_rn.py takes the state-5 checkpoint | P 0.9 | taken, B1 and B2 pass | hit |
| build time | about 3 min (2 to 8) | 383 s (6.4 min) | in range, at the upper half |
| pilot starts | about 08:15 (08:10 to 08:50) | 08:00:19 | MISS, 10 min early |
| state 0 \|F\| | 3e-3 (3e-4 to 3e-2) | 1.784e-2 | in range, 6 times above the point; the not-below-start_max case (P 0.25) happened |
| calls, floor, stop rule, call ends, M change | | not reached | not scored |

State 0's residual by block: block 6 holds 0.890 of |F|_2^2 (max 1.784e-02), block 5 0.076 (3.25e-03), block 22 0.019 (1.715e-03). At 3.0145f the build's |F|_2^2 was spread over blocks 22 (0.312), 6 (0.313) and 5 (0.251) at max 1.09e-03. The start is 16 times higher than 3.0145f's. No flag was changed: the order's `--start_max 1e-2` stands until t5 answers. Next D is not mine to choose.

## D 3.01425f second start, forecast (08:05 UTC 15 Dec, before the start; t5's m367, option (a))

t5's order: same recipe and folder D3.01425f, the existing build `h301425fqs_D3.014250_M384.npz` (no rebuild), `--start_max 5e-2 --it_max 8`, stop rule and cap 100000 s unchanged (`SMAX=5e-2 ITMAX=8`). The end gate replaces the state-5 unit: after each state k >= 5 with |F| < 1e-9 and |dDelta| <= 4.6e-9, SIGTERM the pilot once call k+1 starts, copy the checkpoint to `*_state<k>.npz`, write `stopped.json`. A stop-rule end, or a call 2 that cuts |F| by less than 3, stops the run and is reported (the next try is D 3.014375).

Inputs: state 0 |F| 1.784e-2, 16 times 3.0145f's. 3.0145f's calls 1 to 4 were all lam 1, cuts 2.7, 930, 24, 480, then floor 2.4e-11 at state 5 (call 5 lam 1/8); 3.01475f's cuts 5.5, 13.6, 11.7, 66 (lam 1 to call 4). Alone a call is 3.2 to 4.1 ks; beside gamma 7.2 to 12.8 ks (speed 0.32 to 0.41). The gamma factor ends about 14:35 alone, about 19:30 beside the pilot.

| quantity | forecast | range |
|---|---|---|
| start | about 08:20, after the gate checks | |
| calls to \|F\| below 1e-9 | 4 | 3 to 6; P 0.85 by call 8 |
| call 1 cut / call 2 cut | 5 / 100 | call 1 2 to 30; call 2 below 3 (t5's stop): P 0.07 |
| \|F\| floor | 3e-11 | 2e-11 to 6e-11; tol 1e-12 reached P 0.03 |
| state the end gate picks | 5: P 0.6; 6: 0.15; 7: 0.05; none by 7: 0.2 | none: the pilot ends itself by it_max 8, floor rule or stop rule |
| stop rule ends it before the floor | P 0.2 | needs lam <= 1/8 at a call 2 to 4 with dz_full > 10 (all of 3.0145f's were above 10); at a state >= 5 P 0.3 more (3.0145f's call 5) |
| call ends (UTC) | 1: 11:25, 2: 14:30, 3: 17:35, 4: 20:05, 5: 21:10 | calls 1 to 3 shared at 3.0 h each; gamma ends about 20:00 |
| end (gate SIGTERM after call 6 starts) | 21:10 | 19:30 to 03:00 on 16 Dec; cap 100000 s ends the pilot at 12:10 on 16 Dec |
| M384 - M320 change | -4.9e-7 | -4.5e-7 to -5.6e-7; 0.10 of the 5e-6 bar; P 0.98 within |
| M 384 Delta | 2.1281835 | M 320 reference 2.1281839603 (quartic fit, +-5e-9) |

Started 08:07:01 (unit i1153h22k with `SMAX=5e-2 ITMAX=8`, the existing build; the refused start's files are in `D3.01425f/start_refused`); pilot start 08:08:03, state 0 read 08:11:02 (|F| 1.78e-02, 150 s), call 1 began 08:11:02. Units: `i1153h22stop8` (stop rule, call >= 2, lam <= 1/8, dz_full > 10) and `term-h22-d301425f` (`end_gate.py`, pilot pid 2821597, the python and not the timeout wrapper).

End gate checks before the start (08:06 UTC): `end_gate.py --replay` on the 3.0145f jsonl picks state 5 (|F| 2.446e-11, dDelta -3.233e-12; state 4 does not count, k < 5). Controls: gate 1e-13 picks no state; |F| bar 1e-13 picks no state. On the 3.01475f jsonl it picks state 5 (dDelta +6.7e-13). Selftest 8 cases pass; each mutation (no |F| bar, no gate, from 1, no call 2 check, call 2 bar halved) exits 1. Live path on a fake pilot with the real state-5 checkpoint: waits for the pilot python only, sees the log line of call 6, checks the checkpoint is state 5, copies it, SIGTERMs, the copy equals the checkpoint after the end, `stopped.json` has exactly D "3.01425", M 384, reason "sigterm", junk_sigma_floor 1e-12, states = the jsonl's name. Call 2 check on a planted jsonl (cut 2) stopped a test unit (rc 3). The gate leaves a pilot that ends by itself alone.

## D 3.01425f call 1 result and scoring (read 12:01 UTC 15 Dec; jsonl, log)

Call 1 ended 12:00:43 (started 08:11:02), t_call 13,428 s. State 1: |F| 1.784e-02 -> 1.44e-02 (cut 1.24), lam 0.25, dz_full 332.7, dz 12.43 after 11 directions removed (sigma 8.3e-13 down to 9.1e-16), Delta 2.12818352570344 (dDelta -1.864e-08), t_call 13,428 s. The run did not stop: the stop rule starts at call 2 and the call 2 check needs state 2. Call 2 began 12:00:43.

| quantity | forecast (08:05) | actual | verdict |
|---|---|---|---|
| call 1 end | 11:25 | 12:00:43 | MISS, 36 min late; t_call 13,428 s against my 10,900 s (the shared range was 10,500 to 12,800 s) |
| call 1 cut | 5 (2 to 30) | 1.24 | MISS below the range |
| lam | not forecast | 0.25 | 3.0145f's calls 1 to 4 were lam 1; 3.01475f's too |
| dz_full / dz | not forecast | 332.7 / 12.43 | 3.0145f call 1: 45.0 / not logged here |

Reading: from a start 16 times higher than 3.0145f's, call 1 took a quarter step and cut |F| 1.24 times; 3.0145f's first call cut 2.7 at lam 1. Delta moved by -1.9e-8, 0.04 of the M change. Call 2 forecast (before it ends): cut by at least 3 P 0.45 (the end gate stops the unit if it is below 3); |F| after 5e-3 (1e-4 to 1.5e-2); lam 0.25 to 1; ends 15:45 (14:50 to 16:30, shared at 13,400 s a call). If call 2 passes, calls to |F| < 1e-9 move from 4 to 6 (4 to 8; P 0.5 by call 8), and the end moves to about 01:00 on 16 Dec (22:00 to 12:00; the cap 100000 s ends the pilot at 11:55 on 16 Dec).

## D 3.01425f call 2 result, the gate's stop and scoring (read 15:12 UTC 15 Dec; jsonl, log, run.out)

Call 2 ended 15:11:10 (started 12:00:43), t_call 10,955 s. State 2: max|F| 1.442e-02 -> 1.804e-02 (a cut of 0.799), lam 0.5, dz_full 15.56 (call 1: 332.7), dz 6.677 after 11 directions removed, Delta 2.1281822094707 (dDelta -1.316e-06; M change forecast -4.9e-7, so Delta moved 2.7 times the whole change and is not read as a result). The line search accepts on the 2-norm (`rnorm`, Armijo 1e-4), the jsonl's F is the max norm: the 2-norm fell while the max norm rose. The end gate's call 2 check (cut under 3) stopped unit i1153h22k at 15:11:11, 1 s after state 2; the stop rule had read 2 records and did not fire. Call 3 had begun at 15:11:10 and was killed with the unit. The checkpoint holds state 2 (ckpt_state check True; state 1 was overwritten). No end-gate pick, no stopped.json.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| call 2 end | 15:45 (14:50 to 16:30) | 15:11:10 | in range |
| call 2 cut >= 3 | P 0.45 | 0.799 | no (the 0.55 side) |
| |F| after call 2 | 5e-3 (1e-4 to 1.5e-2) | 1.804e-2 | MISS above the range |
| lam | 0.25 to 1 | 0.5 | in range |
| stop rule ends it before the floor | P 0.2 | not fired | |
| calls to |F| < 1e-9 | 4 (3 to 6) | not reached; 2 calls made, |F| 1.78e-2 -> 1.80e-2 | MISS |
| M 384 Delta | 2.1281835 | none | no result |

Per call, D 3.01425f against its neighbours:

| run | state 0 max|F| | call 1 cut, lam | call 2 cut, lam |
|---|---|---|---|
| 3.01475f | 1.68e-6 | 5.5, 1 | 13.6, 1 |
| 3.0145f | 1.09e-3 | 2.7, 1 | 930, 1 |
| 3.01425f | 1.78e-2 | 1.24, 0.25 | 0.80, 0.5 |

Reading: the start was 16 times 3.0145f's and the two calls cut it by 1.24 and then raised the max norm. dz_full fell from 332.7 to 15.6 and lam rose from 0.25 to 0.5, which a Newton run entering its quadratic basin does, but two calls (8 to 9.5 h of the machine's time at the shared speed) did not get there. t5's order: stop and report; the next try is D 3.014375 (option c), which is t5's to order. Raw: this folder; the call 3 start was killed at 15:11:11, nothing of call 3 was written.

## 15 Dec 15:16 UTC: t5's m375 (sent 15:15 UTC)

No D 3.014375: the M 384 ladder stops at D 3.0145 (the M change is read at 3.015, 3.01475 and 3.0145). The ladder's threads go to a second gamma reading, #1274, `I1274-dh610/d3105_m320_h22/`, beside pid 2755000.
