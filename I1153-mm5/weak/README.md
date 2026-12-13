# I1153-mm5/weak: weak directions of the tilted solve's f64 Jacobian at M 320 (`i1153/nullvec.py`), D 3.0120 to 3.0200

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Tool: `hp/i1153/nullvec.py` at choptuik-large-d b9064340, venv-1274, 10 threads, `--p 6 --its 6`, chart A 0.00145,
the state's stored plan. It takes J (jacobian_f64 on the state's chart), one dense LU, and 6 steps of subspace inverse
iteration on J^T J. Per state it writes the six smallest singular values with their right and left vectors (block and band
shares) and the Newton step split along the right vectors.

Inputs (all M 320, K 21, n 28161, solved and tilted; sha256 of the file):

| name | D | file | sha256 |
|---|---|---|---|
| nh3120f | 3.0120 | I1153-mm5/seeds/nh3120f/nh3120f_D3.0120_M320.npz | 96e7f7d3ab19025287cbb14b1bc7b198b371beec4b102e696ddb90c553c88fde |
| nh3115f | 3.0115 | I1153-mm5/seeds/nh3115f/nh3115f_D3.0115_M320.npz | fac27e73832a8f1ff787b6ded19b5af9eb27cea9012e0b5a720f608b6d83bd0d |
| nh31125f | 3.01125 | I1153-mm5/seeds/nh31125f/nh31125f_D3.011250_M320.npz | 9bc2cb0dbb25987c0c4c844a762e2705c3332e08d1b95139ec3df67e6c6fde4a |
| nh3110f | 3.0110 | I1153-dh610/nh/D3.0110f/nh3110f_D3.0110_M320.npz | 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45 |
| nh3145hr | 3.0145 | I1153-dh610/nh/D3.0145h/nh3145hr_D3.0145_M320.npz (converged on its own plan, \|F\| 2.36e-29) | 77fbe47fdb10120dbb6a3ac30aa28ad1a47c1080989a8b46c394eda034ec07f1 |
| nh3145s (refused) | 3.0145 | I1153-dh610/nh/D3.0145/nh3145s_D3.0145_M320.npz, the plain-parabola start of D 3.0145, not a solution (\|F\| 15.5 on its chart): `nullvec.py` exits at once, `nh3145s.log` | e7cdb61cabe4bb28186d3351266438f0333902f7e9d7e1fa80c63d71dfaf8ea6 |
| nh_D3.0200 | 3.0200 | the walk's stored D 3.0200 state, nh_D3.0200_M320.npz (mm5 copy) | 7d60f4b3e9e404511eafc0650380fecc22e477d02f3d304fe5b9b8ca6bf0a93d |

Files: `forecast_weak.md` (written before the first run), `plant.{json,log}` (the control), `<name>.{json,log}` per state,
`report.md`. Compared with dh610's `I1153-dh610/nh/D3.010875/diag/nhd*_weak.npz` and logs of 11 Dec.

## Script version

`i1153/nullvec.py` at hp rev b9064340b (sha256 42537f0cb9ae9d3f8337e39c7ed1d7206bc170fefc482d366e213ce7c98def58) made `plant`, `nh3120f`, `nh3115f`, `nh31125f` and `nh3110f`. The states `nh_D3.0200`, `nh3145hr`, `nh3109375fs` and `nh31075fs` (and the refused `nh3145s`) ran the PATCHED script (sha256 43a9156aabe108bc26b2694d1cfee2a8b6bc5cadb98e42927ece2be3e3dcc18c): `nullvec_step_fields.diff` (sha256 4893b250084d593eaad2f8c9b46659c6c46d813f2ce3aaa3eea883649ac14678, 4 added lines) adds `step.max_part`, `step.max_each`, `step.dz_delta` and `step.part_delta`, and changes nothing else. A runner made it; the coordinator reviews it and lands it in main (hc of 11:09 UTC). The second line of each of those logs repeats this. On 2026-12-13 11:11 UTC t5 landed the diff in main (ba3942450, `nullvec.py` sha256 43a9156a..., equal to the patched file); `hp/python/hpkernel/driver.py` also differs between b9064340b and ba3942450 (timing fields of the Newton records only), and these runs came from the worktree at b9064340b plus the diff, so they keep the line.
