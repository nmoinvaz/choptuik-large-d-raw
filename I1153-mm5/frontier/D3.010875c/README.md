# I1153-mm5/frontier/D3.010875c: second copy-start pilot, D 3.010875 (h 1.25e-4) from the fresh seed nh3110f (t5's order, lane B)

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB), terminal t56. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Order: t5, 14:35 UTC 2026-12-13 (hc), after the D 3.015 rii and its report. Question: does a full Newton step still hold at twice the
step of `../D3.0109375c/` (h 1.25e-4 from the same seed instead of 6.25e-5)? If so the walk can move by 1.25e-4 per point, and a
converged D 3.010875 is also the next frontier point.

Start: dh610's `nh3110f` (sha256 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45, the converged D 3.0110 M 320 fresh-plan seed, as
recorded in `../../weak/README.md` for `I1153-dh610/nh/D3.0110f/nh3110f_D3.0110_M320.npz`; this machine's copy is `Z1_nh3110f.npz`, whose hash I took today)
at the new D 3.010875, on its own plan and valley angle, with Delta0
2.0783652205595286056222484012230720381337854811486 (the parabola's value from dh610's D3.010875f build).

Tool: `hp/i1153/pilot.py` at worktree choptuik-1153w 59e8fc15 (t5's start-check numbers are from its rev 5936ee3b2; the sibling start check at
59e8fc15 matched t5's to all digits), venv-1274, chart A 0.00145 (the state's meta, as in `../D3.0109375c/`), lane B's budget of 8 threads.

Start check (`chk/`, `--it_max 0`): state 0 must read |F| 7.81e-02, 2013 tilted steps, margin 5.808e-04. A difference stops the work.

Run: `python i1153/pilot.py nh3110f.npz . --D 3.010875 --Delta0 2.0783652205595286056222484012230720381337854811486 --tag nh310875c --threads 8 --it_max 8 --min_cut 2`.

Stops: --min_cut 2 (a call that cuts |F| by less than 2 ends the run), --it_max 8, the default hard stop. At convergence Delta must
lie within 1e-6 of Delta0, else report and stop. If it does, run `--replan --replan_all` on the converged state and re-converge
into this folder. Each call is reported with c = |F_new| / |F_old|^2 and pushed to raw.

Files: `forecast_D3.010875c.md` (written before the run), the pilot's logs and states, `chk/` (the start check).

Result: the run ended at call 4 (17:08:54 UTC), reason cut (`--min_cut 2`), converged False, |F| 1.559e-4, Delta - Delta0 = -3.489e-07; see the end of `forecast_D3.010875c.md`.
