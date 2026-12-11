# kfs_M256_kf230.npz f64 step, directional derivative and line search

18:58:35 kf_step kfs_M256_kf230.npz: M 256, kfreeze 230, threads 2, hp rev 50a92af3, HP_DENSE_M_MAX None
19:00:32 1. f64 step (117 s): max|F| 2.4269e+01, |F|_2 9.3036e+01, |dz|_2 4.4389e-08, max|dz| 3.75163e-09 at index 930, pivots nan..nan
19:00:32 2. p1 energy of dz 1.5257e-18; shares: k >= 0.9 M 0.0740; 0.8-0.9 M 0.1165; within 10% of the cutoff 230 (0.9 kf..kf) 0.1160; above kf 7.40e-02
19:00:32    field shares of dz's energy by k/M [0,.5) [.5,.8) [.8,.9) [.9,1]: p1 0.042 0.038 0.012 0.007; c0 0.031 0.032 0.014 0.012; p 0.164 0.090 0.018 0.019; m 0.117 0.068 0.029 0.024; a 0.057 0.040 0.017 0.018; c 0.075 0.046 0.014 0.016; m_h 0.000 0.000 0.000 0.000; a_h 0.000 0.000 0.000 0.000
19:00:32    blocks holding most of dz's energy: node0.c 0.152, node0.p 0.146, node1.p 0.144, node0.m 0.141, node0.a 0.132
19:01:56 3. jvp cut=True (83 s): |F + J dz|_2 / |F|_2 1.0000e+00, max|F + J dz| 2.4269e+01; directional derivative F.(J dz) / (-|F|^2) = 0.000000
19:01:56    per block |F_b + (J dz)_b| / |F_b|: 0:1 1:1 2:1 3:1 4:1 5:1 6:1 7:1 8:1 9:1 10:1 11:1 12:1 13:1 14:1 15:1 16:1 17:1 18:1 19:1 20:1 21:1 phase:2.57e+06
19:02:48 3. jvp cut=False (53 s): |F + J dz|_2 / |F|_2 1.0000e+00, max|F + J dz| 2.4269e+01; directional derivative F.(J dz) / (-|F|^2) = 0.000000
19:02:48    per block |F_b + (J dz)_b| / |F_b|: 0:1 1:1 2:1 3:1 4:1 5:1 6:1 7:1 8:1 9:1 10:1 11:1 12:1 13:1 14:1 15:1 16:1 17:1 18:1 19:1 20:1 21:1 phase:2.57e+06
19:03:28 4. jvp with the freeze on and off, along dz: rows that differ 256, outside the horizon block's p rows 0; max|dz p1 above kf| 1.58e-10; largest difference in those rows 7.352e-10 (frozen 7.352e-10, unfrozen 0.000e+00)
19:03:41 5. lam 2^-0: |F|_2 9.3036e+01 (1.0000 of 9.3036e+01; Armijo not met), max|F| 2.4269e+01; per block max: 0:0.00086 1:0.00093 2:0.0029 3:0.0026 4:0.0033 5:0.0044 6:0.01 7:0.0022 8:0.00062 9:0.00015 10:6.3e-05 11:8.8e-05 12:9.5e-05 13:0.00016 14:0.00016 15:0.00021 16:0.00021 17:0.00025 18:0.00023 19:0.00013 20:5.9e-05 21:24
19:03:54 5. lam 2^-1: |F|_2 9.3036e+01 (1.0000 of 9.3036e+01; Armijo not met), max|F| 2.4269e+01; per block max: 0:0.00086 1:0.00093 2:0.0029 3:0.0026 4:0.0033 5:0.0044 6:0.01 7:0.0022 8:0.00062 9:0.00015 10:6.3e-05 11:8.8e-05 12:9.5e-05 13:0.00016 14:0.00016 15:0.00021 16:0.00021 17:0.00025 18:0.00023 19:0.00013 20:5.9e-05 21:24
19:04:07    best lam 1: frozen |F|_2 9.3036e+01; unfrozen at that point: |F|_2 5.1162e-02, max|F| 1.0204e-02 (block 6); unfrozen horizon p rows max 1.5014e-05; their harmonics above kf: 1.111e-07
19:04:07 done (332 s)
