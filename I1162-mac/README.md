# I1162-mac: stored states and outputs for #1162, far points started from the whole state extrapolated in 1/n

Machine: Mac (M5, the coordinator's), one process at nice 10, stored states only, no solves.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1162
Code: `hp/i1162/` on branch `wip/i1162` of choptuik-large-d.

- `states/D32000_tail/`, `states/D50000_tail/`: copies (hc exec cat) of the released states and release logs of dh610's
  D 32000 tail (`I1098-dh610/ladder/D32000/tail`, harmonics to 13) and mm5's D 50000 tail (`I1098-mm5/ladder/D50000/tail`,
  h13, h15, h17). sha256 of `release_ls_h13_D32000.0000.npz`
  3793fb6dba14d527e6c383adcb58b09615a575cccd7eb0ae8d1d3d747fa42f19 and of `release_ls_h17_D50000.0000.npz`
  0060398c1f729a27324b6d775aff5266ca6ec0721249cb08b541bc75fd4c6cb0 equal the sources'. The ladder records D 250-20000 are
  read from `I1098-mac-a/ladder_records` of this repository.
- `step1/`: layout (`layout.py`): the tables, the logs, the control, node 4's graph.
- `step3/`: the held-out test (`hp/i1162/heldout.py` at f741901e): `heldout.csv` (block rows), `heldout_p1.csv` (p1 per
  harmonic), `heldout_control.csv` (check 4), `heldout.log`, `heldout.svg`.
- `step4/`: the error translated into a far point's work (`hp/i1162/work.py`, `hindcast.py`, `step4_graph.py` at c5f6ca79):
  `work_*.csv` and `work.log` (tail steps and seconds, start distances, the extrapolated start beside them),
  `hindcast.csv` (one row per target D and block), `hindcast_law.csv` (c3 and the D 50000 test per block),
  `hindcast_d100000.csv` (the D 100000 estimate), `hindcast.log`, `step4_blocks.svg`, `step4_law.svg`.
  `net_k13.py` at cf3f7961: `net_k13.csv` (harmonic 13's and Delta's net movement over each tail beside the logged
  outer-0 step), `net_k13_inner.csv` (each h13 outer step's inner solve: converged or at its floor, lam), `net_k13.log`.
