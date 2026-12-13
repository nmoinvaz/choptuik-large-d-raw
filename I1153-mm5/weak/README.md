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
| nh3145s | 3.0145 | I1153-dh610/nh/D3.0145/nh3145s_D3.0145_M320.npz | e7cdb61cabe4bb28186d3351266438f0333902f7e9d7e1fa80c63d71dfaf8ea6 |
| nh_D3.0200 | 3.0200 | the walk's stored D 3.0200 state, nh_D3.0200_M320.npz (mm5 copy) | 7d60f4b3e9e404511eafc0650380fecc22e477d02f3d304fe5b9b8ca6bf0a93d |

Files: `forecast_weak.md` (written before the first run), `plant.{json,log}` (the control), `<name>.{json,log}` per state,
`report.md`. Compared with dh610's `I1153-dh610/nh/D3.010875/diag/nhd*_weak.npz` and logs of 11 Dec.
