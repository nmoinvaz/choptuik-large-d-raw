# I1153-dh610/nh/D3.0110f: seed 3.0110r on a full replan, M 320 (the planted truth against mm5's re-solve)

Machine: dh610, issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order: t5's hc of 03:10 UTC 13 Dec 2026.
Input: `nh/D3.0110/nh3110r_D3.0110_M320.npz` (sha256 49e2ffde86ee8182...). Code: worktree `~/Source/choptuik-1153-nhf` at 82a1c9cf (the walk branch at fcf6368e merged with main 59e8fc156, so pilot.py has `--replan_all`); the junk chain keeps running in the unmodified walk worktree.
Pass (t5): the "every segment replanned" line equal to t5's (2531 -> 4584; [0.0025, 0.005] 91 -> 364; the three outer segments 81, 80, 80 -> 339, 336, 336, within a few steps), converged (|F| < 1e-26 or the floor rule), Delta within 1e-12 of mm5's re-solve 2.080300593658387 (I1274-mm5/D3.011_M320r, raw f3c89c828).
`desk_nh15f.md` holds the forecasts, written before each run. `check/` holds the plan-only checks (`--it_max 0`).

## Result (13 Dec 2026)
Converged at call 3 (reason tol, 14421 s, 03:33:55 to 07:27:09 UTC): |F| 6.40e-07, 3.35e-12, 3.45e-22, 4.55e-28; Delta 2.0803005936583870839454893927032852556608211009845, equal to mm5's re-solve 2.080300593658387 to 1e-15. The "every segment replanned" line reads 2531 -> 4584 (91 -> 364 in [0.0025, 0.005], 81, 80, 80 -> 339, 336, 336), equal to t5's. The state `nh3110f_D3.0110_M320.npz` has sha256 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45 (2016 tilted steps in its plan, 2013 used). The checkpoint file is not in the push.
