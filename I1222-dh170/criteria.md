# I1222 criteria (written 2026-12-05 18:42 UTC, before any run)

## Premise (checked)

D 10000's tail is stored in `I1098-dh170/ladder/D10000/tail_a/` of the raw repository (raw 15af16aa0), from unit
`i1098-d10000`'s successor run (`d10000_a_170.sh`: hp f91c9c1e on site_A170, NK checkout 16166226, 8 threads, M 48,
kmax 23, `--jac_by 13..23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --outer 8`).

| item | file | value |
|---|---|---|
| start state (h13 released, h15-h23 held) | `release_ls_h13_D10000.0000.npz` | git blob d129c179af06 |
| its preconditioner (kfreeze 13) | `release_ls_h13_D10000.0000_pc.npz` | git blob 4d20e17d6eac |
| sequential outer records | `release_ls.jsonl` (`dDelta_full`, `dh`, `F` per harmonic) | h15 to h23 each released at outer 0 |
| sequential NK records | `nk.jsonl` (products, `t_jvp`, `pc_formed`) | |
| ladder record | `I1098-mac-a/ladder_records/D10000/direct_s.jsonl` | `Delta`, `err_sum` |

The sequential record changed Delta by 0.0 at every harmonic from h15 to h23 (`per_harmonic`): each outer step
evaluated the residual and the Newton step, found residual at most `--tol` and the step's dDelta at most `--ddelta`,
and released without a step ("residual and dDelta").

## What the test is, and what it cannot show

The joint release is `release_ls --joint 1 --harm 15,17,19,21,23`: one target system (kfreeze 23, every harmonic of
the group free), one inner system (kfreeze 13, the group held), one outer Newton step on all ten coefficients, with
release_ls's own stop rule and octo-double residual. From the h13 state the sequential h23 step IS this target
system at this state, because no step was taken between. So at the sequential stop rule the joint run is expected to
release at outer 0 without a step, and `Delta_joint = Delta_seq` then holds by construction, not by measurement.
The pass rule below still has content on the time side, and the control below can fail on the numbers that the
sequential record stores. A stop rule that forces a step (`--tol` and `--ddelta` tighter) is not run: it is outside
the 6 h limit with the control. What the test does not show: that a joint release gives the same Delta where the
sequential steps do move it.

## Pass rule (both must hold)

P1. `|Delta_joint - Delta_seq| <= err_sum`, with `Delta_seq` = `Delta` of the ladder record
(1.644930989750304408592326264127502935251) and `err_sum` = 4.3691984570253004e-26 of the same record.
`err_sum` is a sum of three kinds: `err_resid` 2.1332131887717e-26 (a first-order bound at k* = 15, gain x |F|, with
the re-converge's own move), `err_tail` 2.2358852682536004e-26 (an estimator: the pending first-order dDelta, counted
once for the run of harmonics released with no step between), `err_arith` 1e-30 (measured). It is not a rigorous
enclosure. Delta_joint is `delta_digits(z8, 40)` of the joint's final state.

P2. Joint wall time below the sequential sum 39663 s: the seconds from h15's outer 0 start to h23's outer 0 end in
`rls.log` and `nk.jsonl` (7578 + 16945 + 3182 + 5036 + 6922; `check_1222.py` recomputes it from the timestamps).
Joint wall time is from its first outer step's start to its end, with its preconditioner formed inside.

Reported with no pass role:
- Jacobian-forming time: joint against the sequential 6323.55 s (h17's only; h13's three forms of 6617 to 6840 s are
  before the start state). The sequential h17 also lost 25 products (about 9300 s) to the h13 preconditioner before
  it refreshed.
- GCR products: joint against the sequential 20 (h15), 25 + 3 (h17), 8, 13, 18 (h19, h21, h23).
- The joint step's dDelta against h23's recorded -2.235871e-26 (the same system at the same state).

## Control (can fail)

