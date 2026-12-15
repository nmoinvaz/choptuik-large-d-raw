# I1153-dh610/nh/h22/D3.0145f: D 3.0145 from the 3.01475f state, M 384 --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12, 22 nodes

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after D 3.0145's call 1).
D 3.0145's first try (D3.0145, 22-node 3.0150 floor state as z1) ended at stop_lam with |F| 2.05e-3, so this try builds from the D 3.01475 state of the
floor A/B (D3.01475f), and removes every weak direction below sigma 1e-12 (main 3841a12a's pilot.py and driver.py over venv-1153's kernel).
Start built by march_rn.py --build (controls sign and zero first, each exits 1) from cj301475fh22_D3.014750_M384_fail.npz cj30150h22_D3.0150_M384_fail.npz cj30155h22c_D3.0155_M384.npz cj30160h22c_D3.0160_M384.npz ,
then pilot_3841a12a.py --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12 --it_max 6 --start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, alone, worktree choptuik-1153-nh.
Script run_h22_s3i_from475f.sh. The script forms no M change: the result is Delta and |F|, and the M 320 row is read by hand. Forecasts and scoring desk_h22.md.

End (15 Dec 2026, 07:40:45 UTC): calls 1 to 5 ran; the pilot python was ended by SIGTERM (rc 143) after state 5, at t5's order (hc m361), when call 6 started with |F| 2.446e-11 above tol 1e-12. State 5 is `cj30145fh22_D3.0145_M384_ckpt.npz` (it 5) and the jsonl row it 5: Delta 2.1316859992379938523, dDelta -3.233e-12, M384 - M320 Delta -4.6428117e-7. There is no result json or final npz. Scoring: ../desk_h22.md.

stopped.json is the run's record: the run was ended by term-h22-d30145f (SIGTERM, 07:40:45 UTC) after state 5 when call 6 started, so pilot.py wrote no result json; its keys are D (string), M, reason, junk_sigma_floor (the run script's FLOOR) and states (the jsonl of the run, whose row it 5 is the last state, with the checkpoint `cj30145fh22_D3.0145_M384_ckpt.npz`, 1 MB, which pushraw.sh leaves out, so `cj30145fh22_D3.0145_M384_state5.npz` is its byte for byte copy).
