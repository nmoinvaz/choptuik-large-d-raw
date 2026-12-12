# I1231-macm3h: low-D lifts D 3.1 M 512, D 3.175 M 384, D 3.35 M 320 (order of 2026-12-10 20:05 UTC)

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Code: ~/Source/choptuik-i1236m3 (commit 213ce8e13 = main's kernel, hp built 2026-12-10 16:12 UTC), venv ~/Source/venv-macm3-i1236; tools from I1231-macm3g (block_content.py, run_point.py, extra_row.py new).
Inputs: dh370's states copied unchanged (cmp against git show origin/main:I1231-dh370/states/..., all 5 identical).

## 1. D 3.1 at M 512: the cause first (2026-12-10 20:08 UTC)
dh370's points: pass 1 M 512 |F| 4.1e-22 (2063 steps, 40548 s); pass 2 stopped by the line search at 2.133e-28 (45068 s), "not converged" only because the old rule accepted below tol 1e-28. The ckpt of that pass 2 (iteration 2, 1269 steps) holds 2.133e-28.
- tools/block_content.py and tools/extra_row.py on the stored states (desk/block_content_*.txt, desk/extra_row.txt): the largest entry of the ckpt's residual is the extra row (the phase row, sum_j w_j p1_j), -2.13e-28; every block is under 1.1e-29 (block 6), the centre block 2.1e-32, the horizon block 4.0e-30, tail_c 3.7e-57, tail_h 8.8e-47. The M 384 state's 9.9e-29 is the same row (blocks under 9.4e-30).
- The pass-1 state's 4.1e-22 is the horizon block (block 19, m field, harmonic 23) with tail_h 8.8e-47: pass 1's own tolerance, not a series floor.
- So neither a horizon-series ks nor a node at x0/2 or 0.95 (already there: nodes 0.000313 .. 0.95, 19) applies; the series tails are far below. The "failure" is the acceptance rule. Smallest pivot at M 512 pass 1: 6.8e-5 (M 384: 8.5e-5), far from the 1e-9 of D 3.04315: no tilted chart.

Result (2026-12-10 20:08-21:30 UTC): points row |F| 1.767e-28, Delta 2.7733107040822076 + -1.17304911e-16, Delta(512) - Delta(384) = -3.78e-18, 900 steps, 4911 s, peak RSS 5.67 GB (row) / 5.41 GB (watcher). desk/predict_D3.1_M512.md, desk/result_D3.1_M512.md.

## 2. D 3.1 M 512 and D 3.175 M 384 (rows by the tool); D 3.35 M 320 stopped; D 3.06875 M 512 pass 2

- D 3.175 M 384 (tag lift1231n): pass 1 and pass 2 (re-planned) rows in out/lift_D3.175_M384_points.jsonl, |F| 1.8e-27, Delta 3.0333229496269682 - 1.5347839385577e-16, change from M 320 -1.10e-19, desk/result_D3.175_M384.md.
- D 3.35 M 320 from dh170's M 256 state: stopped by the 10x rule, |F| 3.0e-8 -> 2.64e-8 (call 1 lam 0.125), block 15 (last node 0.9 to the horizon series), desk/result_D3.35_M320.md. Rerun with node 0.95 (macm3f recipe) queued, desk/predict_D3.35_M320_node095.md.
- D 3.06875 M 512 pass 2 (re-planned) row, tag lift1231p: |F| 1.352e-29, 2348 steps, Delta 2.610334178842134 + 7.910666087049957e-17, Delta(512) - Delta(384) = -1.6985e-15; first run no row (my watcher killed the lift 17 min into the final evaluation), the row came from a resume (--it_max=1) on 2026-12-11 07:43-09:52 UTC. desk/result_D3.06875_M512_pass2.md. Tools: tools/watch_pid.py (stand-in stop rules for a running lift), tools/r_point.sh, tools/chain*.sh.
- The D 3.1 M 512 start-plan row's label caveat: the table treats it as pass 1 only; its default two-pass row is queued (desk/predict_D3.1_M512_pass2_v2.md).
- D 3.1 M 512 two-pass (tag lift1231q), item 5: pass 1 |F| 6.06e-28; pass 2 (re-planned) |F| 1.354e-26, 1223 steps, 20803 s, Delta -1.1730491099401159e-16 (+6.2e-28 from pass 1; -3.78e-18 from M 384). Call 2 ran 12917 s on a dd4 Jacobian retry. desk/result_D3.1_M512_pass2.md. D 3.35 M 320 with node 0.95 (tag lift1231r) started 17:28 UTC.
- D 3.35 M 320 with node 0.95 (tag lift1231r): stopped by the 10x rule at call 3's start, \|F\| 3.0e-8 -> 8.75e-9 -> 4.16e-9 (checkpoint), lam 1; the block-15 floor is gone, the residual sits in the centre series block 0 (tail_c 9.5e-9, kc 100). desk/result_D3.35_M320_n95.md.
- D 3.35 M 320 kc 200 (lift1231r2, stopped at once by t5's order) and kc 400 (lift1231r3): tail_c probes 9.5e-9, 5.4e-15, 1.2e-22, 1.2e-29 at kc 100/200/300/400; kc 400 call 1 took lam 0.031, \|F\| 7.47e-10 -> 7.25e-10 (block 0, broadband), pilot not met, stopped at 18:04 UTC. desk/result_D3.35_M320_kc400_pilot.md.
- D 3.35 M 320 directional diagnostics (18:06-18:13 UTC): t scan, kc scan and jvp check at the kc 400 start; result in desk/result_D3.35_M320_dirprobe.md. Cause: the centre series' truncation at node 0 x 0.0025, not the Jacobian. tools/dir_probe.py, dir_probe2.py, block0_spectrum.py, make_start.py (the lift's start without solving), item0.sh.
- D 3.35 M 320 r4A (tag lift1231r4, from 18:15 UTC): resampled start (not the checkpoint), 16 nodes with node 0 at 0.000313 (the D 3.1 M 512 value) and 0.95 kept, kc 100 ks 600. Forecasts and probes in desk/predict_D3.35_M320_r4.md.
- D 3.35 M 320 r4A (lift1231r4) done 18:49 UTC: node 0 at 0.000313, kc 100, resampled start; pass 1 two calls (call 1 lam 1, |F| 5.6e-11 -> 8.5e-22), pass 2 one call; row |F| 6.65e-29, Delta 3.323462070730703 + 1.2936145e-16, Delta(320) - Delta(256) = -5.2e-21. desk/result_D3.35_M320_r4A.md.
- D 3.4 M 320 (tag lift1231s) done 19:44 UTC: row |F| 8.79e-29, Delta 3.3662517880537797 - 6.2047e-17, Delta(320) - Delta(256) = -1.35e-21, pass 1 two calls, pass 2 two calls. desk/result_D3.4_M320.md.
- D 3.125 M 512 (tag lift1231t), launched 19:46 UTC 11 Dec, row 06:38 UTC 12 Dec: |F| 8.79e-29, Delta 2.8759922379133473 - 4.4226e-17, Delta(512) - Delta(384) = -1.42e-19; 2 + 4 calls, run_point SIGSTOPped 02:56-06:39 by order B. desk/result_D3.125_M512.md.
