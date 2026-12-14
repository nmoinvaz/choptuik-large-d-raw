# I1153-dh610/nh/h22/D3.0145f: D 3.0145 from the 3.01475f state, M 384 --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12, 22 nodes

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after D 3.0145's call 1).
D 3.0145's first try (D3.0145, 22-node 3.0150 floor state as z1) ended at stop_lam with |F| 2.05e-3, so this try builds from the D 3.01475 state of the
floor A/B (D3.01475f), and removes every weak direction below sigma 1e-12 (main 3841a12a's pilot.py and driver.py over venv-1153's kernel).
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from cj301475fh22_D3.014750_M384_fail.npz cj30150h22_D3.0150_M384_fail.npz cj30155h22c_D3.0155_M384.npz cj30160h22c_D3.0160_M384.npz ,
then pilot_3841a12a.py --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3i_from475f.sh. The script forms no M change: the result is Delta and |F|, and the M 320 row is read by hand. Forecasts and scoring desk_h22.md.
