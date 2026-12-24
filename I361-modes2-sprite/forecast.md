# forecast (written 2026-12-24 18:40 UTC, before the larger runs; scored at the end)

Sizes: block (J, M) = j <= J, odd |mu| <= M, two fields (h, k): n = 2 (J+1) (M+1).
(20,11) n=504; (40,21) n=1804; (60,31) n=3904; (80,41) n=6804 (11 MB, 58 MB, 244 MB, 740 MB complex128).
Memory: dense eig needs about 3 copies: (80,41) about 2.3 GB, under the 4 GB cap. (100,51) would need 7 GB: not run here.
Time (4 BLAS threads, measured at (60,31)): build 22 s, eigvals 59 s; (80,41) predicted 6 min.

Prediction 1: 0, 1, 2 are found with error below 1e-8 at (40,21) and above; the next eigenvalue in the strip has Re near -1.27.
Prediction 2: the strip |Im| <= omega holds exactly three eigenvalues with Re >= -0.1 at every size >= (40,21).
Prediction 3: (20,11) is too coarse and shows a false eigenvalue near Re -0.33 (seen in the first run: it was).
Prediction 4: float64 loses about 5 to 7 digits on the three modes (eigenvalue condition 4e3 to 2e5), so errors of 1e-10 on 0.
Prediction 5 (what would make the method fail): the block's resolvent on the strip boundary is 1e7 (seen), so a bound
by Gershgorin or the numerical range in any diagonal scaling cannot work. A rigorous count needs the modes with
Re > -3 split off first (the rest has resolvent about 50 in the scaled l2 norm).
Periodic images of the three modes sit at 2 i omega m inside the block: they must be ignored, they are not in the strip.

# scoring (written 2026-12-24 after the runs; the first block above was written before the (40,21) to (80,41) runs, after the first (20,11) test)

| forecast | result | scored |
|---|---|---|
| Hill block times: (60,31) build 22 s, eig 59 s | build 1 s (the theta form replaced the matrix products), eig 36 s | better |
| (80,41) in 6 min, 2.3 GB | build 6 s, eigvals 626 s = 10.4 min; memory stayed under 4 GB | time 1.7x too low |
| 0, 1, 2 to 1e-8 at (40,21) and above | 6.0e-10, 7.2e-11, 1.6e-12 (40,21); 7.7e-10, 4.0e-11, 1.5e-11 (60,31); 7.3e-10, 1.7e-10, 2.1e-11 (80,41) | right |
| next eigenvalue near Re -1.27 | -1.270057 +- 3.415809 i at (40,21); same to 6 digits at (60,31), (80,41) | right |
| exactly three in the strip at every size from (40,21) | 3, 3, 3 | right |
| (20,11) shows a false mode near -0.33 | -0.3290 +- 3.8073 i, exit 1 | right (seen in the first run before this file) |
| float64 loses 5 to 7 digits on the modes (cond 2e5 to 4e3) | cond 2.2e5, 4.8e4, 4.4e3; errors 7e-10, 7e-11, 2e-12 | right |
| resolvent of the block on the line about 1e7 | smallest singular value 4e-7 (0, 1 modes), 9e-8 at Im = omega; after the group Re > -3 is split off: 2e-2 (20,11), 1.8e-3 (40,21) | right |
| a Gershgorin or numerical range bound cannot work | numerical abscissa +9.1 of the scaled operator, top eigenvalue 6e4 of the deflated symmetric part | right |
| (not forecast) the monodromy in theta | no forecast was written for it; its first runs (J = 24, 40, 60) failed for the three reasons of section 6: the modes are cut, the Taylor bound too coarse, the harmonic cut allowance | not scored |
| (not forecast) the inertia certificate without the exact modes | |X| = 8e13: it cannot work, the change of M would have to be below 1e-17 | learned |
