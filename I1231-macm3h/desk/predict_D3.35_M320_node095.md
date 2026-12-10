# Prediction: D 3.35 at M 320 with a node at 0.95 (written 2026-12-10 23:42 UTC, before the run; order of t5 23:42 UTC)
Recipe of I1231-macm3f (D 3.175 M 320 n95): from inputs/lift1231_D3.3500_M256.npz, --nodes=0.0025,0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95 --renode_h=0.001 --kc=100 --ks=600 --jac=f64, 8 threads, tag lift1231r, full two-pass, accept 1e-25, floor 0.1. Stop rules unchanged: wall 2x pred, 12 GB, a call above 1e-25 cutting under 10x. Starts after items 4 and 5 (chain2.sh).
Premise from the stalled run (desk/result_D3.35_M320.md): block 15 holds 3.5e-8, tail_h 3.4e-8, call 1 lam 0.125.
- Stall risk: 20% (a block-15 floor near 3e-8 repeating with the node; at D 3.175 the node gave lam 1 and 1.6e-16 after call 1). If it stalls, I report it and propose nothing further.
- Start |F| 3e-8 (1e-8 to 1e-7), L about 21700, steps about 1000 (900-1200); call 1 lam 1 (75%), |F| after call 1 below 1e-14 (70%).
- Pass 1: 2 calls of about 700 s (550-900); pass 2: 2 calls of about 350 s (300-450), about 540 steps; row at about 2800 s (2000-4000); limit 2x = 5600 s....
- Row |F| 1e-28 (3e-29 to 2e-27); at most 1e-25 (80%).
- Delta(320) - Delta(256) about -2e-15 (-1e-14 to -1e-16): D 3.175's was -1.9e-15; err today 7.9e-16 is the size of the step to be expected.
- Pivots min above 1e-6 (80%). Peak RSS 2.9 GB (2.5-3.5).
