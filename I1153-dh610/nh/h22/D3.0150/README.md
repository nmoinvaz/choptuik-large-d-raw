# I1153-dh610/nh/h22/D3.0150: the 21-node M 384 state of D 3.0150 at its floor given a node at x 0.9875, solved at M 384 with 22 nodes

Machine dh610 (i7-12700, 10 threads). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Stage 2 of the h22 plan (t5's orders of 02:47, 06:15 and 08:4x UTC 14 Dec 2026).

Input: `nh/cont384j/D3.0150/cj30150v16_D3.0150_M384_fail.npz`, the walk's 3.0150 state after call 3 of the junk 16 restart (|F| 3.18e-11 at the horizon end, the pilot's line search found no step in call 4; t5: it stands as the 21-node M 384 reading at its floor, not a table row; Delta 2.1386199299267859, M 384 - M 320 21-node row -4.277e-7).
Steps: `node_half.py --side horizon` (main 9781a75f4: a node at u = u0/2, x 0.9875) gives `h22_start_D3.0150_M384.npz`; main's `pilot.py` at e1e775d8b (`i1153/pilot_e1e775d8b.py`) solves it with `--junk 24 --junk_edge 8 --tol 1e-15 --floor_cut 10 --it_max 4` (tag cj30150h22); `h22_check.py conv` compares with the 21-node json. Script `run_h22_s2d.sh` (the staged `run_h22_s2c.sh` with only the input name changed), chain `run_h22d.sh`, unit i1153h22d.

Result (h22_check.py conv, exit 1):
    22 nodes at the walk's D: N1-N3 pass, converged False (stall, 4 calls, |F| 2.75e-11), Delta22 - Delta21 6.994e-12, block between the new node and x0 2.230e-08 (fields p m a c 9.78e-11, 3.08e-09, 2.23e-08, 2.21e-11)
    conv check: FAIL

Floor gate (h22_floor_gate.py, exit 0):
    G1 floor: reason 'stall' (floor_cut or line search; it_max, stop_lam or stall when the last cut 0.992 is below 10): ok
    G2 |F| 2.753e-11 below 1e-09: ok
    G3 last |F| 2.753e-11 within 1.1 x the run's lowest 2.673e-11 (1.0298x), the call before 2.730e-11: ok
    G4 Delta moved -1.080e-12 between the last two states, bar 1e-10: ok
    floor gate: PASS
