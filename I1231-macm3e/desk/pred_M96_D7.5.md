# D 7.5 M 64 -> 96, dd, ks 600, node 0.9 added, kc 80, 4 threads (the pilot of group 1). Written 2026-12-10 13:37 UTC before the start.
Start: dh170b's converged M 64 state (|F| 1.0e-30, nodes 0.02..0.7, kc 60, ks 100). Nodes of the run: 0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.9 (last node of the start 0.7, so 0.9 is added; 0.8 is not).
dh170b's run on the same start and Jacobian without 0.9 (ks 200): pass 1 start 5.1e-12 -> 6.5e-20 in 2 calls; pass 2 ended at the 14-call limit at 8.9e-25 with a cut of 2.1 per call (13 s a call at 3 threads, x86).
The stop rule (a call cutting |F| by less than 10x while |F| > 1e-25) would have fired in their pass 2. Group stop: if call 1 does not cut |F| 10x, the group stops and I report.
- Re-node 0.7 -> 0.9 at M 64 (Taylor steps 0.001) completes: 90%. Call 1 cuts |F| by 10x or more: 85%.
- Every call cuts 10x or more down to 1e-25 and the lift converges: 60%. (Their residual was in the horizon block with the tail far below it; a node nearer the horizon cures the tail, I do not know it cures that.)
- If it converges: |F| 1e-30 to 6e-30 at the end; ratio_h at 0.9 about 0.4 (0.2 to 0.7); tail_h below 1e-100.
- Calls 6 to 8 in all, 12-25 s each at 4 threads on arm64; wall 150 s (80 to 400); limit 2x = 300 s; peak RSS below 1 GB.
- Delta(96) - Delta(64): below 2.3e-19 in size (dh170b's bound from the M 48 to 64 change): 70%; the value 1e-21 to 1e-19.

## Correction written 2026-12-10 13:41 UTC, before the resume
The first start (13:38 UTC) showed call 1 of pass 1 at 122 s (the dd exact Jacobian at M 96, 4 threads, arm64), against my 12-25 s a call from dh170b's x86 timings at 3 threads. My own M 128 dd calls took 120-140 s at 8 threads and 350 s at 4 (I1231-macm3d),
so the scale was in my data. I stopped it in call 2 (loss: that call; its checkpoint after call 1 is kept, tag lift1231e) and resume it. Call 1 of the first start: |F| 5.07e-12, lam 1, 122 s.
New wall prediction: 120 s a call at 4 threads (60-200 s; under a second lane 150-250 s); pass 1 two to three calls and pass 2 two to six: 8 calls, 1000 s (500 to 2000); limit 2x = 2000 s.
The other predictions above stand. The stop rule on the 10x cut is unchanged and is the one that ends the run if the cure fails.
