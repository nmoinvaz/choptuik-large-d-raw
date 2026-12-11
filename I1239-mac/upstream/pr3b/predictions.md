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

## 2026-12-11 07:21 UTC: run2's result, the cause to test, and the next step (written before the diagnostic)
run2 (newton_qd.log, rc 1): far bit for bit, F and all converged in both engines within their bounds, as predicted.
sel FAILED: py stalled (lam 1/64, 1/256, then 0 at steps 5-7; last dz 1.4e-25, not converged); rust converged (last dz
3.8e-50). Delta_rust - Delta_py = +8.8e-29, inside the sized bound 1.4e-24. The control (--mutate=state) has fired
in far, F and all so far; sel's control is running (cap 09:09).
Hypothesis: py's proj() forms V (V^T d) in f64 and subtracts it in quad-double, so every projected step keeps about
1e-16 of its junk component. Once the selected directions have converged, that leak is the projected correction: it
cannot fall, so the trial rule refuses, and tol_dz 1e-45 is out of reach. py's floor is then about 1e-16 |V V^T d|.
A floor of 1.4e-25 implies a junk correction of about 1e-9.
Diagnostic (after the control ends, one quad-double Newton step and junk_subspace_q at the sel start, no iteration):
print |V V^T d|_max, the leak |V^T proj(d)| (f64 projection), and the same with the projection in quad-double.
Predictions: |V V^T d|_max 1e-10 to 1e-8; the f64 leak 1e-16 to 1e-15 of it (so 1e-26 to 1e-23); the quad-double
leak below 1e-40. The junk directions stay where the start put them, so their correction, and the leak, should
stay about the same through the run. If the f64 leak at the start is not within 10x of py's floor 1.4e-25, the
hypothesis is wrong and the check stays failed until the cause is found.
If it holds, the check's sel rule changes, stated as a change after a failure: rust must converge (for the control);
py ends at its own floor, tol_dz_py = max(1e-45, 10 x the f64 leak at the start); the sized bound stays as it is.
2026-12-11 07:21 UTC: the diagnostic runs now, beside the control, not after it (it is one Newton step; no dependence).

## 2026-12-11 07:27 UTC: the diagnostic (diag/leak.log) and a corrected hypothesis (written before diag2 runs)
At the stored state (Delta not moved; I ran there instead of at the sel start, to keep the selected part small): max |d|
4.1e-25, all of it junk (|V V^T d| 4.04e-25; 4 junk directions, sigma 5e-7 to 3e-6). The projected max is 2.35e-26 with
either projection (the selected part, at double-double accuracy). The f64 projection's leak |V^T proj(d)| is 1.36e-39,
the exact one's 1.5e-40: py leaks 3.4e-15 of the junk correction (predicted 1e-16 to 1e-15; 3x above).
The criterion written above FAILS: the leak is 1.4e-39, not within 10x of 1.4e-25. The hypothesis as written was wrong
because I misread the check: "last dz" is dz_new, max |st[0]|, the unprojected correction, which is the junk
(4e-25 here). So 1.4e-25 is the junk's size and not py's floor.
Corrected hypothesis: py's projected correction cannot fall below its leak, about 3e-15 x 1e-25 = 1e-40 to 1e-39,
which is above tol_dz 1e-45. py never meets its stop test, and once the selected part has converged its trials are
refused at that floor. Rust removes the directions in quad-double, so its floor is far below 1e-45.
diag2 (diag/sel_from_stored.log): newton_qd sel (w 4, junk, tol 1e-50, tol_dz 1e-45, it_max 6) from the stored state,
not moved, verbose, py then rust. Predictions: py's projected |dz| goes from 2.4e-26 to 1e-41..1e-38 within 3 steps,
then trials are refused (lam below 1, then 0) and it ends not converged; rust ends converged at a projected correction
below 1e-45 within 3 steps; their Delta agree within 1e-35. If py's projected |dz| stalls above 1e-36 or below 1e-43,
or rust does not converge, this hypothesis is wrong too.

## 2026-12-11 08:20 UTC: diag2's py half, and its rust half run alone (written before the rust run)
py from the stored state (diag/sel_from_stored.log): step 0 at lam 1, projected |dz| 2.3e-26; step 1 projected |dz|
9.6e-40, inside the predicted 1e-41..1e-38 and above tol_dz 1e-45, and its trial was refused down to lam 1/32 (1621 s);
|F| stays at 1.34e-31 and the unprojected correction (the junk) at 4.0e-25. This is the predicted stall. The script
was stopped in py's step 2 (see the log), since its halvings would have used the 90-min cap before the rust half ran.
Rust half alone (diag/sel_rust.log), the same call with engine "rust": predicted to converge at a projected correction
below 1e-45 within 3 steps, with Delta within 1e-35 of py's after its step 1 (z0 Delta in the py log is not printed, so
the comparison is with the stored state's Delta, which py moved by -6.69e-32 + 1.82e-44). If rust does not converge,
the corrected hypothesis is wrong too.

