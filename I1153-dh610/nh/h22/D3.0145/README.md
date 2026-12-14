# I1153-dh610/nh/h22/D3.0145: the M 384 walk with --junk 24 --junk_edge 8 and 22 nodes at D 3.0145

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 02:47 UTC, 14 Dec 2026).
The nodes are those of the 21-node walk and one at x 0.9875 (node_half.py --side horizon, main 9781a75f4). The M 320 row of the check is the 21-node row.
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from cj30150h22_D3.0150_M384_fail.npz cj30155h22c_D3.0155_M384.npz cj30160h22c_D3.0160_M384.npz cj30170h22c_D3.0170_M384.npz ,
then pilot_4348563d.py (main 4348563d) --junk 24 --junk_edge 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3_walk.sh, forecasts and scoring desk_h22.md, check walk_check3.py (delta_tilted_lowD_b4118a19.csv, bar 5e-6, and m320_22node_rows.csv when it has a row of D).
