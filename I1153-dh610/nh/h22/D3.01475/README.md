# I1153-dh610/nh/h22/D3.01475: the half step, M 384 --junk 24 --junk_edge 8, 22 nodes at D 3.01475

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after D 3.0145's call 1).
D 3.0145's first call made no progress (lam 1/512, dz_full 2184, |F| 2.115e-3), so this point takes half the step from the 22-node 3.0150 floor state.
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from cj30150h22_D3.0150_M384_fail.npz cj30155h22c_D3.0155_M384.npz cj30160h22c_D3.0160_M384.npz cj30170h22c_D3.0170_M384.npz ,
then pilot_4348563d.py --junk 24 --junk_edge 8 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3f_half.sh. No M 320 row of the table at this D: the result is Delta and |F| only. Forecasts and scoring desk_h22.md.
