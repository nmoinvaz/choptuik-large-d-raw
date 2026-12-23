# I363-bridge-sprite: the gap of the circle |x| = 12 between sectors 12 and 13, tried from both sides

Machine: Fly sprite (x86-64 Linux, 8 cores), agent of t5, 2026-12-23, branch wip/i363-bridge of the main repository.
Issue: #363 (https://github.com/nmoinvaz/choptuik-large-d/issues/363).

Contents (all produced by `solver/inner_stokes/complex_amp_bridge.py` unless said):
- `in/` copies of the sector 11, 12, 13 files of the earlier run (I363-close12-sprite and its tables) that this run reads; nothing in them is changed.
- `data/hidden_grid.csv`, `hidden_grid_summary.txt` (planted stretches, `grid` and `gridsummary`), `extrap.csv` (`extrap`), `edge_test.txt` (`edge`).
- `ramp/` the states of the radius ramps of sector 13 records (`ramp`; stage ramp### = one state, r1 and the root; `v2_13_{167,159,155}.jsonl` with the band
  check at every state, `fin02_13.jsonl` empty). `ramp_old/` the first ramps without the band check (ended at r1 0.2 with no usable contour) and one ramp of
  `complex_amp_sector.py r1ramp`'s kind. `logs/ramp*.log` the logs.
- `gap/gap_A.jsonl`, `gap_B.jsonl` the points of the two walks into the gap (see the report: empty when no point was accepted); `go13/` a copy of sector 13's file
  that `complex_amp_sector.py go --rev` was run on from its front; `gap_old/` the logs of the earlier walk variants.
- `interp/` the gap read from interpolants (records of stage interp: not measurements), `winding/` the windings and the phase tables, `neighbor_test/` the planted
  held-out check, `logs/` the rest.
