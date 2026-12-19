# I1098-win2/ladder/D100000/kstar_r: D 100000's k* stage rerun, with the Delta-floor record of h15

Machine win2 (Windows desktop, 20 cores, 95 GB), started by the coordinator through WMI, 10 threads. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1098. The first k* stage is in `../kstar/` and stays as it was.

## Why `../kstar` stopped

`../kstar/run.log`: `tail_r2/k_release_ls.jsonl: no release record of h15`, and `../run.log`: `resume2 job rc 12`. The
tail's h15 ended at release_ls's Delta floor at outer 1 (`tail_r2/rls.log` line 28: "h15: Delta floor, the pending step's
dDelta -2.21e-23 fell by less than 10x (from 2.19e-24) at target |F| 6.02e-58: harmonic 15 not released"), and
resume2's inline stage used `kstar_summary.py` v1, which takes only a `"done": true` record. This is D 50000's case
(`I1098-mm5/ladder/D50000/kstar_r/README.md`), and the same fix: `kstar_summary.py` v2 (blob 061c586a9, copied from
there into `tools/`) takes the floor record as F_before. `gain.log` is copied from `../kstar/` (blob 3f73732a4; the
kgain run of the same final state, 47 268 s at 5 threads).

Unlike D 50000, the pending dDelta grew from outer 0 to outer 1 (-2.19e-24 to -2.21e-23) while |F| fell only 2.7x
(1.64e-57 to 6.02e-58). Whether that pending step is the k* system's true move or the noise of a floor is what this
run tells. D 50000's re-converge (the same options, no NK, qq Jacobian) took |F| from 4.23e-58 to 2.62e-78 in one outer
step, and its shift equaled the pending dDelta to 6%.

## The run

`d100000_kstar_r_win2.sh` (`d100000_kstar_r.cmd` starts it): blob-checks `tools/kstar_summary.py`, `gain.log`, the
tail's `k_release_ls.jsonl` (a638235df) and h15 state (37444e974), then writes `kstar.json` with the bound before, then
(bound above 1e-27) re-converges: `form_s.py release_ls tail_r2/release_ls_h15_D100000.0000.npz --harm 15 --kmax 23
--jac qq --res od --tol 1e-62 --tol_h 1e-50 --ddelta 1e-40 --outer 4 --inner_chord 0`, HP at 16166226 and the far
points' site (`site_d100k`), as resume2's kreconv. Cap 720 000 s; pilot: no "harmonic-15 step" line in `rls.log`
within 216 000 s ends it. Then the stage's guard and `kstar_summary.py` with the re-converge's log. It waits for 60 GB
of commit headroom first (79 GB at the start; kgain's process took about 51 GB).

## Bars and predictions, written 2026-12-19 before the start

Computed by script from `../kstar/gain.log`, `tail_r2/k_release_ls.jsonl` and D 50000's `kstar_r` times.

| quantity | predicted | stop or fail if |
|---|---|---|
| F_before | 6.0247e-58 (floor record, outer 1) | not that |
| bound_before = gain x F_before | 2.3202e-23 (> 1e-27: re-converge) | below 1e-27 |
| outer 0 first \|F\| (guard) | 6.0e-58 | above 6.025e-56 (100x): exit 6, a different system |
| outer 0 target step | 6.8 h at 10 threads if the time halves from 5 threads (13.6 h at 5) | no "harmonic-15 step" line in 60 h (pilot) |
| whole re-converge | 27 h at 10 threads (55 h at 5), from D 50000's ratio to kgain | not released after outer 4, or the cap |
| F_after | at or below 1e-62 (released) | above 1e-62 |
| shift of Delta | either about -2.21e-23 (the pending step is real) or under 2.2e-24 in size (floor noise) | above bound_before in size |
| bound_after = gain x F_after + abs(shift) | about 2.2e-23 or under 2.3e-24, by the shift | above 2.3202e-23 |

The ladder record of D 100000 (`../record/`) is made now from the bound before. If this run passes, the record is
remade with its `kstar.json` and replaces the row in `hp/data/delta_all.csv`.
