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
