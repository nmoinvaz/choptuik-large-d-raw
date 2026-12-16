# I1295-mm5/sme_ab: mm5's forecast for t5 m411 (written 2026-12-16 19:25 UTC, before step 2; the files' sha256 prefixes match t5's list)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Terminal t56. Beside the walk pair W53 (lane B) and W54 (lane A), 10 threads each, started 18:05:24.
Steps 4 and 5 rows are forecast now and rescored when they run; any change after the first leg starts is disclosed here.

| Row | Forecast |
|---|---|
| Build "build checks pass" (step 2) | P 0.85. Failures I expect: a crates.io or GitHub fetch, or the patch not applying (P 0.05 each) |
| Build time, "build start" to "build end" | 48 min (40 to 65), against 43.1 min for venv-1294 (m381, idle machine); slower beside 20 busy threads, nice 10 |
| Build peak memory (/usr/bin/time -l max resident, the largest process) | 16 GB (12 to 22) |
| W53/W54 call 3 beside the build | +4% (0 to +12%) over call 1 (2,422.8 and 2,428.7 s); call 2 is read at 19:27 |
| Smoke (step 3) | "smoke PASS" P 0.85; both runs end rc 124 (the 240 s timeout) |
| Smoke on-run | prints "first SME dmat product", no "at most" line: P 0.9 |
| Smoke off-run | prints "SME dmat users at most 0", no "first SME dmat product": P 0.95 |
| Leg A (as built) per run | 2,800 s (2,450 to 3,200), both runs within 5% of each other: P 0.8 |
| Leg A against R4's calls on the old kernel (2,428.7 s, 2,441.7 s) | +15% (+5% to +25%); at least +10%: P 0.75 |
| Leg B against leg A | -2% (-9% to +4%); -10% or less on both: P 0.1; within 3% on both: P 0.6 |
| A/B bit compares | both rc 0 (same bits at cap 0 and cap 1 per the patch's own check): P 0.9; control rc 1: P 0.99 |
| Verdict | SME's D-products are not the main cause of the +21%: P 0.85 |

Reasoning for the leg rows: the lanes' calls on main's kernel run +21% over venv-1274's (t5); one bench step is one Newton call at the walk's layout. The D products by SME serialize
within a process, and the two processes share one unit, so contention can cost at most the SME share of the call. I have no measurement of that share; I put it at a few percent.
