# The box [1/198, 1/173] of e = 1/(D - 2), D 175 to 200: forecast before the samples, 2026-12-25 14:35 UTC

N = 61, dN 170, K 10, J 76, M 31, M2 141, d1 28, Jc 130, Mc 71, rho 41/1024. From logs/b5-bprobe.log: the ellipse bounds are
finite up to R = 10 (B 2.63e10); with the near column 0.9076 of the D = 175 point the box gives 0.9626 at N 61 (0.9708 at
N 57, 0.9917 at N 49).

| quantity | forecast |
|---|---|
| Z on the box | 0.963 +- 0.008 (the near columns; the high harmonics about 0.949, high powers 0.739) |
| X'F on the box | 2e-14 (x/ 2) |
| C | 9.5e9 (x/ 1.5) |
| r | 1.1e-12 (x/ 2): the join closes |
| Delta(175) | 1.702296195606 +- 5e-13 |
| Delta(200) | 1.695088752462 +- 5e-13, one solution with range 4 at e = 1/198 |
| a sample | 65 +- 15 min, 4.3 GB; 65 samples on 8 processes: 8 to 10 h |

tau at the middle node with dN 170 (logs/b5-tau.log, XA 6.3e5 assumed): tau 2.1e-4 (rounding), tau_F 8.7e-21. dN 170 kept.
Start 14:38 UTC on 8 processes. Stop rule in runner5.py: a sample with Z over 0.99, over 7800 s, or a nonzero exit.
