# I1153-dh610/nh/h22/D3.010625iv: test (iv), W9's start (D 3.010625, M 320) built from mm5's W7, W6, W5, W4 (state 0 only)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 15 Dec 2026).
march_rn.py --build (through build_ctl_b4.py --ctl cubic) from W7, W6, W5, W4 of I1153-mm5/frontier/h22 (D 3.0106875, 3.01071875, 3.01075, 3.01078125), --delta0 quad --hold_k 60, one thread, nice 19.
Only state 0's |F| and its residual by block are read, then iv_truth_b4.py against W9's converged state. mm5's W9 walk start had max|F| 4.05e-2. Script run_h22_s3p_iv.sh. Forecast and scoring desk_h22.md.
