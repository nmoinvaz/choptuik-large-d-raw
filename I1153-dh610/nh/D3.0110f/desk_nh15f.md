# Seed 3.0110r on its full replan: forecasts, written 2026-12-13 03:11 UTC 13 Dec 2026, before any run

Order (t5, 03:10 UTC): `pilot.py nh3110r --replan --replan_all --tol_step 1e-32 --hmax 0.05 --tol 1e-26 --floor_cut 10 --it_max 8 --tag nh3110f --threads 10`, beside junk A. Then seeds 2 and 3 go to mm5, then 3.010875 is built from the three on their plans (new dir D3.010875f), then the pilot (no --junk) and `--replan --replan_all` at the converged point.
Code: rev 82a1c9cf in `~/Source/choptuik-1153-nhf` (a second worktree, so the junk chain's A and B keep running pilot.py at fcf6368e; t5's "between processes" cannot be met in the walk worktree, which the chain uses).

## Plan-only checks (`--it_max 0`, 4 threads at nice 10, `check/all` and `check/ctl`)
1. `--replan --replan_all`: the line "every segment replanned" gives 2531 -> 4584 with [0.0025, 0.005] 91 -> 364 and the outer three 81, 80, 80 -> 339, 336, 336: exact P 0.8, total within 5 steps P 0.97. Start |F| 6.40e-7 (6.30e-7 to 6.50e-7; t5's Mac 6.40e-7, mm5 6.399e-7).
2. The control `--replan` alone: [0.0025, 0.005] keeps 91, start |F| 8.76e-28 (1e-28 to 1e-27): P 0.8.
3. Time per check 6 min (3 to 15).

## The solve (10 threads beside junk A)
4. Calls: |F| 6.40e-7 -> 4e-12 (1e-12 to 1e-11) -> 4e-22 (1e-23 to 1e-21) -> 1e-27 (1e-28 to 1e-26); mm5's went 6.4e-7 -> 4.0e-12 -> 3.5e-22 -> 1.1e-27. Converged (|F| < 1e-26 or the floor rule) at call 3: P 0.7; at call 4: 0.25; later or stopped 0.05.
5. Delta within 1e-12 of mm5's 2.080300593658387: P 0.85; within 1e-14: P 0.5 (dh610's arithmetic is the same multidouble; the f64 kernel differs by platform).
6. Time per call. Alone, 4584 steps against the 1858 of the 3.010875 calls (1274 s at 10 threads): 3100 s. Beside junk A at 10 threads each: 4600 s (3600 to 6000). Three calls and the end: 3.9 h (3.0 to 5.2 h). t5's 2350 s is the Mac's.
7. Memory: the dense f64 Jacobian at M 320 (n 28161) is 6.3 GB, with its LU 12.7 GB; peak 16 GB (13 to 22). With junk A (M 384, about 20 GB) the sum is under 45 GB: P 0.9.

