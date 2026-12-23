# Forecast, written 2026-12-23 07:58 UTC, before the M = 3 adjoint runs (job > 10 min)

1. M = 1 check (adjoint vs n0_inner Rt at u* = 0.0081, zs = 1e-4): about 3-6 min, ||I+R~ difference|| < 1e-5.
2. M = 3 adjoint to z_end = 2e-5 at one u*: 30 to 90 min (M = 1 costs ~ 25 s to U = 1000; NY = 13, ~4x per field evaluation,
   U to 5e4). I will start with zend = 1e-4 (about 10 to 20 min) and extend only if the extrapolation in zs needs it.
3. Closing at M = 3: sup_s ||Theta(u*, s)|| (label-to-label kernel) between 1.5 and 8 (the flow's own ||I+R~|| = 1.62 at
   0.00855 is the lower end), so the amplification is a factor 2 to 5 over the identity of Groenwall's kernel at the
   perturbation, while e^G = 3.8 is a prefactor on a term of size ~1e-3.
4. Smallest ln n at which J1(3) closes at u* = 0.00855: between 75 and 90, set by G1 (eps-part ell_F, grows like n^-0.2) and G5
   (H2's pad), not by the flow. ell_F(M=3) is 10 to 1000 times the M = 1 value.

## Scored (2026-12-23, after the runs)

1. M = 1 check: 2 min, difference 2.1e-8: right on the value, time shorter than forecast.
2. M = 3 adjoint to z_end = 2e-5: 18 min per u* (forecast 30 to 90): too slow a guess. The five-point stencil made the steps larger.
3. Sigma = 1.51 to 1.62 (forecast 1.5 to 8): at the low end; it equals the flow's own gain, not a multiple of it.
4. Smallest ln n 68.75 to 73.5 (sampled to x5.77) (forecast 75 to 90): lower than forecast. ell_F(M=3) is 3.4x the M = 1 sampled value, not
   10 to 1000x (forecast wrong); G_1 at ln n = 82 is 2.7e-3 to 1.6e-2, the same size as at M = 1.
