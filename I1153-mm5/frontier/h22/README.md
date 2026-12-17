# h22: the 21-node horizon series at u0 = 0.025 is read at its radius below D 3.011; a 22nd node at x 0.9875 (u0/2), null test at D 3.016 and the frontier point D 3.01090625

Machine mm5 (macmini-m5-pro, 8 threads; the gamma job `I1274-mm5/d31090625_m320/` runs on the other 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order: t5, hc 02:02 UTC on 2026-12-14. Written 2026-12-14 02:04 UTC, before any run.
Code: main dd3c394be (`hp/i1153/node_half.py --side horizon`), worktree `choptuik-1153o` (detached at dd3c394be; `choptuik-1153m` stays at 449a5924 for the gamma job, `choptuik-1153n` at de219a7c4). The armijo path of pilot.py is unchanged since 449a5924 (diff read: only nleq additions). venv-1274 kernel. Launchers: `i1274-scratch/nho.sh` (node_half) and `pjo.sh` (pilot).
Why (t5): the horizon series (ks 250, summed at u0 = 0.025) is read at about its radius of convergence below D 3.011 (root-test R 0.0302 at 3.016, 0.0272 at 3.013, 0.0260 at 3.0115, 0.0256 at 3.011 and 3.01090625), and its last term at u0 goes 2.5e-19, 5.8e-10, 4.9e-5, 2.1e-3, 1.3e-2. fblocks put q's failing residual in the horizon block (`../fblocks/qstop.out`).

Runs, 8 threads, in this order (`chain.sh`):
1. C, the null test at D 3.016. `node_half.py` on `raw I1153-dh610/nh/nh_D3.0160_M320.npz` (sha256 281ca6878857ca5d338b974398e5ef269e1b7cfc6e3b9355b32764b6fe3afa80) to `C/start_D3.016.npz`, `--side horizon --threads 8`; then `pilot.py C/start_D3.016.npz C/ --tag nh3160h22 --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 6`, no --D, no --Delta0.
   Pass: converged with |Delta22 - Delta21| <= 1e-14, Delta21 = the 21-node row's Delta_str 2.1522138118427589401711647786727944500936712308618. Otherwise stop and report.
2. F, the frontier D 3.01090625. `node_half.py` on cgr's state `../D3.01090625cg/nh31090625cgr_D3.010906_M320.npz` (sha256 779f76758cf97ae9d53ead69a3c78280d1b4d24c88862fcea4e7b21a48e8c4a8) to `F/start_D3.01090625.npz` (expect N1 to N3 pass and the block between the new node and x0 at 7.369e-03 to the printed digits); then the same pilot options with `--tag nh31090625h22 --it_max 8`.
   Converged: report Delta22 - Delta21 at once (Delta21 = 2.0788502472576936552546305980671239880175464839407) with the per-call triple. Not converged by the gate: the per-call triple. No replan unless t5 orders one.
   t5's reading of the result: |dDelta| <= 1e-10, the frontier rows stand; larger, the 21-node rows from about 3.013 down carry the horizon-series error and get 22-node re-solves.

Changes of the queue at 02:02: the qg continuation of q (`../D3.010890625qg/`) was not started: its chain was still waiting for the fblocks chain (run 3 ended 02:03:25, 36 min against 25 forecast), and no call was in progress. The nleq chain (`../nleq/`) is stopped; run it after this chain, run 3 still held.
Files: `forecast.md` (written before the runs), `chain.sh`, `chain.out`, `probe_stop.txt`, `run_C_nh.out`, `run_C.out`, `run_F_nh.out`, `run_F.out`, `C/`, `F/`.

## Queue 2 (t5, hc 03:03 UTC; written 2026-12-14 03:05 UTC, before R1 starts)

Condition: F's call 1 gave Delta22 - Delta21 = -1.2524e-6 (above 1e-10), so the 21-node rows near the wall carry the horizon-series error (t5: the shift is about 1e-4 x the stored horizon tail at u0). F's own check line in `probe_stop.txt` is the C rule (|dDelta| <= 1e-14) and reads FAIL by construction when F converges; F's rule is converged, and dDelta is reported.
Recipe as C and F, `chain2.sh` (waits for `chain h22 rc` in `chain.out`, and for F converged): `node_half.py --side horizon --threads 8` on the 21-node row's state, then `pilot.py` with no --D and no --Delta0, `--tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`, 8 threads. Report each Delta22 - Delta21 at once, with its block between x 0.975 and 0.9875. A failed node_half or a pilot that does not converge stops the chain (no R2 or walk behind a failed R1).

| run | D | start state | sha256 | Delta21 (the row's Delta_str) |
|---|---|---|---|---|
| R1 | 3.0109375 | `../D3.0109375c/nh3109375cf_D3.010937_M320.npz` (converged tol, F 1.27e-28, 2366 tilted steps, rev 59e8fc15) | 74e087caf9fb951b8c66b87b4820a80e8bfe8efb0767d5006b4d53a5a37c5f13 | 2.0793340200047192570406071399217768982717058229291 |
| R2 | 3.011 | raw `I1153-dh610/nh/D3.0110f/nh3110f_D3.0110_M320.npz` at origin/main e5c1472b2b (converged tol, F 4.545e-28, 3 calls, 2013 tilted steps, rev 82a1c9cf); mm5's live clone lacks the folder, so it is read by `git show` from raw-1274-pub into the scratchpad `r2/` | 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45 | 2.0803005936583870839454893927032852556608211009845 |

The walk, after R1 and R2 have converged: a copy start from F's converged 22-node state `F/nh31090625h22_D3.010906_M320.npz` to D 3.010875 (h = -3.125e-5), `--D 3.010875 --Delta0 <string> --tag nh3108750h22w --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`, the gate and the Delta bar of cg (1e-6, `chk_rp.py`), no replan. Delta0 is the Lagrange parabola through the three 22-node Delta at D 3.011, 3.0109375 and 3.01090625, in Decimal at 60 digits (D as the exact decimals); `chain2.sh` computes it and appends it to this README, stamped, before the pilot starts. Files: `run_R1_nh.out`, `run_R1.out`, `run_R2_nh.out`, `run_R2.out`, `run_W.out`, `R1/`, `R2/`, `W/`.

## Queue 2 revised (t5, hc 03:40 UTC; written 2026-12-14 03:41 UTC, before R1 starts)

R1 and R2 run with `--it_max 2` (t5's reason: the walk needs only their 22-node Delta for Delta0, known to about 1e-12 after call 2 against the 1e-6 bar, and the walk copies from F's converged state, not from R1 or R2). F runs to convergence as it is. Their states stay (`_fail.npz`) for a later floor run, and the CSV rows t5 adds from them carry their |F|.
Each R report (`probe_stop.txt`, "R1 check:" and "R2 check:" lines; `h22_tools.py rep2`): max|F| after each call, Delta after call 2, the last call's dDelta (the Delta's uncertainty), Delta22 - Delta21, and the block between 0.975 and 0.9875. A run stops the chain when its node_half fails, or when it lacks three states or its max|F| does not fall at each call (`h22_tools.py ok2`). The Delta0 of the walk reads each R's Delta from the last row of its jsonl. `chain2.sh` was stopped while it waited, edited and started again at 2026-12-14 03:41.
Revised clock: F ends about 05:30 (call 5, linear contraction 1.1e-5 a call), R1 about 06:45, R2 about 07:50, so the walk starts about 07:50 (07:25 to 08:30) and ends about 11:00 (09:45 to 12:50 for 3 to 8 calls).

## F result (2026-12-14 04:54 UTC)

F converged at call 4 (reason tol, |F| 1.23e-27, 8957 s, rev dd3c394b). State `F/nh31090625h22_D3.010906_M320.npz` sha256 c5a5eb4f1c213f64121eb15732416022621a7be4d40cbd819a5439ebf5f63a81, 22 nodes, D 3.01090625.
Delta22 = 2.0788489955216160626105839746405675896868180412162; Delta21 = 2.0788502472576936552546305980671239880175464839407; Delta22 - Delta21 = -1.2517360776e-6.
The chain.sh "F check: FAIL" line is by design (C's rule); see forecast.md.

Walk Delta0 (written 2026-12-14 07:11 UTC, before the walk starts): 2.07836432381174638512461096187477000431994339892996666666666
From the 22-node Delta of R2 (3.011, after call 2) , R1 (3.0109375, after call 2) , F (3.01090625) 2.0788489955216160626105839746405675896868180412162; Lagrange parabola in Decimal at 60 digits, `h22_tools.py` (its selftest, an exact quadratic, passes; its mutation fires).

Correction (written 07:12 UTC): the line above reads "From the 22-node Delta of R2 (3.011, after call 2) , R1 (3.0109375, after call 2) ,": two values are blank because `chain2.sh` printed them with a degenerate Lagrange call (the same x three times), which raised `decimal.InvalidOperation` (the two tracebacks at the top of `chain2.out`). The values are R2 2.0803002094870903081684386516497209865793377161059 and R1 2.0793332003707966089465462605249919485190086415076. The walk's Delta0 above is not affected: the traceback came from the README text only, and I recomputed Delta0 from the three Delta in separate code with the same result.

## Next point after the walk (t5, hc 07:16 UTC on 2026-12-14; written 2026-12-14 07:16 UTC, before the walk's first call ends)

"when 3.010875 converges and passes the bar, start 3.01084375 the same way at once (copy from 3.010875's state, h -3.125e-5, the same chart, node_half check first, it_max 8), with Delta0 the parabola through the three nearest 22-node points: t = 0 at 3.010875, t = 1 at F (3.01090625), t = 2 at R1 (3.0109375), target t = -1: Delta0 = 3 D(3.010875) - 3 D(F) + D(R1). Write Delta0 into h22/README before the start. If 3.010875 misses its bar or its gate, stop at the call boundary and report; do not start 3.01084375. R1 and R2 stay as they are."

Plan, `chain3.sh` (waits for `chain2.sh` to end; does not edit it): reads chain2's own verdict line (`walk check: yes|no`, `chk_rp.py`: converged or |F| below 1e-26 at it_max, |Delta - Delta0| at most 1e-6, state file present); on "yes" it builds Delta0 with `h22_tools.py lagr_json` and again with the t5 formula in separate Decimal code, stops if they differ, writes Delta0 here, and starts the pilot from `W/nh3108750h22w_D3.010875_M320.npz` with `--D 3.01084375 --Delta0 ... --tag nh31084375h22w --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8` into `W2/`; then the same verdict check.
Open point: "node_half check first". `node_half.py` adds a node beyond the last one, so on a 22-node state it would make a 23-node chart, which is not "the same chart". My reading: the copy start is the check (the pilot's state 0 has Delta = Delta0 and prints |F|), and no node_half run. Asked t5 at the time of writing; if t5 means something else the chain is stopped and edited before it starts.

t5, hc ~07:18 UTC (2026-12-14 07:17 UTC written): "Your reading is right; my 'node_half check first' was wrong for a copy start on the same chart. No node_half run for W2: the copy start is the check (state 0 at Delta0, its |F| printed). chain3.sh as you wrote it." `chain3.sh` started 07:17 (pid 45757), waiting for chain2.

## Second start W1b (t5, hc ~08:00 UTC on 2026-12-14; written 2026-12-14 08:10 UTC, before W1 ends)

"If it converges with a miss, the second start, at once on W1's 8 threads (chain3 stays stopped): `pilot.py F.npz <h22/W1b> --tag nh3108750h22b --D 3.010875 --Delta0 <W1's Delta0 string, the same> --prev <R1 _fail> --prev2 <R2 _fail>` with every other option as W1's." Start: the parabola through F, R1 and R2 for the whole state (not a copy of F), at W1's Delta0 (2.07836432381174638512461096187477000431994339892996666666666), so the end Delta is not steered by Delta0 or by F alone. Pass (unique): |Delta(W1b) - Delta(W1)| < 1e-10 with both converged; above 1e-8 two solutions, stop and report; between, report. If W1 passes the bar, chain3 runs as written.

Command (`chain4.sh`, once chain2 has logged "queue 2 chain done" and W1 is converged with |Delta - Delta0| > 1e-6): `NICE=10 bash pjo.sh run_W1b.out F/nh31090625h22_D3.010906_M320.npz W1b --D 3.010875 --Delta0 <W1's> --prev R1/nh3109375h22_D3.010937_M320_fail.npz --prev2 R2/nh3110h22_D3.0110_M320_fail.npz --tag nh3108750h22b --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`; pilot.py from the worktree choptuik-1153o (main dd3c394b), the same build as W1. Then `W1b check:` in `probe_stop.txt`. The forecast is in `forecast.md` (W1b). `chain4.sh` and `w1b_tools.py` are in this folder; `fb/predprobe.py` and `fb/predprobe.out` are the read-only probe behind the first-|F| forecast.

t5, hc ~08:12 UTC (written 2026-12-14 08:10 UTC): "Drop the two Jacobian --step cases: --diff answered where the move sits, so they would add nothing. After gamma22 its threads go back to the walk's next run, whatever chain3 or chain4 starts." The `fblocks.py --step` cases are not run. Nothing is started on gamma22's 10 threads when its job ends; chain3 and chain4 keep `--threads 8` as ordered (a different thread count is not set without t5).

## R1 floor run (t5, hc ~08:15 UTC on 2026-12-14; written 2026-12-14 08:15 UTC, before it starts)

"The walk stays at --threads 8. When gamma22 ends, its 10 cores take R1's floor run: `pilot.py h22/R1/nh3109375h22_D3.010937_M320_fail.npz <h22/R1fin> --tag fin3109375h22 --threads 10 --jac f64 --tol 1e-26 --accept 1e-20 --floor_cut 10 --it_max 4` with your pilot (dd3c394b) at nice 10, no --D and no --Delta0. Checks: state 0's |F| equals 8.7e-14 to 2 digits and Delta stays within 1e-10 of 2.0793332003707966. Pass: converged true. Push and report at its end with |F|, Delta string, wall." (dh170 keeps R2.)
Command as ordered (`chain5.sh`, which waits for the `job rc` line of gamma22's log, pid 40059): `NICE=10 bash pjo.sh run_R1fin.out R1/nh3109375h22_D3.010937_M320_fail.npz R1fin --tag fin3109375h22 --threads 10 --jac f64 --tol 1e-26 --accept 1e-20 --floor_cut 10 --it_max 4`, then `R1fin check:` in `probe_stop.txt` (`r1fin_tools.py`). The forecast is in `forecast.md` (R1fin); its first version misread the order as having no `--tol` and was corrected before the start (08:16 UTC).

W2 Delta0 (written 2026-12-14 10:15 UTC, before W2 starts): 2.07787918167995999028994509389367581284311153861070
From D(3.010875) 2.0783643226246705230583835857634622111281856735839, D(F, 3.01090625) 2.0788489955216160626105839746405675896868180412162, D(R1, 3.0109375, after call 2) 2.0793332003707966089465462605249919485190086415076; Delta0 = 3 D(3.010875) - 3 D(F) + D(R1), in Decimal at 60 digits, checked by lagr_json.

R1 floor run, result (written 2026-12-14 12:57 UTC): `R1fin/` converged true (reason tol, 2 calls), |F| 2.504e-27, Delta 2.0793332003708000432091892297413254014433648566662 (R1's stored Delta + 3.4343e-15), wall 3896 s, peak 2.624 GB; the order's checks held (state 0 |F| 8.7015e-14, Delta within 1e-10 of 2.0793332003707966). R1's `_fail` state is unchanged; R1fin has its own files.

W3 Delta0 (written 2026-12-14 13:02 UTC, before it starts): 2.0773935726874947670931974066802087536046642817724
D 3.0108125 from the converged state of point 2; Delta0 = 6 P2 - 8 P1 + 3 P0, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).

W4 Delta0 (written 2026-12-14 13:18 UTC, before it starts): 2.0769074903186603239088230538630168407851785893946
D 3.01078125 from the converged state of point 3; Delta0 = 6 P3 - 8 P2 + 3 P1, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).

W5 Delta0 (written 2026-12-14 15:48 UTC, before it starts): 2.0764209363582286544938075489387364483682082100471
D 3.01075 from the converged state of point 4; Delta0 = 6 P4 - 8 P3 + 3 P2, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).

W6 Delta0 (written 2026-12-14 16:45 UTC, before it starts): 2.0759339099245628622424806293322463399472608113832
D 3.01071875 from the converged state of point 5; Delta0 = 6 P5 - 8 P4 + 3 P3, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).

W7 Delta0 (written 2026-12-14 18:37 UTC, before it starts): 2.0754464101340842464911839235545625337642057411935
D 3.0106875 from the converged state of point 6; Delta0 = 6 P6 - 8 P5 + 3 P4, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).

