# I1153-mm5/frontier/tangent: the tangent predictor's start from nh3109375cf, planted at D 3.011 and real at D 3.010875

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 18:28 UTC 2026-12-13 (hc), queued for the first of the two running lanes (`../D3.010875pj/`, `../D3.01090625c/`) to end, pass or fail. The tool is
`hp/i1153/tangent_start.py` (main 2a6d787fc; the worktree choptuik-1153m moved from b9389911 to 2a6d787fc at 18:29, whose hp code differs by this one new file; the two
running pilots had loaded b9389911's code before). Kernel probe, 18:29: `hasattr(hpkernel.Solver, 'tangent')` is True (venv-1274).

Step 1 (one call): the state nh3109375cf (D 3.0109375, converged and replanned, `../D3.0109375c/nh3109375cf_D3.010937_M320.npz`), one f64 Newton step on its own plan,
`Solver.tangent` for dz/dD, and the start z + h dz/dD at D 3.011 (planted: dh610's converged nh3110f is the truth there) and at D 3.010875 (real; Delta0
2.0783657248774486745200736926125732060933282014211). The check at each D: tangent |F| at most a tenth of the copy's; the control z - h dz/dD must exceed a tenth of the
copy's. t5's dry numbers on its Mac: state |F| 1.272e-28 (2366 steps), copy |F| 3.957e-02 at 3.011 and 3.919e-02 at 3.010875.
Step 2, only if step 1 passes: `pilot.py` from the tangent's D 3.010875 start in `../D3.010875t/` (`--tag nh310875t --tol 1e-26 --min_cut 2 --it_max 8`, no `--D`, no `--Delta0`); Delta
bar 1e-6 against Delta0; replan after a pass.

Files: `forecast_tangent.md` (written before step 1), `chain1.sh`, `tan3109375_*` (the tool's log, json and start states).

Truth state at D 3.011: dh610's `I1153-dh610/nh/D3.0110f/nh3110f_D3.0110_M320.npz` (903450 bytes, sha256 6c773147...315e45), read here from the copy `i1274-scratch/states/Z1_nh3110f.npz`,
which has the same sha256 as the object in origin/main of the raw-data repository (checked 18:30 UTC); the live raw clone has no I1153-dh610 folder.

Result (19:11:45 UTC): step 1 exit 1: FAIL at both D, controls fire. Tangent max |F| 4.44e-02 at 3.011 (copy 3.96e-02, ratio 1.12) and 0.942 at 3.010875 (copy 3.92e-02, ratio 24). At 3.011 against the truth,
the tangent's centre f0 error is 4.53 (copy 8.60). Step 2 not run. Tables and readings in `forecast_tangent.md`.
