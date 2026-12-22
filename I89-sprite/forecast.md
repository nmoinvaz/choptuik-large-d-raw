# Forecast (written before the Krawczyk runs; scored in REPORT.md)

Written 2026-12-22 12:53 UTC, after the pilot (arb at 420 bits: coefficient balls grow ~8x per order, so 420 bits is not
enough at ks 200; 1000 bits gives radii 1e-170; F at the stored z with ks 220, K 380 is 2.9e-69, the stored z being the
ks = 82 truncated system's solution).

| quantity | forecast |
|---|---|
| bits needed | 1000 (420 fails: ball radius 1e-20 at order 106) |
| largest C of TH (B, the largest |coefficient| of the last 20 orders) | horizon ~1e-37 (U, order ~200), centre ~1e-76 |
| rho (radius TH assumes) | horizon 1/1.5 = 0.67 (observed 1/1.14 = 0.88, plain abs-value majorant 0.45), centre 1.0 (observed 1.6) |
| x_l inside both | horizon yes (t_l = 0.51 < 0.67), centre yes (0.7 < 1.0); the abs-value majorant's 0.45 does NOT contain t_l |
| tail of F at ks 220, K 380 | ~1e-101 |
| time of one J over a box at ks 220, K 380 | 35 s; Krawczyk (3 passes) 3 min |
| ‖I - YJ‖ at r = 1e-30 | 1e-20 to 1e-24 |
| Krawczyk at r = 1e-30 | passes |
| width of Delta's enclosure | ~1e-95 |
| smallest sigma_min(L_k) over k <= ks | ~0.2 (near k = 25 to 30) |

## Second forecast (13:42 UTC, before the runs with the tail theorem; the TH-based runs above are scored in REPORT.md)

The tail hypothesis TH is replaced by a theorem (the series' explicit-ODE operator T; invariant ball of orders > K0). Horizon at the
solution, K0 = 320, the code's series as input: it closed in 3 steps, r_v 8.2e-151 (the 1000-bit rounding floor), r_t 1.3e-59, in 32 s.

| quantity | forecast |
|---|---|
| centre theorem at K0 = 520, P 4750, R2 0.76 | closes (Z_p about 0.7 from K0 = 60: 6.3, K0 = 200: 1.9), r_v about 1e-150, r_t below 1e-60 |
| J over a box of radius r: radius of J | about 1e161 r (1e125 r at ks 220, +0.36 decades per order) |
| largest r that passes | 1e-170 to 1e-190; run at r = 1e-200 |
| ‖I - YJ‖ at r = 1e-200 | 1e-40 |
| Delta's enclosure | width about 2e-150 (‖Y‖ 1e5 times the theorem's value tail 8e-151) |
| time of one Krawczyk pass | 10 to 15 min (series with tangents 1 min, centre theorem with 7 tangents at P 4750 several minutes) |
| x_l = 0.65 as the second place | the theorem closes (R/c_0 = 0.75); x_l = 0.75 cannot: the centre inverse needs R below 0.76 |
