# Forecast: D 3.125, M 384 -> 512, tag lift1231t, written 2026-12-11 19:46 UTC (before the run)
Order: t5, 2026-12-11. Start inputs/lift1231_D3.1250_M384.npz (raw I1231-dh170c/d3.125/states, table err 1.6e-16; 18 nodes from 0.000625). Recipe of r4A with 19 nodes as in D 3.1 M 512: [0.000313, 0.000625, 0.00125, 0.0025, 0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95], ks 600, two passes. Cap 8 h (run_point limit 28800 s).
Probe of the resampled start (desk/block_content_D3.125_M512_start_kc{100,200}.txt): |F| 2.74e-10, largest block 4, block 0 4.4e-11; tail_c 4.6e-41 at kc 100, 4.1e-79 at kc 200. Rule tail_c <= 1e-30: kc 100.
Precedent D 3.1 M 512 (out/lift_D3.1_M512*_points.jsonl): pass 1 alone 3515 s, peak RSS 3.78 GB; start-plan row 4911 s, 5.67 GB; two-pass (tag q): 20803 s, peak 8.19 GB, call 2 of pass 2 12917 s on a dd4 Jacobian retry. Free memory before launch: 25.8 GB total, about 87% free, 26 GB disk free.
Forecasts:
- Pilot (call 1: lam >= 1/2, |F| down 100x): pass 80%. |F| after call 1: 1e-19 (1e-23..1e-13).
- Call 1 time 3000 s (2200..4500). Pass 1 two calls (3: 20%).
- Pass 2: one call 45%, two calls 40%, a dd4 retry costs a second Jacobian: 25%.
- Row |F| 1e-27 (1e-29..1e-25); at most 1e-25: 80%.
- Total wall 4.5 h (3..8 h); inside the 8 h cap: 80%. Peak RSS 6 GB (4..9).
- Pivot min 5e-5 (1e-5..5e-4) as D 3.1 M 512 (6.8e-5, 4.7e-5).
- Delta(512) - Delta(384) size 3e-19 (1e-21..1e-16); D 3.1 gave -3.8e-18, D 3.06875 -1.7e-15.
## Status 21:17 UTC (launched 19:46): call 1 running 91 min, forecast 50 (37..75). Lift alive at 540% cpu, RSS 3.3 GB (D 3.1 M 512 pass 1 peak 3.78 GB). Pilot undecided.
## Pilot result (call 1 done 21:26 UTC, 5941 s; checkpoint read 21:29 UTC with block_content, 2 threads)
Call 1: lam 1, |dz| 7.35e-07, dDelta +7.59e-17, piv 7.2e-05..10. |F| 2.74e-10 -> 1.79e-15 (1.5e5 x): PASS. All blocks <= 2.6e-20 (block 0 7.1e-21); the 1.8e-15 is the last element (the Delta row). tail_c 7.0e-43, tail_h 3.9e-108. Forecasts: |F| after call 1 1e-19 (1e-23..1e-13): inside, but the Delta row is a high outlier; call 1 time 3000 s (2200..4500): missed, 5941 s (D 3.1 had 3468 s). Peak RSS so far 3.5 GB.
## Revised forecasts, written 2026-12-11 21:31 UTC (after the pilot, t5's order to use 6000 s per call)
Delta after call 1 (checkpoint inputs/lift1231t_p1_D3.1250_M512_ckpt_call1.npz): 2.8759922379133473 + 7.593e-17; the M 384 state has 2.8759922379133473 - 4.408e-17. Shift after call 1: +1.20e-16. On D 3.35 and D 3.4 the Delta after call 1 already equalled the converged value (M 256 -> 320: 5e-21 and 1e-21 apart), and the Delta row's residual (1.8e-15, sens up to about 10) bounds the unconverged part at about 2e-14.
- Delta(512) - Delta(384) = +1.2e-16 (1.0e-16 .. 1.4e-16); within 3e-18 of the call-1 value: 80%. This replaces my 3e-19 forecast, which did not use the checkpoint.
- Pass 1: two calls (call 2 converges and takes the last step), done at about 23:10 UTC (6000 s per call).
- Pass 2 (re-planned): two calls 55%, one call 20%, three or a dd4 retry 25%; row at about 02:30 UTC with two calls, then the timing step if run (one more call time).
- The run_point wall limit (2 x PRED = 28800 s, 03:46 UTC) is in the running process, not changeable in place; it fires inside pass 2 with 60%.
## Pass 2 so far, 2026-12-12 02:59 UTC
Pass 1 (2 calls, 12394 s): call 1 |F| 2.74e-10 -> 1.79e-15, call 2 converged under tol1 1e-14 and took the last step: 4.05e-20 (its 2). Pass 2 (re-planned, 1374 steps): call 1 4.05e-20 -> 1.17e-24 (lam 1, |dz| 7.3e-18, 4464 s), call 2 1.17e-24 -> 4.29e-28 (lam 1, |dz| 2.45e-22, 4371 s), call 3 4.29e-28 -> 1.29e-28 at its end (lam 0.5, |dz| 1.32e-25, 4405 s; checkpoint inputs/lift1231t_p2_D3.1250_M512_ckpt_call3.npz, desk/block_content_D3.125_M512_p2call3.txt: largest block 19 (last block), tail_c 8e-65, tail_h 6e-148). Cut 3.3x (< 10x) with |dz| 1.3e-25 (far under the floor 1e-12): the floor rule applies after call 4; the row is at its floor.
Call 4 started 02:50 UTC. Order B (t5, 02:56 UTC): run_point (pid 3423) SIGSTOPped at 02:56 so its 8 h cap cannot fire; tools/watch_lift_t.sh logs the lift's RSS every 30 min to logs/D3.125_M512_t.watch.log, SIGCONTs run_point when the lift exits, and stands in for the memory (12 GB) and 12 h (07:46 UTC) rules. The 10x rule of run_point is not live while it is stopped; the floor rule decides after call 4.
## 03:00 UTC, t5's corrections
1. watch_lift_t.sh restarted without the RSS kill (alert line only); the 07:46 UTC cap stays.
2. Floor rule: call 3 cut 4.29e-28 -> 1.29e-28 (3.3x) at |dz| 1.32e-25, so the rule ends the run. There is no row-only path in the tools: highm_check.py lift writes the row only after solve_point returns converged, and a rerun of the same command resumes by running a Newton call from the checkpoint (--it_max=1 runs exactly one call, the same work as call 4, which had been running 10 min), then the timing step. Call 4 is therefore the call that sees the floor; left running, no new tool. Call 4 ends about 04:03 UTC, the timing step about 05:15.
