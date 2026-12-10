# Prediction: D 3.1 M 512 pass 2 row (written 2026-12-10 20:08 UTC, before the run)
Start: inputs/lift1231_D3.1000_M512_ckpt.npz (dh370's pass 2 after two accepted steps, |F| 2.133e-28 in the phase row, blocks under 1.1e-29, 1269 steps, ks 250 = its own). The lift tool, --no_replan=1 (plan (1e-30, 0.05) from this state), --it_max=1, accept 1e-25, floor_ratio 0.1, f64 Jacobian, 8 threads, kernel 213ce8e13, tag lift1231m. One call and the LU refresh; stop once the points row exists.
- Row |F|: 1e-28 to 2.2e-28 (70%) (a linear phase row; its floor in dd at M 384 was 9.9e-29); converged true (95%): below accept 1e-25.
- Delta 2.7733107040822076 + Delta_lo -1.173049e-16 (to 1e-22, 90%); Delta(512) - Delta(384) = -3.8e-18 (dh370's M 384 row: Delta_lo -1.1352254e-16).
- Row seconds: 6000 (4500-8500): the call about 2.7e3 s (1269 steps x 512^2 x 6.6e-6 = 2200 s, plus line-search residuals) + the LU refresh about 2.7e3 s. Wall limit 2x = 12000 s (8 h not reached).
- Peak RSS 6 GB (5-8), limit 12 GB.
- Steps in the row: 1260-1280.
