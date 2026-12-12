# desk/forecast_call2_D3.04335_M512: Newton call 2 of the M 512 solve (written 2026-12-11 09:30 UTC, before call 2 ends; call 2 started 09:29:08, ends about 16:37)

Basis: mm5's D 3.04315 M 512: |F| after calls 1 to 4 3.48e-12, 2.43e-21, 1.09e-27, 2.21e-28 (cut 1.4e9 at call 2); my M 384: 3.26e-9, 1.72e-18, 2.06e-28
(cuts 1.9e9, 8.4e9); mm5's Delta after call 1 2.4315907417838130, Delta(512) - Delta(384) after call 1 -1.78e-13, converged -9.044e-13 (-9.06e-13 in t5's figure
for the same row); mine after call 1 -1.748e-13 at |F| 3.28e-12, the same start as mm5's to 2 percent.

Forecast for the row printed at the end of call 2 (state 2):
1. |F| 2.5e-21 (1e-23 to 1e-19). A cut of 1.3e9 as mm5's call 2 (the Newton convergence from 3.3e-12 is quadratic-like: mm5's max|dz| after call 2 was 2.4e-9).
2. Delta(call 2) - Delta(384) = -8.65e-13 (-7.5e-13 to -1.0e-12). Basis: mm5's -9.044e-13 x 0.956 (the ratio of the plain M 320 -> 384 changes at D 3.04335 and D 3.04315,
   -9.636e-11 and -1.008e-10). The step of call 2 is about -6.9e-13 (call 1 was -1.75e-13); call 3 after it should move Delta by under 1e-18.
   Delta(384) = 2.4332179889888022966582918131218386273683575214737, so Delta(call 2) = 2.43321798898880143 (2.43321798898880154 to 2.43321798898880129).
   This is a change between resolution levels, not an error bar.
3. max|dz| of call 2: 1e-9 (1e-10 to 1e-8). lam 1 (no line-search cut), 85 percent; a pivot collapse 10 percent.
4. Wall of call 2: 25.7 ks (22 to 29), from call 1 (its time was all in the 8 residual evaluations; same plan, same size). Ends about 16:37 UTC (range 15:30 to 17:30).
5. Calls in all: 4 (3 to 5), as before (floor at call 4 on mm5's pattern; mine at M 384 stopped at call 3).

Resume plan (t5, 09:29 UTC): when call 2's state row is out and its checkpoint is on disk, stop the unit, resume the same command (tools/run_stage_resume.sh,
the same seed, the same flags, --replan, tag pilot) under CAP 57600 s (2 calls of 25.7 ks plus 2 h, rounded). Check the checkpoint's time and size first
(it is 999910 bytes, 01:29 local = 09:29 UTC after call 1), and that the resume prints "resuming from the checkpoint after N steps" and a state row with |F| equal to the checkpoint's.

## RESULT of call 2 (state 2 at 16:36:07 UTC)
| item | forecast | measured |
|---|---|---|
| \|F\| after call 2 | 2.5e-21 (1e-23 to 1e-19) | 1.7067e-21: hit, cut 1.9e9 from 3.28e-12 |
| Delta(call 2) - Delta(384) | -8.65e-13 (-7.5e-13 to -1.0e-12) | -8.5776e-13: hit (Delta 2.4332179889879445332615026133984265556230225719693); mm5's converged -9.044e-13 at D 3.04315 |
| max\|dz\| | 1e-9 (1e-10 to 1e-8) | 2.23e-9: hit; lam 1, min pivot 4.27e-5 (no collapse) |
| wall of call 2 | 25.7 ks (22 to 29), end 16:37 (15:30 to 17:30) | 25555.6 s (t of the call), end 16:36:07: hit |
| peak RSS | (call 1 figure 3.5 GB) | pilot 5254 MB in its row (rss_mb), sampler 3.56 GB |
The change Delta(call 2) - Delta(384) is a change between resolution levels, not an error bar; the run has not converged (call 3 is the one that decides).

