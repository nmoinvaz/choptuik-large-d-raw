# I1153-mac/k2: check K2 of the tilted chart on stored low-D states (run of record)

Machine: the Mac (t5), one process at nice 10 with 2 threads. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153.
Code: `hp/i1153/tilt_k2.py` of branch feat/i1153-tilt. The passes ran 2026-12-03 03:10 UTC with the script as
committed at f65619bd (04:27 UTC), and the control ran 15:04 UTC at 448c64b8, which runs it on the true chart's plan
with the chart term dropped (planned on the mutated field, the planner did not end in 11.5 h). All three used one
hpkernel, built 00:33 UTC from the branch before aa3c08da, whose change only adds set_tilt's input check. Inputs: the converged states `I945-win2/leg/states/lowD343_D3.043150_M320.npz` and `_M384.npz` of this
repository (blobs c23b9cb3 and ac964813).

| file | M | run | steps untilted → tilted | end_rel | bar | verdict |
|---|---|---|---|---|---|---|
| k2b_M320.json | 320 | tilted chart | 13235 → 1409 | 7.95e-8 | 1e-6 | pass |
| k2b_M384.json | 384 | tilted chart | 15805 → 1512 | 1.16e-8 | 1.5e-7 | pass |
| k2c_M320_nochart.json | 320 | control, chart term dropped | 13235 → 1409 | non-finite | must exceed 1e-3 | caught |

Every other residual block equals the untilted residual's bit for bit in all three (`same_elsewhere`).
