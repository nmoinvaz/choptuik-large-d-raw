# I1153-dh610/nh: M 320 states re-solved with a node at x0/2 (t5's order of 10 Dec 2026 08:23 UTC)

Machine dh610 (i7-12700, 20 threads, Fedora). Issue #1153. Code: main 3f9d90ef9, worktree `~/Source/choptuik-1153-nh`, venv-1153, no rebuild.
Steps 1 to 3: `node_half.py` then `pilot.py --tag nh` for D 3.0155, 3.016, 3.017 from `../m317/D<D>/m317_D<D>_M320.npz`
(controls `ctl_shift`, `ctl_lo` at 3.0155 only: both must exit 1). Step 4 (only if 1 to 3 converge): `march_rn.py` to D 3.0150 in `D3.015/`.
The node_half output is named `nhs_D<D>_M320.npz`, not `nh_...`: pilot.py with `--tag nh` writes `nh_D<D>_M320.npz` and would overwrite its own start.
`run_nh.sh` runs steps 1 to 3 and `run.out` is its log.
