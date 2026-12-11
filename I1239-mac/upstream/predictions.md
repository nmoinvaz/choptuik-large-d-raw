# Upstream-dependent PRs (3, 9's given z_1, 11): predictions, written before the runs (2026-12-10 ~21:45 UTC)

One build of the integration tree i1239s-int2: hp main 7e62c7827 + wip/i1239-anm (a19b9a1e6) + the given z_1
(e67825439) + PR 3 (0ee12f04f, 82315b6ef) + PR 11 (90d1f471b, 8f4fe82f7), with [patch.crates-io] multisolver at the local
merge of multisolver #44, #45, #46 (f4d0d5a) and multishoot at #109 (684dc55). Each check runs from its own worktree's
Python files (run_with_driver.py) on that kernel.

Revised at 2026-12-10 21:49 UTC, before any run: #1250, #1251, #1253 and #1254 went into main, so the tree is now main
acd31ca3a + the given z_1 (0bc3f117c) + PR 3 (57d30fee5, 23752d19c) + PR 8 (4af05ea49) + PR 11 (71f5aedf4, ce6ad32bc),
as integration commit 1734a44cc, with multishoot at 9425303 (#109 with its review fixes: a payload that panics on drop,
wrapping spin counters, helpers stopped after a failed spawn). The predictions below are unchanged. The checks run from the
branches' tips, which differ from the commits above only in newton_qd_check.py (an unused name removed): PR 3 at
96ff61aa6 and PR 8 at 26ab46255.

Revised again at 2026-12-10 22:34 UTC, before any run: multisolver 0.6.0 is on crates.io (#44, #45, #46 merged and released), so
the build takes it from there, and multishoot from #109's head (33b850f, then f8cac54, the second payload of a cascading panic leaked: the team, its review fixes, and multisolver
0.6.0), so the tree has one multisolver: integration commit d16ce28fc, with [patch.crates-io] for multishoot only.
The predictions below are unchanged.

Revised a third time at 2026-12-10 23:26 UTC, before any run: #109 is merged and multishoot 7.2.0 is on crates.io, so the build
takes both crates from crates.io with no patch (multisolver 0.6.0, multishoot 7.2.0, one copy of each in the tree):
the integration tree's next local commit after d16ce28fc. The predictions below are unchanged.

Revised a fourth time at 2026-12-10 23:41 UTC, before any check ran: the build of 3b99f12a4 (base acd31ca3a) was stopped during its
compile at 23:40 UTC, since #1255, #1256, #1263 and #1264 went into main. The branches are rebased onto main 908030e76:
PR 3 (579d98f74, ab119d827; conflicts only in python.rs's imports and tangent_q's signature line), PR 8 (9a3d1af66), the
given z_1 (6ee7b1458) and PR 11 (35d867503, 5fb96cea3), each patch otherwise the same (git range-diff). The build is
integration commit 4cc67bbb5, main + those commits, no local commit (main has multisolver 0.6.0 and multishoot 7.2.0).
The checks run from the rebased tips. One change: in main, weak_subspace_q and junk_subspace_q default to engine
"auto", multisolver's subspace::weak_subspace (#1255), and newton_qd's Python loop and its ladder path both call them
that way, so PR 3's 'all' and 'sel' cases remove multisolver's directions in both engines instead of the Python
iteration's. The number of junk directions in 'sel' may change; the predictions below are unchanged (PASS).

## PR 3, hp/newton_qd_check.py (start T75/pin5_D73.0000.npz, D 73.0, M 32, scan_qd's solver, tol 1e-50, it_max 12)
- far (ls dz, no directions removed): bit for bit. T81's log of the same start (old plan): 6 steps at lam 1, max |F|
  2.9e-28 -> 3.5e-15 -> 1.3e-25 -> 6.7e-26 -> 6.5e-37 -> 2.8e-47 -> 2.5e-53, converged. Expected the same pattern here
  (the plan now comes from DD::powr, so the digits may move), and the rust run's state, max |F| before and after, lam
  and max |dz| of every step the same bits as the Python loop's. PASS.
