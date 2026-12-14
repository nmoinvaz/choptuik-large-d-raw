# fb: where the residual and the Newton step sit at two copy starts from F's 22-node state (#1153, h22)

Machine mm5. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Written 2026-12-14 07:54 UTC, before the runs start.

Order (t5, hc after 07:50 UTC): main's `hp/i1153/fblocks.py` (8b0eae05) with `--step` on F's converged 22-node state, twice, beside the walk
(nice 19, `--threads 2`, nothing saved, the walk untouched):

| case | command arguments after the state | what it is |
|---|---|---|
| w1 | `--D 3.010875 --Delta0 2.07836432381174638512461096187477000431994339892996666666666 --step` | W1's copy start (the walk's) |
| r1 | `--D 3.0109375 --Delta0 2.0793340200047192570406071399217768982717058229291 --step` | the reference: F's state moved to R1's D with the Delta0 R1 started from (the 21-node Delta of D 3.0109375, h22/README queue 2) |

State: `../F/nh31090625h22_D3.010906_M320.npz` sha256 c5a5eb4f1c213f64121eb15732416022621a7be4d40cbd819a5439ebf5f63a81.
Code: `fb.sh` (worktree choptuik-1153m, HEAD 449a5924): `i1153/fblocks.py` sha256 626cfd5df35949ed0e7cb1f38019cc3ff84a5d32c50b271830408d15eb2cf70c (git blob 0867f90a7c4c, identical to main 8b0eae05 and to the walk's worktree choptuik-1153o); it imports `Chart` and `start_state` from that worktree's `i1153/pilot.py` sha256 f98f4cde6165cefebc2e3bd416cd3b7840319e922b1af3be8ff65f28cb9990fa. The walk runs choptuik-1153o's pilot.py, which differs from it only in the nleq damping lines (diff checked 07:53 UTC), so the copy start is the same code.
Difference to R1 itself: R1's own run started from node_half's state of the 21-node row with that row's plan (2366 tilted steps); this reference keeps F's plan (2431 steps), as W1 does.
Rule after W1 converges with a miss (t5): W1's step mostly in the last two nodes or the horizon block, then the 23-node chart check (node_half on W1's converged state, pilot it_max 3; |Delta23 - Delta22| < 1e-7 clears the chart); otherwise a second start at 3.010875 decides.
Stop rule (mine): the walk's pcpu falling more than 10% below its 07:54 level (713% by top, 757% by ps; gamma's rii 893% by top), or the 2-sample top mean under 640%, or its call 2 taking more than 42 min (call 1: 37.0 min), stops both fblocks runs and reports.

Files: `forecast.md` (written before the launch), `w1.out`, `r1.out`.

Result so far (07:56 UTC): the residual part of both cases printed (forecast.md), the Jacobian step did not run: both processes were stopped at 07:56:32 by my stop rule (the walk and the gamma job each lost 11% to 15% of their CPU to the two runs). `w1.out` and `r1.out` end with job rc 143.

Second order (t5, hc after 08:00 UTC): main d96ad9d5 adds `--diff`; results in forecast.md (Forecast 2 and its scored sections), `diff_*.out`, `dircheck.py/out`, W1's call-1 checkpoint copied as `W1_after_call1_ckpt.npz`.
