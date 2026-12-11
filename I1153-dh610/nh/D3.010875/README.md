# I1153-dh610/nh/D3.010875: D 3.010875 at M 320 on the half-node chart, step 1.25e-4 from 3.0110

Machine dh610 (i7-12700). Issue #1153. Order of t5, 2026-12-11 09:51 UTC: when D 3.01075 stopped at the gate with call 3 cutting |F| by less than 3x (1.72), halve the step at once to 3.010875, with the parabola seed (3.0110r, 3.01125r, 3.0115r) and the same recipe (`march_rn.py --delta0 quad --hold_k 60`, the pilot with it_max 8, floor_cut 10, gate 1e-3 after 3 calls). Forecasts pushed first: `desk_nh15.md`.
The folder `../D3.01075/` keeps the states and logs of the stopped 3.01075 (3 calls).
