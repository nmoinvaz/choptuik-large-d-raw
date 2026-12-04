# I1098-mm5/ladder/D50000/kstar_r: D 50000's k* stage rerun, with the Delta-floor record of h15

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), runner claude-me, 10 threads at nice 10 beside the #1146 h19 fix
(6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098 (t5's comment 7396408899). The first
k* stage is in `../kstar/` and is left as it was (rc 4).

## Why `../kstar` stopped

`../kstar/run.log`: `tail/release_ls.jsonl: no release record of h15`. The record is not missing. The tail ran h13-h23
in one release_ls call, and its h15 ended at release_ls's Delta floor (rls.log: "h15: Delta floor, the pending step's
dDelta -1.99e-25 fell by less than 10x (from 5.52e-25) at target |F| 4.23e-58: harmonic 15 not released"). That stop
writes `{"harm": 15, "outer": 1, "F": 4.2347e-58, "done": false, "ddelta_floor": 1.9926e-25}`, and
`kstar_summary.py` (v1) and the stage's guard accept only `"done": true`. D 20000's h15 released at outer 1
(`residual and dDelta`, dDelta 4.4e-27 below --ddelta), so no earlier point met this. h17's outer 0 then took the
pending step (dDelta -2.49e-25), so the tail itself is intact. Nothing was merged or lost: `resume_tail_nk.sh`
(D 20000) is not involved.

The saved state `release_ls_h15_D50000.0000.npz` is the state after h15's last accepted step (form_s.py, after the
outer loop), and the floor record's F is the target |F| at that state: the same state and system the re-converge starts
from. So the floor record is h15's F_before.

## Fix

`tools/kstar_summary.py` v2 (blob 061c586a9) and `tools/kstar_stage.sh` v5 (blob b5d1ae824; v4 is c524e441): h15's
record is its release record or, failing that, its last Delta-floor record; kstar.json says which
(`F_before_record`). A harmonic with neither (or a stop with done false and no ddelta_floor) still stops the stage
with exit 4. The guard (re-converge's first |F| within 100x) calls the same function. No stored record is edited.

Checks, each with controls that fire (logs in `tools/`):
- `kstar_summary_test.py` (`kstar_summary_test.log`): D 50000's floor F against the number its own rls.log prints;
  controls: F times 10 differs, no h15 record exits, a done-false stop without ddelta_floor exits, h17's records do not
  stand in; six stored points (D 1549, 2000, 4628, 6666, 8000, 10000) give their stored kstar.json F_before bit for bit
  through the release path.
- `kstar_stage_stub_test.sh` (`kstar_stage_stub_test.log`): the stage script against stub form_s and octo_corrector:
  v5 on D 50000's real release_ls.jsonl exits 0; the guard (stub starting at 1e-50) exits 6; v4 as control exits 4
  with the original message; v5 on a tail without h15's records exits 4.

## The run

`run_kstar_r.sh`, detached: blob-checks the tools, `gain.log` and the tail's h15 and h23 states (sha256 below), then
`kstar_stage.sh ../tail . 10` (kmax 23, qq Jacobian, od residual, tol 1e-62, tol_h 1e-50, ddelta 1e-40, outer 4, no
NK, as far_point3.sh step 5). Differences from the order and from far_point3.sh:
- not under `hold_timeouts.sh`: it finds a timeout by the tail folder's path and quits at once on `tail/run.log`'s
  "job rc 4" line (D 10000's v3 failure). The re-converge's limit is v4's `KSTAR_CAP`, 200 h by default.
- `gain.log` is copied from `../kstar/` (blob 1ebc55fc2, same h23 state; v4 reuses a finished gain.log): gain 2.868015e33
  (qd), 4.633e28 (dd). The 1.477e-12 / 4.24e21 in it is |F| of the k* system at the h23 state with h17-h23 dropped and
  the gain x |F| of that; the stage's rule does not use it, it uses gain x F_before.
- code and kernel: HP = `~/Source/choptuik-nk/hp` at 16166226 and SITE = `~/Source/site_A_d50k`, the tail's and the
  h19 fix's, read only.

States (sha256): tail h23 `24e9b8d137b85fc9`, tail h15 `6a7f3236f7ab1620`.

## Bar and predictions, written 2026-12-04 00:18 UTC, before the start at 00:18:53

| quantity | predicted | stop or fail if |
|---|---|---|
| F_before | 4.2347e-58 (floor record) | not that |
| bound_before = gain x F_before | 1.2145e-24 (> 1e-27: re-converge) | below 1e-27 |
| outer 0 target \|F\| (guard) | 4.2e-58 | above 4.23e-56 (100x): stop, a different system |
| harmonic-15 step, outer 0 | about 3.0e-19, full dDelta about -1.99e-25 | dDelta outside -1e-25..-3e-25 |
| outer 0 target-step time | about 4 h (2-8 h) | no "target \|F\|" line after 12 h |
| whole re-converge | about 30 h (20-50 h) | not released after outer 4 |
| F_after | at or below 1e-62 (released) | above 1e-62 |
| shift of Delta | -1.99e-25 (+-0.3e-25): Delta_after 1.6441012394726117959192001359 | above bound_before |
| bound_after = gain x F_after + abs(shift) | about 2.0e-25 | above 1.2145e-24 |

The steps are read in rls.log at each predicted line, not in the summary.

## Result (job rc 0 at 2026-12-04 11:04:18 UTC, written 2026-12-04 11:06 UTC)

`kstar.json`: released, F_after 2.619179753707121e-78, Delta_after 1.644101239472611795919200123635491004597.
Numbers below are computed from `kstar.json`, `release_ls.jsonl` and `mem.log` by script.

| quantity | predicted | got | verdict |
|---|---|---|---|
| F_before | 4.2347e-58 | 4.2347164893961384e-58 (`F_before_record`: Delta floor at outer 1, not released) | as predicted |
| bound_before = gain x F_before | 1.2145e-24 (re-converge) | 1.2145230412335465e-24 | as predicted |
| outer 0 first \|F\| (guard, at most 4.23e-56) | 4.2e-58 | 4.23e-58, ratio 1.0 (the stage's own check: "the same system") | passed |
| h15 step, outer 0 | about 3.0e-19, dDelta -1.99e-25 (+-0.3e-25) | 3.2104e-19, dDelta -2.1152e-25 | inside the bar's dDelta range; the step is 7% above "about 3.0e-19" |
| outer 0 target-step time | about 4 h (2-8 h) | 9584 s = 2.7 h | inside |
| whole re-converge | about 30 h (20-50 h) | 38 725 s = 10.8 h (00:18:53 to 11:04:18) | below the predicted range, see below |
| outer 1 | not predicted separately | step 1.93e-39, dDelta -2.12e-46, "released" by residual and dDelta, 9105 s | released at outer 1 of 4 |
| F_after | at or below 1e-62 | 2.619179753707121e-78 | passed |
| shift of Delta | -1.99e-25 (+-0.3e-25) | -2.11518004488843e-25 (Delta_start minus Delta_after, by script) | inside |
| bound_after = gain x F_after + abs(shift) | about 2.0e-25 (at most 1.2145e-24) | 2.11518004488843e-25 (gain x F_after = 7.5e-45) | passed |
| k* rule's verdict | | rc 0, "released": true | |

The 30 h prediction took each outer step to cost as outer 0 did (29 619 s: the target step 9584 s, then the trial
solve and its target 20 035 s). Outer 1's step, 1.93e-39, was below the release threshold, so it ran the Jacobian and
the target step only (9105 s) and released. The code's own line "predicted end 16:46 UTC" in rls.log made the same
assumption. kstar_r's memory (`mem.log`, 645 one-minute samples): peak rss 28.77 GB at 01:15 UTC (outer 0's target
solve), lowest free+inactive of the machine 9.0 GB at 01:23 UTC beside the #1146 h19 fix (about 7 GB).
