# I1153-dh610/m318b: D 3.018 at M 320 from the parabola through 3.019, 3.020, 3.022

Machine dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. t5's order of 2026-12-09 (after the trend), taken after the 3.019 solve (`../m319/`).
Predictions: `../m318/loo/desk_loo.md` (last section, written before the build). Cap 3 h. `run_m318b.sh`: waits for the 3.019 jac_diag, runs the two build controls, then
`march_rn.py` with D 3.018, tag m318b, k3 1.7e6, Z1 `m319/m319r_D3.0190_M320.npz`, Z2 `march/mqfr_D3.0200_M320.npz`, Z3 `march/mq_D3.0220_M320.npz`.

Result (19:03 UTC, 9 Dec 2026): converged in 5 calls, Delta 2.178378006014690631502, scored in `../m318/loo/desk_loo.md`. State `m318br_D3.0180_M320.npz` (own plan, 1718 steps).
