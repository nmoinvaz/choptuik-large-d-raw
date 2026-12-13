# I1153-mm5/frontier/D3.0109375c: copy-start pilot at D 3.0109375 from the fresh seed nh3110f (t5's frontier test)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 13:17 UTC 2026-12-13 (hc). Question: does the order of the walk's start (parabola plus hold, error linear in h
at 2.5e-4 spacing) limit the frontier? The start here is a copy: dh610's `nh3110f` (sha256 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45, the converged D 3.0110
M 320 fresh-plan seed) at the new D 3.0109375, on its own plan and valley angle, with Delta0 2.0793338098722525616665132685094832042112741796935
(the Delta the failed 3.0109375 build used).

Tool: `hp/i1153/pilot.py` at worktree choptuik-1153w 59e8fc15 (t5's rev is ba394245; `--D`, `--Delta0`, `--min_cut` exist in both),
venv-1274, 10 threads, chart A 0.00145 (read from the state's meta: 0.00145).

Start check (`chk/`, `--it_max 0`): state 0 must read |F| 3.89e-02, 2013 tilted steps, margin 5.840e-04. A difference stops the work.

Run: `python i1153/pilot.py nh3110f.npz . --D 3.0109375 --Delta0 2.0793338098722525616665132685094832042112741796935 --tag nh3109375c --threads 10 --it_max 8 --min_cut 2`.

Stops: --min_cut 2 (a call that cuts |F| by less than 2 ends the run), --it_max 8, the default hard stop.

Verdict rule (t5, written before the run): call 1 cut of 10 or more at line-search factor 1: the predictor's order limits the
frontier. A cut under 2: that is refuted.

At convergence Delta must lie within 1e-6 of Delta0, else report and stop (another branch). If it does, run
`--replan --replan_all` on the converged state and re-converge into this folder.

Files: `forecast_D3.0109375c.md` (written before the run), the pilot's logs and states, `chk/` (the start check).

Replan (t5 15:28 and 15:49 UTC): when `nh3109375c` ends, `chainA_rp.sh` (copied here) checks that
`nh3109375c_D3.010937_M320.json` has converged True and |Delta - Delta0| <= 1e-6, then runs
`python i1153/pilot.py nh3109375c_D3.010937_M320.npz . --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh3109375cf --tol 1e-26 --floor_cut 10 --threads 10`
(the flags of nh3150f and nh3115f; `--tol 1e-26` per t5's 15:49 order, since pilot.py's default is 1e-28). Its log is `run_rp.out`, its
outputs are `nh3109375cf_*`. The check's verdict, or the reason it did not start, is in `probe_stop.txt`.
The check was tested on nh3150f's json: it says yes on the true Delta, and no on a Delta0 1e-3 off and on a missing npz.

Chain change (16:42 UTC): call 7 cut |F| by 16.8, so the floor rule could not fire before the 8-call cap. `chainA_rp.sh` was replaced by
`chainA_rp2.sh` (+ `chk_rp.py`, both copied here), which also accepts reason it_max with |F| below 1e-26. Both scripts are in this folder; the first never ran past its wait.