C1. The same code with the group {15} alone (h17-h23 left out, held at the state's values, `--joint 1 --harm 15`)
is the sequential h15 step. Its dDelta must equal the recorded h15 value -2.135348e-26 within 3e-31 (the sequential
h17 to h23 values spread by 1.4e-31).

C2. The joint's dDelta must equal the recorded h23 value -2.235871e-26 within 3e-31.

C3. So the joint's dDelta minus the left-out run's must equal the recorded -1.00523e-27 (h23's minus h15's, in
`release_ls.jsonl`) within 6e-31. A joint run that does not see h17 to h23 gives 0 here and fails.

The check script has `--mutate none|shift|slow|same|dd`: `shift` adds 5e-26 to Delta_joint (P1 must fail), `slow`
sets the joint wall time to twice the sequential span (P2 must fail), `same` replaces the left-out run by the joint
run (C1 and C3 must fail), `dd` adds 5e-30 to the joint's dDelta (C2 and C3 must fail). Each must exit 1. `--selftest`
runs `none` and the four on a synthetic joint run built from the sequential record (its Delta, h23's dDelta, a fifth
of its span; the left-out run with h15's dDelta): `none` exits 0, each mutation 1 (run 18:47 UTC, before any run of
A or C; an earlier wording of this paragraph took the sequential record itself as the joint run, which P2 would fail
by construction). The new code path is also checked against the old one at D 300 (group {15} with `--joint 1`
against the old `--harm 15`: the same records and the same state).

The sequential span is from h15's outer-0 start (01:20:38 UTC 1 Dec) to h23's outer-0 start (10:26:19) plus its
logged 6922 s: 39663 s. The logged step times alone sum to 39658 s; the 5 s are the saves between harmonics.

## Runs, limits, predictions

Both runs: dh170, `nice -n 10`, 8 threads, `--res od --inner nk --target nk --jac_by ...:qq --tol 1e-48 --tol_h 1e-44
--ddelta 1e-25 --kmax 23 --outer 1`, hp f91c9c1e (site_A170), Python as `d10000_a_170.sh`. Together at most 3 outer
steps and 6 h; a run past its cap is killed and reported as not finished.

| run | start | preconditioner | predicted | basis |
|---|---|---|---|---|
| A joint {15..23}, the pilot | h13 state | none loaded, formed at the first step | 7900 s (range 7400 to 9300) | residual 185 s + Jacobian 6324 to 6840 s + 3 to 8 products at 370 to 374 s |
| C left out {15} | h13 state | the h13 state's (as sequential h15) | 7600 s (range 6500 to 9000) | h15's 7578 s, 20 products |

A is outer step 1 and the pilot: its predicted end is printed before it starts. C runs after A. A's expected
outcome: released at outer 0 with no step, Delta_joint equal to Delta_seq to every digit, wall time about 0.2 of the
sequential sum, one Jacobian formed. If A is not released at outer 0 (a step is needed), that is reported as a
discrepancy and C is run only if its cap fits. The whole is about 4.3 h at the predictions.

A is run with no preconditioner loaded, not the h13 state's: the h13 one failed at 25 products for h17 (kfreeze 17),
and kfreeze 23 is further, so loading it would add about 9300 s of failed products before the same forming.

## Amendment 1 (23:25 UTC 5 Dec, after A and C, before the repeat of C)

C finished (3980 s, 20 products, `C_left15/`). C1 FAILS: the left-out dDelta is -2.131864e-26 against the recorded
h15's -2.135348e-26 (diff +3.48e-29, tolerance 3e-31). The inputs are the same as the sequential h15's: F
6.3195077899443995e-56 in every digit, the same preconditioner (state 2b593827eb41, kfreeze 13), the same 20 products,
the same flags, threads and site. The step differs: dh 2.3152435e-19 against 2.3161557e-19. The C1 tolerance was
taken from the spread of the sequential h17 to h23 values, so it did not allow for any run-to-run difference.
It stays at 3e-31. The check script is unchanged.

Open cause. H0: the solve is deterministic, and the difference to the record comes from how the sequential run reached
the state (one process after h13's step, the state in memory, not read from its file) or from its code. H1: the solve is
not reproducible from run to run (thread-order sums in the jvps).

Experiment: C2, the same command as C (`run_1222.sh C2_left15 15 1 auto`, own folder, same start state and
preconditioner, 8 threads), predicted 3980 s (C's wall), end about 00:35 UTC, inside the 6 h cap (02:00:52). It is
outer step 3 of at most 3.

Readings, fixed now:
- C2 dh and dDelta_full both equal C's to the last digit: H0 (deterministic). The gap to the record is then about
  history or code, and cannot be settled here.
- C2 differs from C in dh or dDelta_full: H1. Then C1's 3.5e-29 is a lower bound on the run-to-run spread, and the
  pending dDelta at this state is not fixed below that level by this solver.
- No threshold is moved. C1, C2 and C3 stay failed whatever C2 shows.
