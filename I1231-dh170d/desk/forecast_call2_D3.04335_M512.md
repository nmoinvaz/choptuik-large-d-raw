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
