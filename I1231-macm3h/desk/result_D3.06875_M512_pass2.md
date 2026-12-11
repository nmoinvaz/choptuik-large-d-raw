# Result: D 3.06875 at M 512, pass 2 (re-planned), the tool's row (2026-12-11 09:52 UTC)
First run 23:41-07:41 UTC (log desk/D3.06875_M512_pass2.log), resume 07:43-09:52 UTC (log desk/D3.06875_M512_pass2_resume.log, tag lift1231p, --it_max=1). Rows: out/lift_D3.06875_M512_pass2_points.jsonl, "pass 1" and "pass 2 (re-planned)".
| Quantity | Row |
|---|---|
| Pass 1 | |F| 8.94e-28, 1672 steps, 5301.6 s, 4055 MB, Delta 2.610334178842134 + 7.910666087049872e-17 |
| Pass 2 (re-planned) | |F| 1.352e-29, converged true, 2348 steps, row seconds 7616.7 (the resumed call), 4031 MB row maxrss, tail_c 1.1e-75, tail_h 6.7e-92 |
| Delta | 2.610334178842134 + 7.910666087049957e-17 (the change from pass 1: +8.5e-31) |
| Delta(512) - Delta(384) | -1.6985e-15 (dh370's M 384 row: 2.6103341788421357 + 1.2997158362655454e-18); the M 512 start-plan row of macm3g and dh370b's M 512 pass 1 give the same Delta to 1e-30 |
First run, pass 2 calls: 7589 s (lam 1, start 2.7e-20), 7250 s (lam 1, start 4.9e-28), 7612 s (lam 1, start 6.3e-28 at its end; the tool printed "below 1e-25 and no longer falling (the residual floor); stopping" at about 07:24 UTC), then my watcher killed the lift at 07:41:04 UTC, peak 6.15 GB. The checkpoint after call 3 holds |F| 1.4e-29.
The 17 min after "stopping": the state after call 3 was checkpointed at |F| 1.4e-29; the tool then did a final Newton evaluation at it (the resume shows it: "Newton call 1 of at most 1", |F| 1.35e-29 converged, last |dz| 1.6e-25, t 7516.6 s, one full Jacobian, factor and solve at 2348 steps) and wrote the pass 2 row after it. So the end of a pass costs one more call after the floor message: an M 512 deadline needs (calls + 1) x about 7600 s, here 4 x 7600 = 30500 s of pass 2 plus pass 1's 5300 s.
Misses of my predictions: steps 2348 against 1133 (the re-plan on the state's own plan adds steps, 1672 -> 2348 here), calls 7250-7612 s against 3000, floor 5-6e-28 and finally 1.4e-29 against 2.1e-26 (the node-0 floor is not seen on this plan), wall to row 30,400 s of computation (29,000 s to the kill plus the 7620 s resume) against 12000.
