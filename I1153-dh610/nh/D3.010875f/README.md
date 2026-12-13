# I1153-dh610/nh/D3.010875f: D 3.010875 at M 320 from three fully replanned seeds (the frontier, 13 Dec 2026)

Machine dh610. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (t5's hc of 03:10 and 04:45 UTC 13 Dec).

The 11 Dec build of D 3.010875 (`../D3.010875/`) stopped at the gate on the inherited plan. This folder rebuilds it from the three seeds re-converged on a full replan (`--replan --replan_all`), then solves it with no `--junk`, and at convergence replans every segment again and re-converges. The step is 1.25e-4 from 3.0110.

| seed | D | made by | file |
|---|---|---|---|
| Z1 | 3.0110 | dh610 (`../D3.0110f/`, from `../D3.0110/nh3110r_D3.0110_M320.npz`) | `../D3.0110f/nh3110f_D3.0110_M320.npz` |
| Z2 | 3.01125 | mm5 (raw afff82a26, 3 calls, \|F\| 5.63e-28, Delta 2.0841496735370308354) | `I1153-mm5/seeds/nh31125f/nh31125f_D3.011250_M320.npz`, sha256 9bc2cb0dbb25987c0c4c844a762e2705c3332e08d1b95139ec3df67e6c6fde4a (checked after extraction; same keys and layout as `../D3.01125/nh31125r_D3.011250_M320.npz`) |
| Z3 | 3.0115 | mm5 (raw 4ba79293d, 2 calls, \|F\| 1.54e-27, Delta 2.0879698649902436466) | `I1153-mm5/seeds/nh3115f/nh3115f_D3.0115_M320.npz`, sha256 fac27e73832a8f1ff787b6ded19b5af9eb27cea9012e0b5a720f608b6d83bd0d (checked after extraction) |

Scripts: `../frontier/build_point.sh` and `../frontier/pilot_point.sh` (16 threads alone, 10 beside another job).

## Result (13 Dec 2026, stopped by t5's order at 08:16 UTC)

Fresh seeds: no change at h = 1.25e-4. The start is |F| 4.14e-03 (1861 tilted steps, margin 5.923e-04). Call 1 (07:31:28 to 08:15:04, 16 threads, venv-1153) cut |F| to 3.74e-03 (cut 1.11) with line-search factor 0.125 and max|dz| 1.18, and the earlier attempt on the inherited plan (`../D3.010875/`, 11 Dec) gave 3.7395e-03 at the same call, factor 0.125, max|dz| 1.163. The two agree to five digits in |F|, so the run is deterministic in this regime, and that attempt's call 2 went up to 6.08e-03 (cut 0.615, factor 1, max|dz| 0.543). Unit `i1153nhf2` was stopped during call 2 (not scored: no result from it). No state converged here, so no replan ran and the kernel check does not apply.

The next point is `../D3.0109375f/` at h = 6.25e-5 from the same three seeds, on venv-main.
