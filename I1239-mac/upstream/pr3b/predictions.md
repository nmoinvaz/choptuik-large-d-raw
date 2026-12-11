# PR 3's check with F, all and sel from the D 4 state: predictions, written 2026-12-11 01:11 UTC, before any run

Coordinator's ruling (01:20 UTC): take all and sel from a stored converged state where the deflated phases converge,
require every case with a control to converge, and the control --mutate=state must fire in every case. newton_qd_check.py
at 1d54d2778 (wip/i1239-newton-qd): far keeps T75's D 73 start; F, all and sel start from
data/lowD_states/lowD_D4.0000_M48.npz (deflated_check.py's state; D 4, M 48, L 1921), Delta +1e-6, the solver as
stored (kt 36, kc 60, ks 100, no kfreeze), planned from the state at 1e-32, hmax 0.05; tol 1e-50, it_max 12. Every case
must converge in both engines. The kernel is the installed release build of 4cc67bbb5 (newton_qd_check.py is Python
only; the kernel's code of this branch is the same).
- far: the same lines as upstream/pr3/newton_qd.log (6 steps at lam 1, bit for bit, converged). PASS.
- F: Armijo accepts full steps from a 1e-6 offset; quadratic convergence to 1e-50 in 4 to 7 steps in both engines,
  Delta within the bound. PASS, p 0.75.
- all: 'all' runs until |F| stops falling by 0.3, then 'full' converges; both converge, Delta within the bound.
  PASS, p 0.7.
- sel: the junk directions (|Delta component| < 1e-2 among the 4 weakest) are frozen; the run ends at tol 1e-50 or at
  a projected correction below tol_dz 1e-45 (junk floor), both engines converged, Delta within the bound. PASS, p 0.6.
  The risk: the trial rule refuses as it did at D 73.
- control --mutate=state, all four cases: the rust run's residual reads the state rounded to double-double, so it
  stops near 1e-32 without converging, while py converges: fires in every case (4 differences), p 0.9 given the
  unmutated cases converge.
If F, all or sel does not converge unmutated, the next stored state tried is another lowD state; if none converges,
stop and report.

## 2026-12-11 01:33 UTC: the D 4 run stopped; a pilot at D 30 (written before it runs)
The run above was stopped at 01:33 during case F: far's lines were as predicted (6 steps at lam 1, bit for bit,
converged), but at L 1921 a quad-double step takes minutes, so F, all, sel and their control would not end by 02:29.
Next stored state: data/bench_variants/states/bench_D30.0688_M32.npz (D 30.068824, M 32, 5 nodes 0.3-0.7, L 769 as at
D 73, kc 414, kfreeze 13, converged in double-double at max |F| 9.2e-28), Delta +1e-6. Pilot: --cases=all,sel
--lowd=<that state>, unmutated, one run (pilot/). Prediction: both cases converge in both engines, p 0.5 (D 30 lies
between D 4, where deflated_check's phases converge in double-double, and D 73, where these did not); a step takes
about 11 s as at D 73, so the pilot ends in about 10 min. If they converge, the full check and its control run on it.

## 2026-12-11 01:49 UTC: pilot result, and the D 4 run again, detached (written before it starts)
Pilot (pilot/all_sel_D30.log): at D 30 case all took one step at lam 0.5 in 'all', then 'full' refused its first step,
in both engines (Delta within 7.7e-22 of each other, last dz 0.3 in py and 2.0e-3 in rust): not converged, so the
D 30 state cannot serve. 8 min per engine per case. Stopped during sel.
The D 4 run (the predictions of 01:11 above, unchanged) starts again in run2/, detached, at 1d54d2778: the full
check, then --mutate=state on every case, each capped at 4 h (gtimeout). Expected: about 1.5 h for each of the
two, as a quad-double step at L 1921 takes about a minute and a half.
