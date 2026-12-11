# Result: D 3.1 at M 512, two-pass lift, the tool's rows (tag lift1231q, 2026-12-11)
Run 09:53:18 UTC to the pass 2 row at 16:39:19 UTC (log desk/D3.1_M512_pass2.log; rows out/lift_D3.1_M512_pass2_points.jsonl). Chain3 killed the lift after the row (rc -15 is that kill, points.exit "exit 241").
| Quantity | Pass 1 | Pass 2 (re-planned) |
|---|---|---|
| \|F\| | 6.057e-28 | 1.354e-26, converged true |
| Steps | 1082 | 1223 |
| Seconds (row) | 3515 | 20803 |
| Row peak RSS | 3.78 GB | 8.19 GB |
| Delta (lo, with 2.7733107040822076) | -1.1730491099462727e-16 | -1.1730491099401159e-16 |
Pass 2 calls: call 1 3923.7 s (lam 1, |dz| 5.7e-18, dDelta +3.2e-28, \|F\| 4.8e-26 -> 2.4e-26); call 2 12916.6 s: the f64-Jacobian step found no decrease, the dd4 Jacobian was built (the retry, M > 128), then lam 1, |dz| 4.4e-18; the floor message "|F| 4.8e-26 -> 2.4e-26: below 1e-25 and no longer falling (the residual floor); stopping"; then the final evaluation (about 3960 s) gave the row's \|F\| 1.354e-26.
Delta(pass 2) - Delta(pass 1) = +6.16e-28; dDelta_est +9.4e-28 (an estimator); dDelta/dF max 2.1e+02. Delta(512) - Delta(384, dh370 pass 2: -1.135225440361617e-16) = -3.782e-18. The start-plan row (|F| and Delta from 11:xx of 2026-12-10, -1.1730491099462796e-16) and pass 1 agree to 7e-29.
The 3x call: not halvings (a trial is one residual evaluation, max_halvings 10) but the dd4 retry, a second Jacobian with a double-double base. Stack sample at 15:24 UTC: only Dtn<Neon,4> frames, no Fun (f64) frames; desk/sample55949_call2_1524.txt.
Blind interval: with run_point.py stopped (SIGSTOP, so that watch_pid.py could hold the limit), nothing read the lift's pipe and nothing reaped it. The log stayed dark from 15:25 UTC (the swap), so call 2's end at 15:33 UTC and the row at 16:39 UTC went unseen; my 16:27 UTC remark that call 2 was still running was wrong, it was in the final evaluation, the chain's kill left a zombie that run_point never reaped, and D 3.35 n95 started at 17:28 UTC, 49 min late. Found at 17:27 UTC by ps (state Z).
Prediction misses: pass 2 steps 1223 vs 1260 (ok); call time 3924 s ok for call 1, call 2 12917 s vs 4000 (the dd4 retry, not predicted); |F| 1.4e-26 vs 2e-28 (floor 2.4e-26 on this plan: a floor-level row, above D 3.06875's 1.4e-29); row at 20803 s vs 15000; peak RSS 8.19 GB vs 4.5 (row; watcher peak 6.2 GB).