## Plan-only checks scored (03:27 UTC; unit i1153nhf0, rev 82a1c9cf, 4 threads, nice 10; `check/all.out`, `check/ctl.out`)
1. `--replan --replan_all`: "every segment replanned: [3, 4, 9, 17, 37, 91, 1766, 65, 40, 33, 30, 25, 30, 26, 29, 36, 49, 81, 80, 80] -> [5, 10, 20, 43, 102, 364, 2013, 86, 79, 66, 63, 62, 92, 102, 118, 147, 201, 339, 336, 336] (2531 -> 4584)": **equal to t5's line** (91 -> 364, outer three 339, 336, 336, total 4584): hit. Start |F| 6.40e-07 (forecast 6.30e-7 to 6.50e-7): hit. Delta 2.0803005935357233670897. 445 s (forecast 6 min, 3 to 15: hit).
2. Control `--replan` alone: replans the valley segment only (1766 -> 2013), start |F| **8.76e-28** (forecast 1e-28 to 1e-27: hit; t5's 8.76e-28). 446 s.
The solve (unit i1153nhf1, 10 threads, `run_f3110.sh`) started 03:27 UTC beside junk C and nullvec step 10 (both still in their column phase), so the call times above are for three 10-thread jobs on 20 threads.

## Call 1 scored, call 2 forecast (read from the log at 05:19:50 UTC 13 Dec)
Call 1 (03:33:55 to 05:19:34, 6339 s, 10 threads; nullvec step 10 beside it until 04:41:39, junk C from 04:41:40): |F| 6.40e-07 -> **3.35e-12**, lam 1, dDelta +1.23e-10, Delta 2.0803005936583903 (mm5's re-solve 2.080300593658387: 3.3e-15 apart, so far inside 1e-12 and 1e-14 as well). Forecast 4e-12: hit. Time forecast 4600 s: **miss**, 6339 s (J+LU 6157 s, then 182 s for the new state). The slowdown beside one 10-thread job was 2.0x, not the 1.4x assumed; the first 67 min had nullvec's memory-heavy Jacobian beside it.

Call 2 (05:19:34, beside junk C until it ends about 06:04, then alone; 10 threads): |F| after **3e-22 (1e-23 to 1e-21)** (mm5's 3.5e-22); lam 1 P 0.95. Ends about 06:32 (06:15 to 07:00): the first 45 min at the 2.0x rate (0.46 of a 3100 s call), the rest alone.
Call 3: |F| about 1e-27 (below the 1e-26 stop) P 0.75, ends about 07:24 (06:55 to 08:00). Converged at call 3 P 0.75; one more call P 0.2.
Final Delta within 1e-14 of mm5's 2.080300593658387 P 0.8 (its call 1 distance is already 3.3e-15).

## Call 2 scored, call 3 forecast (read from the log at 06:54 UTC 13 Dec)
Call 2 (05:19:34 to 06:53:55, 5661 s; Newton t 5644 s, new state 17 s, so the second state costs 17 s against 182 s for the first, whose plan was new): |F| 3.35e-12 -> **3.45e-22**, lam 1, dDelta -3.39e-15, Delta 2.0803005936583872 (mm5's 2.080300593658387: equal to 2e-16). Forecast 3e-22: hit. Time: ends 06:32 forecast, 06:54 actual: **miss** by 22 min. C ran beside it to 06:49:04 at the two-job rate, so the call took 5661 s against 3100 s alone: 1.8x.
Call 3 (06:54, beside the main build i1153mainbuild, 8 jobs at nice 10, until about 07:30, then the 4-thread plan-only acceptance until about 07:45, then alone): |F| about 1e-27 (1e-28 to 1e-26; mm5's 1.1e-27) P 0.75; below the 1e-26 stop P 0.8. Ends 08:00 (07:30 to 08:40). Converged at call 3 P 0.75; one more call P 0.2.
Final Delta within 1e-14 of mm5's 2.080300593658387 P 0.9 (call 2 already equals it to 2e-16).

## Call 3 scored and the run scored (read from the log at 07:27 UTC 13 Dec)
Call 3 (06:53:55 to 07:27:00, Newton t 1969 s, new state 16 s): |F| 3.45e-22 -> **4.55e-28** (< 1e-26: no call 4), lam 1, dDelta +1.18e-24. Forecast about 1e-27 (1e-28 to 1e-26): hit; below the stop P 0.8: hit. Ends 08:00 (07:30 to 08:40): **miss on the early side**, 07:27. The main build (8 jobs, nice 10) ran beside it from 06:49:24, and it hardly slowed it.
The run: converged, reason tol, 3 steps, 14421 s (03:33:55 to 07:27:09). The converged state's own plan has 2016 tilted steps, 2013 used.
t5's three checks: (1) the "every segment replanned" line reads 2531 -> 4584, [0.0025, 0.005] 91 -> 364, outer three 81, 80, 80 -> 339, 336, 336: equal to t5's, **pass**; (2) |F| 4.55e-28 < 1e-26, **pass** (mm5's 1.1e-27); (3) Delta 2.0803005936583870839 against mm5's re-solve 2.080300593658387, equal to 1e-15 (the limit was 1e-12), **pass**. Forecasts: Delta within 1e-14 of mm5's: hit. Converged at call 3: hit. |F| series 6.40e-07, 3.35e-12, 3.45e-22, 4.55e-28 against mm5's 6.4e-7, 4.0e-12, 3.5e-22, 1.1e-27.
Time per call at 10 threads: 6157 s (call 1, beside nullvec step 10 and C), 5644 s (call 2, beside C until 06:49), **1969 s** (call 3, with only the nice-10 build beside it). So a call alone is about 2000 s, not the 3100 s I assumed, and a second 10-thread job slows it 2.9x to 3.1x: two such jobs beside each other on this machine take longer than one after the other (2x). The 2.0x and 1.8x figures I scored above were against the wrong baseline. Caveat: call 3 is not a clean alone run; the build (8 jobs at nice 10) was beside it, mostly compiling.
sha256 of `nh3110f_D3.0110_M320.npz`: 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45.
