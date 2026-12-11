# Prediction: D 3.35 at M 320, resume from the n95 checkpoint with kc 200 (written 2026-12-11 17:50 UTC, before the run; order of t5 17:5x UTC)
Start: inputs/lift1231r_p1_D3.3500_M320_ckpt_stopped.npz (16 nodes with 0.95, kc 100, ks 600, \|F\| 4.16e-9 after 2 calls). Run: tag lift1231r2, --kc=200 --ks=600, the same 16 nodes, --jac=f64, 8 threads, full two-pass, accept 1e-25, floor 0.1, cap 6 h (PRED 10800 s, limit 21600 s). Stop rules unchanged; pilot = call 1: if block 0's max \|F\| after call 1 is not below 1e-14, stop and report tail_c and block 0 by harmonic.
Reasoning: the state was solved for the kc 100 equations, so at kc 200 the start residual is the kc-100 truncation error T(200) - T(100), about the size of tail_c at kc 100 (9.5e-9), mostly in block 0; the centre tail at kc 200 itself is far smaller. The Newton step with the f64 Jacobian then converges as at D 3.175 (lam 1, 1.6e-16 after call 1 from 3e-8).
- tail_c at kc 200 at the start: 1e-20 (1e-40 to 1e-12); tail_h unchanged, below 1e-100.
- Start \|F\| (max over blocks, block 0): 6e-9 (1e-9 to 3e-8); block 0 holds more than 99% of it.
- Call 1: lam 1 (85%); \|F\| after call 1 (and block 0's max) 1e-15 (1e-17 to 1e-13); below 1e-14 in 70%. Pilot passes in 70%.
- Call 1 time 800 s (600-1300): the centre series order doubles, 569 s at kc 100. Peak RSS 2.9 GB (2.5-3.5).
- Pass 1 to tol1 1e-14: 1 call plus its check, about 1700 s (1200-3000); pass 2 re-planned, about 3 calls of 500 s, row at about 5000 s (3000-9000); row \|F\| 1e-28 (3e-29 to 1e-26), at most 1e-25 in 80%.
- Delta(320) - Delta(256) about -2e-15 (-1e-14 to -1e-16), as for D 3.175 (-1.9e-15).
- Risk that block 0 stays above 1e-14 after call 1 (pilot fails): 30%.

## Measured before the launch (2026-12-11 17:51 UTC; not a forecast): the checkpoint evaluated at kc 200 on its old plan, tools/block_content.py on a copy with meta kc 200 (desk/block_content_D3.35_M320_kc200_start.txt)
\|F\| 7.47e-10, all in block 0 (p 6.7e-10, m 7.5e-10 at harmonic 83, a 7.0e-10, c 4.9e-13); every other block 3.3e-18 or less; tail_c 5.4e-15 (kc 100: 9.5e-9), tail_h 3.7e-175. Against the forecasts: start \|F\| 6e-9 forecast, 7.5e-10 measured (inside the interval); tail_c 1e-20 forecast, 5.4e-15 measured (inside the interval, 5 decades above the point).
Consequence for the run: a centre tail of 5.4e-15 bounds block 0 below at about that size, so pass 1 (tol1 1e-14) can end, and the pilot threshold (block 0 below 1e-14) is met only if Newton reaches that floor. Pass 2's 1e-25 needs a smaller tail. Two points (kc 100: 9.5e-9, kc 200: 5.4e-15) give 6.3 decades per 100 terms if geometric; 1e-28 would then need kc of about 420.
