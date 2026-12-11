# pred_k11: kfreeze at M 512, D 3.0220 (#1217 order k11), written 15:12:58 UTC before the runs

## Step 1 (minutes): what exists, tests at M 192
- Dense f64 Jacobian: `newton_step(..., "f64", mixed={"block": False})` with `HP_DENSE_M_MAX >= M` in the environment (hpkernel reads it once). The dense path is the kernel's own (`newton_mixed(block=False)`: `jacobian_f64`, then `DDLu::factor_f64`, which takes the matrix by value, so no second copy). Memory at M 512: n = 43009, n^2 * 8 B = 14.8 GB plus the LU's work space; the machine has 48 GB; one run alone. The dense Jacobian is formed by the same columns as the block one (t_jac 173 s dense against 167 s block at M 192), so the f64 step at M 512 takes about as long as before (3300..3700 s) plus a dense LU of about 3 min.
- kfreeze: the chart reads `meta['kfreeze']` (pilot.Chart -> make_solver(kfreeze=...)). Change: 4 lines in `tools/weak_dir.py` (`--dense`, `--kfreeze K`, the log line). No change to the kernel or to hp.
- Tests at M 192 (`tools/run_k11_dense_test.sh`, `out/weak/k11_test_T*`): T1 dense, no kfreeze: sigma_1..4 2.241e-7, 2.267e-7, 3.508e-7, 3.546e-7, the block run's (k7 pilot) to 4 digits. T2 kfreeze 172 (0.9 M): |F|_2 2.78e-2 -> 40, sigma_1..4 7.0e-11, 1.09e-10, 3.4e-9, 4.2e-9, x_1 centre odd with median k 155 (the block run: 185). T3 kfreeze 40, the control: |F|_2 1.2e3, sigma_1 5.1e-12, x_1 median k 17. So kfreeze acts (the control fires: |F| and sigma change) and the weakest centre vectors move with the cutoff to about 0.9 kfreeze, with sigma much smaller than without it.
- Caveat: the states have p1 harmonics above kfreeze that the frozen formulation pins to zero (|F|_2 grows), so J is evaluated at a state outside the frozen family; the linear twin measures J(z) there.

## Step 2: runs
`tools/run_weak_k11.sh`: weak_dir.py --dense --kfreeze K --plan asked --w 8 --threads 14, HP_DENSE_M_MAX=512, one after another alone, in the order (a) kfreeze 460, (c) kfreeze 460, (a) kfreeze 384, deadline 4 h from the start for all three (each run's timeout is the time left, up to 7200 s). No k9_cross (the plan was converged for these states without kfreeze in k8, k9, k10): sigma is the jvp's |J x_j| on the asked plan.
Rule (t5's): RESTORED if sigma_1(a, 460) >= 7e-8 and sigma_1(c, 460) within 2x of (a)'s. NOT RESTORED if sigma_1(a, 460) < 1e-8. Else IN BETWEEN.

Predictions (made after the M 192 tests):
1. NOT RESTORED 80%, IN BETWEEN 15%, RESTORED 5%. sigma_1(a, 460) < 1e-8: 80%; < 1e-9: 50%.
2. The weakest vectors of (a, 460) are centre odd (90%), median k/M 0.70..0.90 (kfreeze / M = 0.898; 75%).
3. (a, 384) sigma_1 <= (a, 460) sigma_1: 55% (the cutoff on the state's band limit; at M 192 sigma fell with kfreeze: 7e-11 at 172, 5e-12 at 40).
4. (c, 460) sigma_1 within 2x of (a, 460): 35%.
5. |F|_2 on the asked plan at kfreeze 460: above (a)'s 4.4e-4 by a factor of 10 or more: 60% (at M 192 the factor was 1400 at kfreeze 172).
6. Peak RSS of one dense run 16..22 GB (85%). f64 step 3300..4500 s (70%); each run's wall 4200..6000 s (70%); all three inside 4 h: 55%.
7. Controls of weak_dir pass in all three: 90%.

## Scored 2026-12-11 17:50 UTC
1. NOT RESTORED (80%): right, on the exact bound sigma_min <= 1.27e-10 (LU sigma_1 4.8e-12). sigma_1 < 1e-8: yes; < 1e-9: yes.
2. Weakest vectors centre, odd (90%): yes (99.995% centre, odd share 1.0). Median k/M 0.70-0.90: wrong, 0.32-0.61; but the LU vectors are unresolved.
3., 4. Not tested: (a) kf384 and (c) kf460 were not run.
5. |F|_2 at kfreeze 460 at least 10x (a)'s 4.4e-4 (60%): wrong, unchanged 4.4445e-4 (p1 harmonics above 384 are zero in (a)).
6. RSS 16-22 GB: wrong, peak 28.75 GB. f64 step 3300-4500 s: right (3669 s). Wall 4200-6000 s: right (5176 s). All three inside 4 h: not reached, stopped after one.
7. Controls pass (90%): wrong. Control (a), exact within 3x of LU, failed (37x); the f64 step's J dz + F was 2.7e-2 |F|.