Resume (t5's order): checkpoint pilot_D3.043350_M512_ckpt.npz 1000006 bytes, mtime 16:36:07 UTC (= the state 2 row), sha256 9200a534d10e29a2049fddc3f5b5bcb5d283cc78ed103a12d570a5ad17f2e18e,
copy kept in the scratchpad. Unit i1231d-s512b stopped 16:36:52 (36 s into call 3, which was lost); no processes left. Resumed 16:36:57 UTC as unit i1231d-s512r:
tools/run_stage_resume.sh, same seed2 file, same flags, --replan, CAP 57600 s (ends 08:36:57 UTC 12 Dec). stdout.log: "resuming from the checkpoint after 2 steps".
The first run's run.log is untouched; the resume writes run_resume.log.

## Forecast for call 3 (written 2026-12-11 16:38 UTC, before it ends; call 3 started 16:36:57, ends about 00:00 UTC 12 Dec)
t5's (16:4x, restated by t5): |F| at the floor. (The quadratic rate c = 1.7e-21/(3.28e-12)^2 = 160 would reach about 5e-40 without a floor; that is not t5's forecast.) Expect max|dz| about 1e-20 or less,
|dDelta| < 1e-20, Delta(512) - Delta(384) stays -8.578e-13 to the digits shown. Floor rule ends the run if the cut is under 10x with max|dz| <= 1e-12; else call 4 is the floor check.

Mine, from the floors seen: mm5 D 3.04315 M 512 |F| after calls 3 and 4 1.09e-27 and 2.21e-28 (cut 5, floor rule at call 4); my M 384 1.72e-18 -> 2.43e-29 (cut 7e10, ended at call 3);
so the dd evaluation floor is 1e-29 to 1e-27 and quadratic convergence stops there, not at 5e-40.
1. |F| after call 3: 5e-28 (1e-29 to 1e-26), the floor, not 5e-40. The cut is above 10x (1.7e-21 to 5e-28), so the floor rule does NOT end the run at call 3 (75 percent); call 4 would be the floor check, ends about 07:30 UTC 12 Dec, inside the 08:36 cap by about 1 h (tight: 25.5 ks per call).
2. max|dz| of call 3: 1e-21 (1e-23 to 1e-17). Quadratic from the measured pair: dz_1 8.6e-3 -> dz_2 2.2e-9 is a constant 3e-5 (dz_2 = 3e-5 x dz_1^2), so dz_3 = 3e-5 x (2.2e-9)^2 = 1.5e-22; the floor, if reached, can make it larger (the step then is rounding noise), hence the upper range.
3. |dDelta| of call 3: 1e-20 (1e-23 to 1e-17). Delta(512) - Delta(384) stays -8.578e-13 at 4 digits (5 digits -8.5776e-13).
Where mine and t5's differ: the floor level (5e-28 against 5e-40) and so the call count (4 against 3). The measurement decides.

t5 agrees (hc after 16:4x): the floor is my 5e-28 (1e-29 to 1e-26), and call 4 as the floor check ends about 07:30 UTC 12 Dec.

## RESULT of call 3 (state 3 at 23:42:50 UTC 11 Dec)
| item | t5 | mine | measured |
|---|---|---|---|
| \|F\| after call 3 | at the floor | 5e-28 (1e-29 to 1e-26) | 4.2015e-28: both hit; cut 4.1e6 from 1.7067e-21 |
| max\|dz\| | 1e-20 or less | 1e-21 (1e-23 to 1e-17) | 2.637e-19: t5 missed (26x over), mine inside the range, 260x over the central; lam 1, min pivot 4.27e-5 |
| \|dDelta\| | under 1e-20 | 1e-20 (1e-23 to 1e-17) | -3.4355e-23: both hit |
| wall of call 3 | | 25.5 ks (about 00:00 UTC) | 25473.1 s call, ended 23:42:50: hit (a call from the resume: 16:36:57 + 25.5 ks) |
Delta after call 3 = 2.4332179889879445332614682581099220504280844950169; Delta(call 3) - Delta(call 2) = -3.4355e-23;
Delta(512) - Delta(384) = -8.57763396823555011916577e-13 (call 2: -8.577633967891997e-13). This is a change between resolution levels, not an error bar.
The floor rule does not end the run: the cut is 4e6 (above 10x). Call 4 is the floor check. Checkpoint 1000098 bytes, 23:42:50 UTC, sha256 73ca91abc9791910...; RSS 3.5 GB (row).

