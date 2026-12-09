# I1153-dh610/m317: the M 320 march below 3.018, one D at a time

Machine dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. t5's order of 2026-12-09 (after 3.018): continue in steps of 0.001
with the m318b recipe (`march_rn.py`, wip/i1153-renode a449041d, the kernel of 3.018), each D from the last three converged (replanned) states,
to |F| < 1e-20, 10 threads, nice 10, cap 14 h from the first call of 3.017 (`cap_start.txt`), down to D 3.012. Predictions of each D are in
`desk_m317.md`, written and pushed before its run. One subfolder per D (`D3.017/`, ...).

- `run_m317.sh D "Z1 Z2 Z3" K3`: waits for 6 GB of MemAvailable before the start (a gate, nothing is stopped mid-run), runs the sign and zero build
  controls (each must exit 1), then `drive_m317.py`.
- `drive_m317.py`: `march_rn.py` with `--tol 1e-20` appended to its pilot.py calls (solve and replan). Nothing else changes.
