# I1153-dh610/nh/h22/D3.01475f: D 3.01475 from the end of call 3 of D3.01475, M 384 --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026, after call 2 of D3.01475).
D3.01475 (no floor) kept three directions with sigma 2e-15 to 5e-17 and Delta content in call 2, whose vectors are rounding. This run restarts from the
checkpoint of its call 3 with main 3841a12a's pilot.py and driver.py (the walk's driver differs only in timing bookkeeping) over venv-1153's kernel,
and --junk_sigma_floor 1e-12, which removes every weak direction below it whatever its Delta content; the other flags as there: --start_max 1e-2
--tol 1e-12 --floor_cut 10 --it_max 6, 10 threads, alone, worktree choptuik-1153-nh. Start state: cj301475h22_D3.014750_M384_ckpt.npz, copied. Stop rule: call 1 with a cut
under 2 ends the A/B. Script run_h22_s3h_floor.sh. Delta and |F| only: the table has no M 320 row at this D. Forecasts and scoring desk_h22.md.

Floor gate (h22_floor_gate.py, exit 0):
    G1 floor: reason 'it_max' (floor_cut or line search; it_max, stop_lam or stall when the last cut 1.03 is below 10): ok
    G2 |F| 2.678e-11 below 1e-09: ok
    G3 last |F| 2.678e-11 within 1.1 x the run's lowest 2.678e-11 (1.0000x), the call before 2.760e-11: ok
    G4 Delta moved 7.312e-12 between the last two states, bar 1e-10: ok
    floor gate: PASS
