# I1153-dh610/nh/cont384j: the M 384 walk with --junk 8 down to the D of the M 320 table

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 16:12 UTC, 13 Dec 2026).
Why: below D 3.02 the M 320 rows have no M 384 partner, so no M 320 -> 384 change, which is their error bar. The walk goes from the converged
M 384 states B (D 3.0184) and A (D 3.0193) of ../junk/ to D 3.0180, 3.0170, 3.0160, 3.0155 and 3.0150, one folder D<D>/ each.
Kernel: venv-1153 with the overlay of the worktree choptuik-1153-nh (fcf6368e); on this machine main's kernel is 1.67x slower (../D3.0109375f/ab/).
Per point: build the start (march_rn.py --build, the two controls first), pilot.py --junk 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone.
Check per point (walk_check.py, selftest in the script): converged in at most 6 calls with |F| < 1e-12, and Delta within 1e-6 of the M 320 row of
delta_tilted_lowD_b9389911e.csv (origin/main b9389911e of hp/data/delta_tilted_lowD.csv); the M 384 - M 320 difference is reported at each point.
A point that is not converged after 6 calls or misses a check ends the walk. Time cap per pilot 36000 s.
Files: run_walk384j.sh (the chain, unit i1153walkj), walk_check.py, desk_cont384j.md (forecasts and scoring), run.out, logs/.