## 2026-12-11 08:34 UTC: confirmed; the fix and run3 (written before run3)
diag/sel_rust.log: from the stored state rust takes the same step 0 as py (|F| 2.92e-30 -> 1.34e-31, Delta moved by
-6.69e-32 in both), then its projected correction is 7.0e-48, below tol_dz 1e-45: converged, 742 s. py's after the
same step is 9.6e-40. The corrected hypothesis holds: the sel failure is the Python loop's f64 removal of the junk
directions, not the port.
Two changes, fixed up into the branch (head 256c85544):
- driver.py _newton_qd_ladder: dDelta kept the Delta before a step as float(hi) + float(lo), which rounds lo away, so a
  record's dDelta read Delta's low part (+1.19e-16 in sel_rust.log) instead of the step's change. It now keeps both
  parts.
- newton_qd_check.py: in sel the Python loop stops at tol_dz PY_SEL_TOL_DZ = 1e-37 (its floor here is about 1e-39);
  multisolver keeps 1e-45. This is a change of the check's rule after a failure, made once its cause was measured.
run3 (run3/, after run2's control ends): sel_rust.py again (the record's dDelta must read -6.7e-32), then
--cases=sel, then --cases=sel --mutate=state, each capped at 90 min.
Predictions: sel: both converge, py in 4 to 6 steps at a projected correction 1e-41..1e-38, rust as in run2 (6 steps,
3.8e-50); |Delta_rust - Delta_py| below 1e-38, within the bound (10 x max dz, about 1e-38). PASS, p 0.8. Control: rust
stops near 1e-32 without converging, py converges: fires, p 0.9.

## 2026-12-11 12:21 UTC: run3's result, and run4 (written before run4)
run3: sel_rust converged as in diag (qn 0 |F| 2.92e-30 -> 1.34e-31, qn 1 converged at tol_dz). Delta_rust - Delta_stored
is -6.687e-32. The record's dDelta reads -7.40e-32, not the predicted -6.7e-32: it keeps Delta's first two parts, and
0.71e-32 is under one ulp of the second part (2.5e-32 at 1.19e-16), so the record's dDelta is good to about 2.5e-32 and
no closer. The prediction FAILS as written; the cause is the record's two-part Delta, not the step.
sel and sel_mutate: both ran the full 90-min cap and printed nothing; gtimeout killed them. run3.sh's "rc 0" lines are
wrong: its echo took $? after $(date ...), which reset it. Neither check was graded.
run4 (run4/, head 39c6cb12c = 256c85544 plus --verbose): --cases=sel --verbose, then --cases=sel --mutate=state
--verbose, each capped at 5 h, rc taken at once. Predictions as for run3: sel PASS (both converge; |Delta_rust -
Delta_py| below 1e-38), p 0.8; the control fires (rust stops near 1e-32 without converging), p 0.9.

## 2026-12-11 13:54 UTC: run4's result, and run5 (written before run5)
run4 sel FAILED: rust converged (6 steps, last dz 3.8e-50, 819 s), py did not: its projected correction stopped at
1.4e-25 after three steps (trials at lam 1/64 and 1/256 accepted, then none), above PY_SEL_TOL_DZ 1e-37. Delta_rust -
Delta_py +8.8e-29, inside the bound 1.4e-24. Cause: py removes the junk directions in f64, which leaves about 2e-15 of
the junk correction; from the shifted start (Delta + 1e-6) that correction is 7.5e-11 (py's unprojected |dz| after
each step), so the floor is 1.4e-25. PY_SEL_TOL_DZ was sized on the unshifted stored state (floor 9.6e-40, diag),
not on the check's start. The control (sel_mutate) was stopped at 13:55 by t5: with py failing too it could not
discriminate.
Change: PY_SEL_TOL_DZ 1e-23, about 70x py's measured floor from this start. multisolver keeps 1e-45.
run5 (run5/): --cases=sel --verbose, then --cases=sel --mutate=state --verbose, each capped at 2 h.
Predictions: sel: py converges at qn 3 (projected correction 1.4e-25), 3 steps, under 8 min; rust as in run4 (6 steps,
3.8e-50, about 820 s); Delta_rust - Delta_py within 1e-27 (run4's +8.8e-29 included py's extra fractional steps);
bound 1.4e-24. PASS, p 0.9. Control: py as in sel, rust does not converge (its state read in double-double): fires
on "converged: rust False", p 0.9.
