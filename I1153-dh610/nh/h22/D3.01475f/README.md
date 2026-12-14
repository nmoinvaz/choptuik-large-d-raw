# I1153-dh610/nh/h22/D3.01475f: D 3.01475 from the end of call 3 of D3.01475, M 384 --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after call 2 of D3.01475).
D3.01475 (no floor) kept three directions with sigma 2e-15 to 5e-17 and Delta content in call 2, whose vectors are rounding. This run restarts from the
checkpoint of its call 3 with main 3841a12a's pilot.py and driver.py (the walk's driver differs only in timing bookkeeping) over venv-1153's kernel,
and --junk_sigma_floor 1e-12, which removes every weak direction below it whatever its Delta content; the other flags as there: --start_max 1e-2
--tol 1e-12 --floor_cut 10 --it_max 6, 10 threads, alone, worktree choptuik-1153-nh. Start state: cj301475h22_D3.014750_M384_ckpt.npz, copied. Stop rule: call 1 with a cut
under 2 ends the A/B. Script run_h22_s3h_floor.sh. Delta and |F| only: the table has no M 320 row at this D. Forecasts and scoring desk_h22.md.
