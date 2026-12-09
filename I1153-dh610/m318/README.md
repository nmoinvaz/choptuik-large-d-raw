# I1153-dh610/m318: one march step to D 3.018 at M 320 (pilot below D 3.020)

Machine: dh610 (Fedora, 20 threads shared, 6 threads here, nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5's hc of 2026-12-09 ~04:20 UTC. Code: `hp/i1153/march_rn.py` at b9810d80 (worktree `~/Source/choptuik-1153-renode`, branch `wip/i1153-renode`), run as the march ran it. Kernel in `kernel.txt`.
Z1, Z2, Z3 = `../march/mqfr_D3.0200_M320.npz`, `../march/mq_D3.0220_M320.npz`, `../march/mq_D3.0240_M320.npz`. Tag `m318`.
Stop and report: a first-Jacobian pivot below 1e-6, or a margin below half of 3.020's (5.6095e-4 / 2 = 2.80e-4).
Cap 3 h. Predictions: `desk_m318.md` (written before the build).