- F (ls F, Armijo 1e-4 on |F|_2): the full step raises |F| by 13 orders, so no trial down to 2^-8 decreases |F|_2:
  both refuse at step 0 (a lam 0 record, not converged), z unchanged. The check's sized criterion was rewritten before
  any run (the first draft required both to converge): both runs must end the same way, both converged or both stopped
  by a refused step, and within the Delta bound (here 0: no step taken). PASS, as both stalled at step 0.
- all (w 4): step 0 of phase 'all' raises max |F| above 0.3 of its value, so both switch to 'full' after it and converge
  in about 6 more steps; |Delta_rust - Delta_py| <= 10 max(last dz) (about 1e-47). PASS.
- sel (w 4, junk): both converge (tol or tol_dz 1e-45) to Delta within 10 max(last dz, 1e-48). PASS.
- control --mutate=state --cases=far,sel: the rust runs' residual reads the state rounded to double-double; the start is
  a double-double state, so the first step is the same, and the run stalls near 1e-32: not converged, fires in both.

## PR 9's given z_1, hp/series_check.py (lowD_D4.0000_M48.npz, N 8)
- plain, norefine, held: bit for bit, as before.
- given (z_1 = 1.25 times the Python loop's solved z_1, refine 1): z_1..z_8 bit for bit (z_1 is the given one on both
  sides; z_2..z_8 follow it through the same jets, LU and refinement). PASS.
- control --mutate=kappa: fires in all four cases (z_2..z_8 differ in given).

## PR 11, hp/team_check.py (I1087-mm5/D263/jump/jump_s_D263.0000.npz, D 263, M 32, ks 412, hmob 8, threads 4)
- HP_TEAM=1 (spin default and spin 0) against HP_TEAM=0: residual_s in octo- and quad-double the same bytes; the team's
  hz_sum count larger than rayon's (one per lane vector of each sum against one per sum). PASS.
- control --mutate=ulp (m_h's first entry one ulp up in the team runs): both residuals differ, fires.

## PR 8, hp/newton_od_check.py (added between 2026-12-10 21:40 and 21:44 UTC, before any run)
Planted pinned root: z* = T81/conv_pin5_D73.0000_D73.000000.npz (four parts and four zero ones), c = residual_o(z*),
PinnedO(s, c8=c), start z* rounded to double-double with Delta's leading part moved by 1e-16 of itself, tol 1e-60.
- py and rust both converge in 3 to 6 steps at lam 1 (the start is 1e-16 off; T81's quad-double run took 6 steps
  from 1.1e-7) and end within 10 max(last dz, 1e-100) of z*, the last dz near 1e-60 or below. PASS.
- control --mutate=offset (1e-30 added to the rust run's c[0][0]): the rust run converges to another root, at least
  1e-31 / max|J| from z*, far above its bound: fires.

## After the run: PR 3's all and sel missed (diagnostic, predictions written at 2026-12-11 00:57 UTC, before it runs)
In the run of 4cc67bbb5 neither engine converged in all (a 'all' step, a 'full' step, then a refused step) or in sel
(the first step refused), against the predicted convergence, and the control --mutate=state did not fire in sel: the
mutated rust run also stopped without converging, so both "ended the same way". Diagnostic: the same check, cases all
and sel, with the directions from the Python iteration in both engines (pr3/diag/pybasis.py, _weak_rust disabled), the
basis these cases had before #1255. If the multisolver basis is the cause, both cases converge in both engines here.
Prediction: p 0.5 that both converge; otherwise both stop as in the run, and the cause is in the cases themselves (the
removed directions or tol_dz), not in the basis.
Result (2026-12-11 01:05 UTC, pr3/diag/pybasis_all_sel.log, exit 0): with the Python iteration's directions neither case converges
either. all: py 3 steps (lam 0.0625, 1, 0.25, then refused), rust 4 (0.125, 1, 0.5, 0.0625, then refused), Delta
within 2.3e-14; sel: both refuse the first step, as in the run. So multisolver's basis is not the cause: from this
start the deflated phases do not converge in either engine with either basis, and the sel case cannot tell a broken
run from a good one, since its reference stops at step 0.
