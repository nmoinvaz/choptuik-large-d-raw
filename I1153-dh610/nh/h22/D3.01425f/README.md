# I1153-dh610/nh/h22/D3.01425f: D 3.01425 from the 3.0145f state 5, M 384 --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12, 22 nodes

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc m366, 15 Dec 2026, after D 3.0145f).
The recipe of D3.0145f (run_h22_s3i_from475f.sh) one point down: the start is built by march_rn.py --build (controls sign and zero first, each exits 1) from
cj30145fh22_D3.0145_M384_state5.npz cj301475fh22_D3.014750_M384_fail.npz cj30150h22_D3.0150_M384_fail.npz cj30155h22c_D3.0155_M384.npz ,
then pilot_3841a12a.py (main 3841a12a's pilot.py and driver.py over venv-1153's kernel) --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12 --it_max 6
--start_max 1e-2 --tol 1e-12 --floor_cut 10, 10 threads, beside the gamma job of #1274 (no pause), timeout 100000 s. The script forms no M change: the result is
Delta and |F|, and the M 320 reference at 3.01425 (no row exists) is the quartic fit of the five M 320 rows 3.0130 to 3.0150. Script run_h22_s3k_d301425f.sh.
Forecasts and scoring desk_h22.md.

## Second start, 8:08 to 15:11 UTC 15 Dec (t5's hc m367)

Pilot on `h301425fqs_D3.014250_M384.npz` (state 0 max|F| 1.784e-2, `--start_max 5e-2 --it_max 8`, junk 24, edge 8, floor 1e-12). Call 1 (13,428 s): |F| 1.442e-2, lam 0.25. Call 2 (10,955 s): |F| 1.804e-2, lam 0.5. The end gate's call 2 check (cut under 3) stopped the unit at 15:11:11, as t5 ordered. The checkpoint `cj301425fh22_D3.014250_M384_ckpt.npz` holds state 2; no result json and no stopped.json.

Stopped by the end gate's call-2 check (cut 0.80, needed 3) at 15:11:11 UTC; no further ladder steps by t5's m375 (hc 15:15 UTC).