W8 Delta0 (written 2026-12-14 20:13 UTC, before it starts): 2.0749584361065160934555381286241138731697536939153
D 3.01065625 from the converged state of point 7; Delta0 = 6 P7 - 8 P6 + 3 P5, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).

W9 Delta0 (written 2026-12-14 21:26 UTC, before it starts): 2.0744699869605682701852814461444810023049903764265
D 3.010625 from the converged state of point 8; Delta0 = 6 P8 - 8 P7 + 3 P6, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.
W9 result (written 2026-12-14 23:13 UTC): Delta 2.0744699834355470530576459755308447332259623840833, |F| 5.71e-28, 3 Newton calls and 6 chord steps (1 rejected), 6,378.6 s, rev 6e2e7554 with `--chord_from 1e-5 --chord_max 30`, walk check yes (Delta - Delta0 -3.525021e-9, diff to W7 +5.87e-12, bar 5e-11).

W10 Delta0 (written 2026-12-14 23:29 UTC, before it starts): 2.0739810618158146886014743364370489429192273107454
D 3.01059375 from the converged state of point 9; Delta0 = 6 P9 - 8 P8 + 3 P7, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.

W11 Delta0 (written 2026-12-14 23:29 UTC, before it starts): 2.0734916597918393628769601139032450251158283728074
D 3.0105625 from the converged state of point 10; Delta0 = 6 P10 - 8 P9 + 3 P8, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.