Forecast for call 4 (written 23:4x UTC, call 4 ends about 06:48 UTC 12 Dec, cap 08:36:57):
1. |F| after call 4: 2e-28 (1e-28 to 1e-27), cut under 10x (85 percent): the floor rule ends the run at call 4. mm5's M 512 at D 3.04315 went 1.09e-27 -> 2.21e-28 (cut 5) on the same rule.
2. max|dz| of call 4: 3e-20 (1e-22 to 1e-18) (the call 3 value 2.6e-19 shrinks by the rounding-noise floor), under the 1e-12 guard.
3. |dDelta| of call 4: 1e-24 (1e-27 to 1e-22). Delta(512) - Delta(384) stays -8.5776339682e-13 to 10 digits.

## RESULT of call 4 and the run (state 4 at 06:48:01 UTC 12 Dec; run ended 06:48:27, rc 0, "floor, converged True")
| item | forecast (mine, written 23:4x UTC 11 Dec) | measured |
|---|---|---|
| \|F\| after call 4 | 2e-28 (1e-28 to 1e-27) | 8.9012e-29: just below the range (0.9x of its lower end), cut 4.72 |
| floor rule ends the run at call 4 | yes (85 percent) | yes: "|F| 4.2e-28 -> 8.9e-29: below 1e-20 and cut by less than 10: the residual floor"; max\|dz\| 2.02e-25 within the 1e-12 guard |
| max\|dz\| of call 4 | 3e-20 (1e-22 to 1e-18) | 2.0202e-25: miss, 1.2e5 below the central and 500x below the range |
| \|dDelta\| of call 4 | 1e-24 (1e-27 to 1e-22) | +4.908e-31 (call 4 minus call 3 by the Delta strings +4.930e-31): miss, below the range; lam 0.5 (a line-search cut) |
| calls | 4 (3 to 5) | 4 |
| wall of call 4 | 25.5 ks (ends about 06:48) | 25446.4 s call; ended 06:48:01: hit |
Final state: Delta 2.4332179889879445332614682581104150884938476273952, |F| 8.90e-29; Delta(512) - Delta(384) = -8.57763396823555011423538874509894e-13
(call 2 -8.577633967891997e-13, call 3 -8.577633968235550119e-13: the change after call 2 is 3.4e-23, so the digits shown by call 2 hold to 10 digits).
This is a change between resolution levels, not an error bar. Whole run: 4 calls, 102598 s of wall from the first start (02:18:29 UTC 11 Dec) to the end (06:48:27 UTC 12 Dec), 28.5 h, including 36 s of call 3 lost at the stop and 30 s between the stop and the resume; the pilot's own clock restarted at the resume (wall_s 51457.8 s at state 2 in the first process, 51063.4 s at state 4 in the second; their sum 102521 s). t5's cap was 112000 s (twice the central 56000 s); 102.6 ks is 1.83x my central and 92 percent of the cap. Plain M 384 took 22586 s, so M 512 cost 4.5x. Peak RSS 5329 MB in the pilot's rows (call 4), 4.85 GB in the 30 s sampler (the 3.6 GB quoted earlier was a latest reading, not the peak).
State: out/s512/pilot_D3.043350_M512.npz (999774 bytes, sha256 692c6c28c0171f5243da9f4c96a8e4ca6b028678bb0313e5da9702482fe33acc).
