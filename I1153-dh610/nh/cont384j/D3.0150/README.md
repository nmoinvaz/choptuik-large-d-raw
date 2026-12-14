# I1153-dh610/nh/cont384j/D3.0150: the M 384 walk with --junk 8 at D 3.0150

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 16:12 UTC, 13 Dec 2026).
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from cj30155_D3.0155_M384.npz cj30160_D3.0160_M384.npz cj30170_D3.0170_M384.npz cj30180_D3.0180_M384.npz junkB_D3.0184_M384.npz junkA_D3.0193_M384.npz nh_D3.0202_M384.npz nh_D3.0211_M384.npz ,
then pilot.py --junk 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh at fcf6368e.
Script run_walk384j.sh, forecasts and scoring desk_cont384j.md, check walk_check.py (M 320 row of delta_tilted_lowD_b9389911e.csv).