W12 Delta0 (written 2026-12-15 01:26 UTC, before it starts): 2.0730017800105274099176966418182542323631458631774
D 3.01053125 from the converged state of point 11; Delta0 = 6 P11 - 8 P10 + 3 P9, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.

W13 Delta0 (written 2026-12-15 01:28 UTC, before it starts): 2.0725114215921239684665088869298092201128295140687
D 3.0105, the walk check's parabola 6 P12 - 8 P11 + 3 P10, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W13/build/nh3105h22wbs_D3.0105_M320.npz. Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.

W13 Delta0 (written 2026-12-15 02:20 UTC, before it starts): 2.0725114215921239684665088869298092201128295140687
D 3.0105, the walk check's parabola 6 P12 - 8 P11 + 3 P10, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W13/build/nh3105h22wbs_D3.0105_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W14 Delta0 (written 2026-12-15 03:07 UTC, before it starts): 2.0720205836591761064752598466474228661105621580594
D 3.01046875 from the converged state of point 13; Delta0 = 6 P13 - 8 P12 + 3 P11, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.

W15 Delta0 (written 2026-12-15 03:11 UTC, before it starts): 2.0715292653320211754734297525164464091424192762566
D 3.0104375, the walk check's parabola 6 P14 - 8 P13 + 3 P12, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W15/build/nh3104375h22wbs_D3.010438_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W14 Delta0 (written 2026-12-15 03:15 UTC, before it starts): 2.0720205836591761064752598466474228661105621580594
D 3.01046875, the walk check's parabola 6 P13 - 8 P12 + 3 P11, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W14/build/nh31046875h22wbs_D3.010469_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W16 Delta0 (written 2026-12-15 03:55 UTC, before it starts): 2.0710374657296397200055137200871165425479622748695
D 3.01040625, the walk check's parabola 6 P15 - 8 P14 + 3 P13, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W16/build/nh31040625h22wbs_D3.010406_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W17 Delta0 (written 2026-12-15 03:56 UTC, before it starts): 2.0705451839704841928294007657091971990548067014742
D 3.010375, the walk check's parabola 6 P16 - 8 P15 + 3 P14, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W17/build/nh310375h22wbs_D3.010375_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W18 Delta0 (written 2026-12-15 04:37 UTC, before it starts): 2.0700524191720501421212590531884631422128023235668
D 3.01034375, the walk check's parabola 6 P17 - 8 P16 + 3 P15, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W18/build/nh31034375h22wbs_D3.010344_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W19 Delta0 (written 2026-12-15 04:39 UTC, before it starts): 2.0695591704429735494920696746368794201319077459903
D 3.0103125, the walk check's parabola 6 P18 - 8 P17 + 3 P16, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W19/build/nh3103125h22wbs_D3.010312_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W20 Delta0 (written 2026-12-15 05:20 UTC, before it starts): 2.0690654368952787746809512739642053801006652315333
D 3.01028125, the walk check's parabola 6 P19 - 8 P18 + 3 P17, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W20/build/nh31028125h22wbs_D3.010281_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W21 Delta0 (written 2026-12-15 05:22 UTC, before it starts): 2.0685712176319394119085329631231813095400645351329
D 3.01025, the walk check's parabola 6 P20 - 8 P19 + 3 P18, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W21/build/nh31025h22wbs_D3.010250_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W22 Delta0 (written 2026-12-15 06:02 UTC, before it starts): 2.0680765117578837870594919216181165400732716445978
D 3.01021875, the walk check's parabola 6 P21 - 8 P20 + 3 P19, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W22/build/nh31021875h22wbs_D3.010219_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W24 Delta0 (written 2026-12-15 06:42 UTC, before it starts): 2.0670856365662306942772842934743104470804848823974
D 3.01015625, the walk check's parabola 6 P23 - 8 P22 + 3 P21, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W22/nh31021875h22w_D3.010219_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W23 Delta0 (written 2026-12-15 07:26 UTC, before it starts): 2.0675813183702156298461643487422274583754559481688
D 3.0101875, the walk check's parabola 6 P22 - 8 P21 + 3 P20, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W21/nh31025h22w_D3.010250_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W25 Delta0 (written 2026-12-15 09:04 UTC, before it starts): 2.0665894654398413248388627190993141212211335831276
D 3.010125, the walk check's parabola 6 P24 - 8 P23 + 3 P22, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W23/nh3101875h22w_D3.010187_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W26 Delta0 (written 2026-12-15 09:04 UTC, before it starts): 2.0660928040859818510623140296729207105672808193773
D 3.01009375, the walk check's parabola 6 P25 - 8 P24 + 3 P23, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W24/nh31015625h22w_D3.010156_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W27 Delta0 (written 2026-12-15 11:01 UTC, before it starts): 2.0655956515966485820101698824881038741022195493978
D 3.0100625, the walk check's parabola 6 P26 - 8 P25 + 3 P24, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W25/nh310125h22w_D3.010125_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W28 Delta0 (written 2026-12-15 11:01 UTC, before it starts): 2.0650980070677102799262891709892405729891540984103
D 3.01003125, the walk check's parabola 6 P27 - 8 P26 + 3 P25, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W26/nh31009375h22w_D3.010094_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W29 Delta0 (written 2026-12-15 12:58 UTC, before it starts): 2.0645998695995968959800381967183969529892977422310
D 3.01, the walk check's parabola 6 P28 - 8 P27 + 3 P26, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W27/nh3100625h22w_D3.010063_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W30 Delta0 (written 2026-12-15 12:58 UTC, before it starts): 2.0641012382908322460107616323229866312672402244352
D 3.00996875, the walk check's parabola 6 P29 - 8 P28 + 3 P27, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W28/nh31003125h22w_D3.010031_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W31 Delta0 (written 2026-12-15 14:56 UTC, before it starts): 2.0636021122525584945173984536439811561346471806617
D 3.0099375, the walk check's parabola 6 P30 - 8 P29 + 3 P28, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W29/nh31h22w_D3.0100_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W32 Delta0 (written 2026-12-15 14:56 UTC, before it starts): 2.0631024905946790847942145010072242874671103064271
D 3.00990625, the walk check's parabola 6 P31 - 8 P30 + 3 P29, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W30/nh30996875h22w_D3.009969_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

