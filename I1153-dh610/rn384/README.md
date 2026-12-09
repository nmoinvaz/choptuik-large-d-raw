# I1153-dh610/rn384: the M 384 re-solves of dh610's re-noded M 320 rows at D 3.026 and 3.022 (and 3.030 if run)

Machine: dh610 (Fedora, i7-12700, 20 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5's hc of 2026-12-09 ~01:15 UTC (cap 4 h). Recipe: macm3's (raw I1153-macm3, desk/resample_rn3024.md, rn/): exact resample of the converged M 320 state
to M 384 (desk/build_seed_rn.py, copied here), then pilot.py with --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 and the branch guard.
Code: worktree ~/Source/choptuik-1153-renode (wip/i1153-renode b9810d80; its hp/i1153/pilot.py equals main cb6c9ab96's, macm3's), venv ~/Source/venv-1153 (hpkernel built
from that worktree's hp/src, not main's cb6c9ab96 as macm3's).
Predictions: desk_rn384.md (written before any solver run). Files: seed384_from320_D*.npz, rn384*_D*_M384.* (as macm3's rn/).
