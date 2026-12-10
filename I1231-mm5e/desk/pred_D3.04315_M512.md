# desk/pred_D3.04315_M512: D 3.04315 at M 512 on the tilted chart (written 2026-12-10 18:20 UTC, before the seed and any solve)

## Premise checks (read before the run)
- The input is dh610's *output* state of pilot.py (I1153-dh610/pilot/pilot_D3.043150_M384.npz, blob
  843196c6f101aa1e95c69ea28fb16442a770f6f0, sha256 0193c462cefd1021764a20a442715d94c0e22475df99dbef81cfb884908619d9;
  `git hash-object` of my copy equals the blob). Its json: converged, reason floor, |F| 1.49e-28, 4 steps, 1512 tilted steps,
  Delta 2.4315907417839909507870851508058079928632327472244, wall 10294 s, peak RSS 3190 MB, 10 threads, rev d9a62394,
  A 1.45e-3, kappa 5.5, tol 1e-28, accept 1e-20, floor_ratio 0.1, tol_step 1e-30, hmax 0.05, kt 36, kc 100, ks 250.
- macm3's `build_seed_rn.py` reads `meta["h"]` and `meta["hp"]` (a designed chart, renode.py). This state's chart is
  A, kappa and the valley index `iv` (pilot.py builds h with `tilt_chart` at the new M), so macm3's tool raises KeyError on it.
  I use a copy without h/hp (`tools/build_seed_tilt.py`): `resample_z(method="exact")` as macm3's, Delta's hi and lo kept, meta M and
  state set. That is a change of tool, reported to t5.
- A state with `iv` in its meta is taken by pilot.py as tilted, and its stored 1512-step plan is reused unless `--replan`
  is given. At M 512 I give `--replan` (the tilted segment replanned at the seed itself, other segments keep the plan).
  macm3's 3.020 re-noded M 384 seed (I1153-macm3/desk/resample_rn3020.md) saw its first call's smallest pivot 2200x below
  M 320's and the floor rule stop it at 1.23x: the tilted chart does not by itself keep the Jacobian regular at a higher M.

## Predictions
1. Start |F| of the seed (before any call): central 2e-6, range 5e-7 to 2e-5. Basis: the x-chart resample of the M 384 solution
   started at 1.78e-6 (this point, measured, 2026-12-10); the tilted M 384 state is a solution on its own chart, so no
   chart-switch term (dh610's M 384 start was 1.1e-7 from the x-chart state).
2. Newton calls to converge: 4 (range 3 to 5), as at M 384 (4 calls; |F| 1.1e-7, 3.7e-14, 9.7e-26, 1.5e-28, then the floor).
   |F| after call 1: 1e-11 (1e-12 to 1e-9). A 25 percent chance that call 1's smallest pivot collapses as at macm3's 3.020 and the
   floor_cut rule ends the run (not converged).
3. Wall per call: 6.5 ks (5 to 9 ks) at 10 threads on a quiet machine. Basis: dh610's M 384 call 2.55 ks (10294 s / 4), times the
   M 384 -> 512 Jacobian ratio at the lifts here (1154 s -> 2600 s = 2.25) times a 1.12 step-count growth (the x-chart plan grew
   from 15805 steps at M 384 to 18369 at M 512, 1.16). Whole run 4 calls plus replan and profiles about 7.3 h (cap 12 h).
4. Peak memory (RSS): 5.7 GB (5 to 8 GB). Basis: 3.19 GB at M 384 times (512/384)^2; cap 24 GB. CPU: about 900 to 1000 percent.
5. Delta(512) - Delta(384): -8.8e-13 (range -6e-13 to -1.4e-12). Basis: the (M 384 -> 512) / (M 320 -> 384) change ratio of the x-chart
   rows' neighbours, 1/113 (3.04355), 1/116 (3.044375), 1/118 (3.045), applied to -1.008e-10 (this point's M 320 -> 384).
   Delta(384) is dh610's tilted 2.4315907417839909508, which differs from the dd table's M 384 row (2.43159074178399 + 1.4e-16) by 2e-15; the change is taken from dh610's value.
   A change of the solved Delta between M levels is a resolution change, not an error bar.