2026-12-15 15:05 UTC: walk check is chk_rp_c.py (6th difference, bar 5e-11) installed as chk_rp_b.py from W31/W32 on; the parabola check kept as chk_rp_b_parabola.py

2026-12-15 15:09 UTC: walk check chk_rp_c.py v2 (waits for points N-1..N-6 to pass, cap 10800 s) installed as chk_rp_b.py

W33 Delta0 (written 2026-12-15 16:54 UTC, before it starts): 2.0626023724393907134375403591290331580908667646048
D 3.009875, the walk check's parabola 6 P32 - 8 P31 + 3 P30, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W31/nh3099375h22w_D3.009937_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W34 Delta0 (written 2026-12-15 16:54 UTC, before it starts): 2.0621017569124443095978524580915524585741865635212
D 3.00984375, the walk check's parabola 6 P33 - 8 P32 + 3 P31, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W32/nh30990625h22w_D3.009906_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W35 Delta0 (written 2026-12-15 18:52 UTC, before it starts): 2.0616006431507357079416033549916565986269788292198
D 3.0098125, the walk check's parabola 6 P34 - 8 P33 + 3 P32, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W33/nh309875h22w_D3.009875_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W36 Delta0 (written 2026-12-15 18:52 UTC, before it starts): 2.0610990303003429742220450106882111466103829205602
D 3.00978125, the walk check's parabola 6 P35 - 8 P34 + 3 P33, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W34/nh30984375h22w_D3.009844_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W37 Delta0 (written 2026-12-15 20:50 UTC, before it starts): 2.0605969175179640503440730458361974437050100364835
D 3.00975, the walk check's parabola 6 P36 - 8 P35 + 3 P34, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W35/nh3098125h22w_D3.009812_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W38 Delta0 (written 2026-12-15 20:51 UTC, before it starts): 2.0600943039697643314993288536000026300605420930402
D 3.00971875, the walk check's parabola 6 P37 - 8 P36 + 3 P35, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W36/nh30978125h22w_D3.009781_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W39 Delta0 (written 2026-12-15 22:49 UTC, before it starts): 2.0595911888361539634557728998906412401150575867475
D 3.0096875, the walk check's parabola 6 P38 - 8 P37 + 3 P36, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W37/nh30975h22w_D3.009750_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W40 Delta0 (written 2026-12-15 22:50 UTC, before it starts): 2.0590875713006209446338004579864048805100296832448
D 3.00965625, the walk check's parabola 6 P39 - 8 P38 + 3 P37, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W38/nh30971875h22w_D3.009719_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W41 Delta0 (written 2026-12-16 00:49 UTC, before it starts): 2.0585834505660712568290089693664211089078368094288
D 3.009625, the walk check's parabola 6 P40 - 8 P39 + 3 P38, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W39/nh3096875h22w_D3.009688_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W42 Delta0 (written 2026-12-16 00:49 UTC, before it starts): 2.0580788258492480709016211194142457155078201399624
D 3.00959375, the walk check's parabola 6 P41 - 8 P40 + 3 P39, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W40/nh30965625h22w_D3.009656_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W44 Delta0 (written 2026-12-16 06:41 UTC, before it starts): 2.0570680613475534356479215075397176287988419724514
D 3.00953125, the walk check's parabola 6 P43 - 8 P42 + 3 P41, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W42/nh30959375h22w_D3.009594_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W43 Delta0 (written 2026-12-16 06:41 UTC, before it starts): 2.0575736963578875408539260375263085337196131698865
D 3.0095625, the walk check's parabola 6 P42 - 8 P41 + 3 P40, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W41/nh309625h22w_D3.009625_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W45 Delta0 (written 2026-12-16 08:38 UTC, before it starts): 2.0565619200535611121277110952694252783284823804117
D 3.0095, the walk check's parabola 6 P44 - 8 P43 + 3 P42, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W43/nh3095625h22w_D3.009562_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W46 Delta0 (written 2026-12-16 08:38 UTC, before it starts): 2.0560552717336240338449010258695099646652498625553
D 3.00946875, the walk check's parabola 6 P45 - 8 P44 + 3 P43, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W44/nh30953125h22w_D3.009531_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W47 Delta0 (written 2026-12-16 10:36 UTC, before it starts): 2.0555481156640168598185371918220545208424599942897
D 3.0094375, the walk check's parabola 6 P46 - 8 P45 + 3 P44, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W45/nh3095h22w_D3.0095_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W48 Delta0 (written 2026-12-16 10:37 UTC, before it starts): 2.0550404511181985274694203416381534303063672390031
D 3.00940625, the walk check's parabola 6 P47 - 8 P46 + 3 P45, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W46/nh30946875h22w_D3.009469_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W49 Delta0 (written 2026-12-16 12:33 UTC, before it starts): 2.0545322773844306444928142663786994838434128534585
D 3.009375, the walk check's parabola 6 P48 - 8 P47 + 3 P46, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W47/nh3094375h22w_D3.009438_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W50 Delta0 (written 2026-12-16 12:34 UTC, before it starts): 2.0540235937621078674872696636011024748930455935021
D 3.00934375, the walk check's parabola 6 P49 - 8 P48 + 3 P47, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W48/nh30940625h22w_D3.009406_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W51 Delta0 (written 2026-12-16 15:14 UTC, before it starts): 2.0535143995400339176669147012982613886379168465589
D 3.0093125, the walk check's parabola 6 P50 - 8 P49 + 3 P48, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W49/nh309375h22w_D3.009375_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W52 Delta0 (written 2026-12-16 15:14 UTC, before it starts): 2.0530046940267428876879506348454812301686526597323
D 3.00928125, the walk check's parabola 6 P51 - 8 P50 + 3 P49, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W50/nh30934375h22w_D3.009344_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W54 Delta0 (written 2026-12-16 18:05 UTC, before it starts): 2.0519837462965683298622976752913636103930763151275
D 3.00921875, the walk check's parabola 6 P53 - 8 P52 + 3 P51, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/R4/W52r/nh30928125h22wr_D3.009281_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W53 Delta0 (written 2026-12-16 18:05 UTC, before it starts): 2.0524944765123625637248014665342384973873678215226
D 3.00925, the walk check's parabola 6 P52 - 8 P51 + 3 P50, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/R4/W51r/nh3093125h22wr_D3.009313_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W55 Delta0 (written 2026-12-16 20:16 UTC, before it starts): 2.0514725026575682184114406132670890738320412551108
D 3.0091875, the walk check's parabola 6 P54 - 8 P53 + 3 P52, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W53/nh30925h22w_D3.009250_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W56 Delta0 (written 2026-12-16 20:18 UTC, before it starts): 2.0509607448863893461314757231166416749918362995200
D 3.00915625, the walk check's parabola 6 P55 - 8 P54 + 3 P53, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W54/nh30921875h22w_D3.009219_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W57 Delta0 (written 2026-12-16 22:29 UTC, before it starts): 2.0504484722511605809649468297296812559805978032130
D 3.009125, the walk check's parabola 6 P56 - 8 P55 + 3 P54, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W55/nh3091875h22w_D3.009187_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W58 Delta0 (written 2026-12-16 23:14 UTC, before it starts): 2.0499356840162355163823092811807292131975120112010
D 3.00909375, the walk check's parabola 6 P57 - 8 P56 + 3 P55, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W56/nh30915625h22w_D3.009156_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W60 Delta0 (written 2026-12-17 05:58 UTC, before it starts): 2.0489085577588253755482260420877552142635044622220
D 3.00903125, the walk check's parabola 6 P59 - 8 P58 + 3 P57, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W58/nh30909375h22w_D3.009094_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W59 Delta0 (written 2026-12-17 06:04 UTC, before it starts): 2.0494223794397936041170296630304939971112909870032
D 3.0090625, the walk check's parabola 6 P58 - 8 P57 + 3 P56, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W59/build/nh3090625h22wbs_D3.009063_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W61 Delta0 (written 2026-12-17 07:04 UTC, before it starts): 2.0483942182151251584035566730826709051600834278440
D 3.009, the walk check's parabola 6 P60 - 8 P59 + 3 P58, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: copy start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W59/nh3090625h22w_D3.009063_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W61 Delta0 (written 2026-12-17 07:24 UTC, before it starts): 2.0483942182151251584035566730826709051600834278440
D 3.009, the walk check's parabola 6 P60 - 8 P59 + 3 P58, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W61/build/nh309h22wbs_D3.0090_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W60 Delta0 (written 2026-12-17 07:31 UTC, before it starts): 2.0489085577588253755482260420877552142635044622220
D 3.00903125, the walk check's parabola 6 P59 - 8 P58 + 3 P57, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W60/build/nh30903125h22wbs_D3.009031_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W62 Delta0 (written 2026-12-17 08:26 UTC, before it starts): 2.0478793600545454997768175778194310712194820693771
D 3.00896875, the walk check's parabola 6 P61 - 8 P60 + 3 P59, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W62/build/nh30896875h22wbs_D3.008969_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W63 Delta0 (written 2026-12-17 08:26 UTC, before it starts): 2.0473639824910870559002598842294779325325566264609
D 3.0089375, the walk check's parabola 6 P62 - 8 P61 + 3 P60, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W63/build/nh3089375h22wbs_D3.008938_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W64 Delta0 (written 2026-12-17 09:22 UTC, before it starts): 2.0468480847677015863646409825384686402378288004652
D 3.00890625, the walk check's parabola 6 P63 - 8 P62 + 3 P61, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W64/build/nh30890625h22wbs_D3.008906_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W65 Delta0 (written 2026-12-17 09:23 UTC, before it starts): 2.0463316661455550393056178102815751443003296238168
D 3.008875, the walk check's parabola 6 P64 - 8 P63 + 3 P62, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W65/build/nh308875h22wbs_D3.008875_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).

W66 Delta0 (written 2026-12-17 10:19 UTC, before it starts): 2.0458147258415080827273702280887910903849061302922
D 3.00884375, the walk check's parabola 6 P65 - 8 P64 + 3 P63, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: built start /Users/nathan/Source/raw-1274/I1153-mm5/frontier/h22/W66/build/nh30884375h22wbs_D3.008844_M320.npz. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).
