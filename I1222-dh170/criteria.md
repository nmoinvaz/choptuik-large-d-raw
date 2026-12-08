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

## Amendment 2 (00:42 UTC 6 Dec, t5's order after the close; before any run of it)

Question: is the pending dDelta of the joint release (-4.958700e-27 at 5 products, A) a truncation of the GCR solve,
or does the solve settle elsewhere (the sequential record's -2.235871e-26 or a third value)? The solve at h13's state
has near-null directions, and A stopped at 5 products with an update of 7.4e-15 (relative), where the sequential h23
stopped at 18 with 3.0e-32.

### Runs

Both: same start state (h13, blob d129c179af06), same flags as A (`--harm 15,17,19,21,23 --joint 1 --kmax 23 --jac qd
--jac_by 15:qq,...,23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --outer 1`), 8
threads, `nice -n 10`, one after the other (at most 8 threads in all). New flags (code on `wip/i1222`, unmerged):
`--nk_long 1` (the target step's GCR is not refreshed at its product limit, and logs one `product` record per product to
nk.jsonl), `--nk_step_tol -1` (the update test never holds, so GCR runs past its usual stop), `--nk_max` (products),
`--nk_cap_s` (seconds), `--nk_stall`. Every other path is unchanged, checked bit for bit at D 300.

| run | preconditioner | products | wall cap | role |
|---|---|---|---|---|
| S (settled) | A's, from `A_joint/*_pc.npz` (sha256 d5b4b553...), kfreeze 23 | at most 60 | 5400 s of GCR, checked after each product | t5's items 1 to 3 |
| K (control) | the h13 state's (as run C), sha256 35ca1dc3... | 5 | none | t5's item 4 |

A's preconditioner is loaded, not formed again (6867 s). S's first 5 products are then A's solve with the stop rule
removed.

### Fixed now

1. Logged after every product: j, the pending dDelta (the Delta entry of the scaled iterate, as `dDelta_full` is
   taken from the step), the relative residual |r|/|b|, the relative update, and seconds since the first product.
   The last product's dDelta must equal the record's `dDelta_full` bit for bit (R0).
2. Cap: S stops at 60 products, or after the first product that ends at or after 5400 s since the first product
   began (so up to one product, about 190 s, over), whichever is first. It also stops at the floor (below).
3. Floor rule. The existing code has several; t5's order does not say which. I read it as the GCR stall test of
   `gcr_q`: stop when |r|/|b| after product j is above half its value after product j-15 (checked from j = 16). The
   planted GMRES plateaus in form_s_nk_test.py last 11 to 13 products, so 15 passes a plateau. The stop is logged as
   `stalled`. If t5 meant another rule, S's log still holds every product, and the read-out below applies to them.
4. Settled: five consecutive products j..j+4 such that the pending dDelta before product j (0 for j = 1) and after
   each of the five lie in a range under 1e-29 (max minus min, strict). This is the stricter reading of "changes by
   less than 1e-29 over 5 consecutive products": it also bounds each of the five updates. The first such window
   gives the settled value, the dDelta after its last product. The run does not stop there; it goes on to its stop,
   and the report gives the settled value, the final value, and whether the final value left the window's range by
   1e-29 or more ("settled, then moved"). If no window exists: never settled, with the last 5 values and the trend.
5. Report: the settled value against A's -4.958699869359814e-27 and the sequential h23's -2.2358705327455252e-26
   (the record's, "-2.235871e-26"), as differences. Class by the difference at 1e-28 (170 times below the 1.74e-26
   gap): within 1e-28 of A's is "the 5-product class"; within 1e-28 of the sequential's is "the sequential class";
   otherwise "neither". 1e-28 is above the 3.5e-29 history gap seen at C1.
6. Control K must fire: K's dDelta after product 5 has the sign of A's and lies within a factor 3 of it (between
   -1.49e-26 and -1.65e-27), and differs from S's settled value by more than 1e-28. This is a prediction with a weak
   basis (a different preconditioner changes the iterates); if K does not fire it is reported as a failed control and
   S still stands (S's own checks are R0 and R1). If S's settled value is within 1e-28 of A's, or of K's product 5, I
   say so: then the 1.7e-26 is not GCR truncation.
7. R1, S against A: S's product 5 equals A's solve in dDelta (-4.958699869359814e-27), |r|/|b| (2.8713633582754983e-32)
   and relative update (7.419686202181725e-15), bit for bit (same preconditioner file, state, system, and C and its
   repeat were bit-identical). A difference is reported with its size; it is not tolerated silently.
8. No claim beyond what S shows about which value is right. The ladder record is not touched. `wip/i1222` stays
   unmerged.

### Checks

- `check_1222b.py --selftest` runs the rules on planted dDelta sequences and must exit 0, and each mutation must
  exit 1 (`--mutate=jitter` +-3e-29 alternation must not settle; `drift` 4e-30 per product, every update under 1e-29
  but the window range 2e-29, must not settle; `plateau` must settle at the planted window; `last`, a changed last
  dDelta, fails R0; `a5`, one ulp off at product 5, fails R1; `ctlsame` and `ctlsign` fail the control).
- D 300 smoke before D 10000: `--nk_long 1` from the h23 state with `--harm 25,27 --joint 1` (as the stored nk2_new
  run): the product 2 dDelta equals 1.0420840462305335e-19 bit for bit, the last product's equals `dDelta_full`, and
  without the new flags the output equals nk2_new's. Control: the same with `--nk_step_tol 1e-12` must stop at 2
  products (no product past the usual stop).

### Predictions (written before the run)

K: about 1350 s (about 390 s of loading and the residual, 5 products at about 190 s). S: about 5900 s to the cap, less
if it stalls. I have no prediction for S's value.

### Amendment 2a (00:52 UTC 6 Dec, before S and K; no criterion above changes)

Code: `wip/i1222` a0a2bfeb, pushed. D 300 check, `smoke_d300_long/` (13 PASS): the default path is bit-identical to
before; the long path logs each product, keeps an unconverged solve, and ends the release after the step, which is
logged (`long`, `step_taken` false) and not taken; its control stops at 2 products. Selftest of `check_1222b.py`
passes, and each failing mutation exits 1 (a NaN window does not settle).

What D 300 shows, which bears on S: with the update test off, GCR sat at the residual floor (|r|/|b| 8.8e-33 from
product 2) with the pending dDelta unchanged to the last digit for 5 more products, then the iterate blew up (products
8 to 12: 2e-10, -2e11, -3e30, 5e52, -2e70). The settle rule of item 4 fires on that run at product 6 on the right value,
and the report then says "settled, then moved". Every sequential D 10000 solve ended at |r|/|b| of 1e-33 to 1e-32, so
S probably reaches the floor within a few products and may blow up past it; the floor stall of item 3 (15 products
without halving) fires only well after the floor, so S's tail may be noise. Item 4 reads the first window, so a blow-up
after it does not change the settled value, and a blow-up before any window is reported as never settled. The
readings are fixed as written above; no threshold or rule moves.

Launch: `chain_1222b.sh` (S, then K when S ends) as unit i1222s, `run_1222b.sh` with `S_settled` (A's preconditioner,
sha256 d5b4b553, 60 products, cap 5400 s, stall 15, predicted 5900 s) and `K_h13pc` (the h13 preconditioner, 5 products,
predicted 1350 s). The process timeouts are 9000 s and 3000 s.

### Note 2b (00:52 UTC 6 Dec, S running since 00:51 UTC; no rule changes)

t5 confirmed the stall-15 reading of the floor rule (the GCR form of AGENTS.md's "a step that cuts max|F| by less than 10x
ends the run"), and ordered that a blow-up after the settle window is reported as "settled, then moved" with the product
where it turned; the settled value counts only if the window closed before the turn. `check_1222b.py` now prints the first
product out of the window (selftest case `blow`, windows closing at 17, turn at 21). Nothing in items 1 to 8 changes.

## Amendment 3 (20:03 UTC 8 Dec, t5's order "neither (a) nor (b) yet"; before any run of it)

Question: is the reported |r|/|b| of the joint solves the true residual of the system, so that A and the sequential
h23 are both converged and differ because the block is near-singular, or not? #1222 stays open and `wip/i1222`
unmerged. Nothing in Amendments 1 to 2b changes.

- Cause 1: the reported |r|/|b| is not the true residual (an operator error, or a drifting recurrence). Not all solves
  are converged.
- Cause 2: all are truly converged and the block is near-singular, so the pending dDelta depends on the preconditioner.

### Step 0: which residual the GCR stop uses (`gcr_q`, `hp/form_s_nk.py`)

- Right-preconditioned GCR. The reported rr = |r[0] + r[1]|_2 / |b|_2 (865 entries) is the residual of A x = b in the
  operator A = the finite-difference jvp (not the exact J), unpreconditioned, in one norm.
- It is recurred (`r -= c w`), never recomputed from b - A x. Stop: rr <= 1e-26 and the update <= 1e-12 (the update
  test is off under `--nk_long 1`). Stall: |r| above half its value `stall` products earlier.
- So rr can differ from the true residual |F + J s|/|F| in two ways: recurrence drift (r against b - A x), and
  operator error (A against J). Both are measured below.

### Recorded before any run (not predictions)

Same system for all four: A, S and the sequential h23 share F (max |F| 7.655712024843051e-56) and J at the state z0
(blob 00374a43...).

| solve | pc (kfreeze, sha256) | jvp | products | reported rr | pending dDelta |
|---|---|---|---|---|---|
| A (and S, products 5-20) | 23, d5b4b553 | forward 2^-210 | 5 | 2.8713633582754983e-32 | -4.958699869359814e-27 |
| sequential h23 | 17, 893da076 | central 2^-210 | 18 | 1.1332235167181973e-32 | -2.2358705327455252e-26 |
| sequential h15 | 13, 35ca1dc3 | central 2^-210 | 20 | 1.2118483552076763e-32 | -2.135347836365269e-26 |
| C (kfreeze-15 target) | 13, 35ca1dc3 | forward 2^-210 | 20 | 7.633366373692515e-33 | -2.1318637598302188e-26 |

K (h13 pc, kfreeze-23 target) stalled at rr 0.99999986. Confound: the pc and the jvp type differ together between
A and the sequential. The runs below do not separate them; an optional run with A's pc and the central jvp would.

### The operator for the true residual

Central difference at h = 2^-140, J s = (F(z + h u') - F(z - h u')) a / 2h with u = a u', max |u'| in [1/2, 1). Its
truncation is O(h^2) and its rounding 2^-424 a / h; both are about 1e-46 of |F| for a = 5e-16 (planted P1). The
solves' h = 2^-210 gives, for the same a, a forward truncation (h/2) a F'' and a rounding 2^-424 a / h of about
1e-25 of |F|, an order above their stop (1e-26) and six above the reported 3e-32 (planted P4). No installed
hpkernel build has `jvp_s` (the exact J s), and a build needs about 15 min and 8 GB, so it is not used. Per step, with
`--also`: rho_f210 (or c210) against the solve's own rr is the recurrence drift (same operator); rho_c140 against
rho_f210 is the operator error; rho_c140 is the true residual. Operator convergence is checked on s_A: rho_c130 within
a factor 2 of rho_c140, otherwise the readout stops (the central operator is not converged at 2^-140).

### Planted truth (run before the real data; `hp/form_s_trueres_test.py`, `wip/i1222` e7ad686d)

Stub system with a known J (n 16, three weak directions 1e-40 up), F0 = -J s* (5e-55), rounding noise 2^-424 per entry,
exact step s* in the weak subspace (entries 5e-16). Rule: each line prints, any FAIL exits 1.

| check | result |
|---|---|
| P1 s*: central 2^-140 rho at most 1e-30 | 1.5e-46 PASS |
| P2 s* + a weak-direction error of exact rho 1e-28: measured within 10% | 1.000e-28 PASS |
| P3 control: s* x 1.001 gives 1e-3 (within 1e-6), s* x -1 gives 2 (within 1e-3) | 1.000000e-3, 2.000000 PASS |
| P4 forward 2^-210 on s*: rho at least 1e-28 (the operator's error is seen) | 2.6e-25 PASS |
| P5 `trueres` end to end on step files: P1-P4 reproduced, A~B product 1.000e-28 (exact), `--also f210` 2.35e-25 | PASS |
| P6 a step made at another state is refused | PASS |
| control `--mutate fwd` (forward 2^-210 as the operator): P1, P2, P5 fail | exit 1 |

### Runs (each starts only when `systemctl --user is-active i1231-lift` prints `inactive`; one at a time, 8 threads, `nice -n 10`)

Start state: `release_ls_h13_D10000.0000.npz` (blob d129c179af06), flags of A (`--harm 15,17,19,21,23 --joint 1 --kmax 23
--jac qd --jac_by 15:qq,...,23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --outer 1
--nk_long 1`). The step is logged and not taken; `step_final.npz` holds the target step.

1. D 300 smoke of `--nk_save_at` and `trueres` (about 5 min): `--harm 25,27 --joint 1 --kmax 31` from the h23 state, 2
   products, the step saved by `--nk_save_at 2` and at the solve's end. Passes when: the two saved steps are equal, the
   saved dDelta equals the record's `dDelta_full` bit for bit, `trueres` does not refuse the step, the control s x 1.001
   reads within 1.01 rho + 1e-9 of 1e-3, and a step saved with another state blob is refused. The smoke's rho against
   its rr is printed, not judged (D 300's operator error is not D 10000's). Nothing at D 10000 starts after a failure.
2. R-A (A again, saving its step): A's pc, forward 2^-210, `--nk_max 5`, step tol -1. About 1350 s. Must reproduce A bit
   for bit: dDelta -4.958699869359814e-27, rr 2.8713633582754983e-32, update 7.419686202181725e-15. If not, stop and
   report.
3. `trueres` on s_A at D 10000: items A, A x 1.001 (control), `--also f210,c130` (central 2^-140 is the main). About 8
   residual evaluations, about 30 min.
4. Gate: if rho(s_A) is far above rr_A (rule below), cause 1 holds: report and stop. R-seq and (b) are not run.
5. R-seq (the order's (b), with the stored kfreeze-17 pc, loaded not formed): pc 893da076, central 2^-210
   (`--nk_central 1`), `--nk_step_tol 1e-12` (the usual stop), `--nk_max 40`, no stall, no second cap (process timeout
   9000 s). About 6700 s (two residuals per product). Expected to stop at about 18 products with the sequential's
   dDelta; its own values are used whatever they are.
6. `trueres` on s_seq (main central 2^-140, `--also c210`) and the difference s_A ~ s_seq (the product |J (s_A - s_seq)|/|F|).

If any run's process ends other than by its own stop (rc not 0, timeout), the run is reported as it ended and the
readout uses only completed steps. Stop rule overall: no run starts after the first control that fails to fire.

### Outcome rules (fixed now)

rho is the central 2^-140 |F + J s|/|F| of a step; rr is the solve's reported |r|/|b| (A: 2.8713633582754983e-32; R-seq: its
last product's). Per step: "at the reported level" is rho <= 100 rr; "far above" is rho >= 1e4 rr; between is neither.

| result | reading | next |
|---|---|---|
| any step far above | cause 1 | report and stop; (b) not needed |
| all steps at the reported level | cause 2 | report the identity below; the sequential comparison is (b), already run in step 5 |
| otherwise | neither | report the numbers and stop for t5 |

Identity on the two steps (a check of the operator, which can fail): |rho_A - rho_seq| <= |J (s_A - s_seq)|/|F| <= rho_A +
rho_seq, each side to a relative 1e-6, because J(s_A - s_seq) = (F + J s_A) - (F + J s_seq). A violation means the central
product is not linear at this size and the readout stops.

Control that must fire: rho(s_A x 1.001) within [1e-3 - 1.001 rho_A, 1e-3 + 1.001 rho_A] (its exact value, since J s_A =
-F + e gives F + 1.001 J s_A = -0.001 F + 1.001 e), and at least 100 rho_A when rho_A <= 1e-5. If it does not fire the
readout does not stand. A rho of s_A under 1e-30 and a control that reads 1e-3 shows the product sees a residual of
1e-3 and a converged one apart.

No claim about which dDelta is right beyond what the readout shows. The ladder record is not touched. Cause 1 would put
the likely next step (a solve with the central 2^-140 operator, about 380 s per product) in t5's hands, not run here.

### Predictions (written before the real data)

- R-A is bit-identical to A (same code, pc file, state and operator; A and S were bit-identical to product 5).
- Lean: cause 1 through the operator. rho_c140(s_A) in 1e-27 to 1e-24 (far above rr_A, about 60%), and the same for
  s_seq (its central 2^-210 operator carries the same 2^-424 a / h rounding as the forward one). At the reported level:
  about 25%. Between: about 15%. Basis: the planted operator error (P4) and the D 10000 sizes (|F| 7.7e-56, step 5e-16,
  residual rounding 2^-424); no real-system value of F'' enters the estimate.
- rho_f210(s_A) within a factor 10 of rr_A (no recurrence drift), about 60%.
- The control s_A x 1.001 reads 1.000e-3 to 1e-6 if rho_A <= 1e-6.

### Checks

`check_1222c.py --raw=RAW --selftest`, and with the run directories, applies the rules above to `R_A/`, `R_seq/` and
the `trueres.jsonl` files; each failing mutation (a changed reported rr, a flipped control, a violated identity, a step
at another state) must exit 1. It is committed before the first D 10000 product.

### Amendment 3a (20:05 UTC 8 Dec, t5's approval of Amendment 3 with R-Ac and a cap; before any run)

t5 approved steps 1 to 5 as written and added R-Ac. No rule above changes.

R-Ac: A's pc (kfreeze 23, d5b4b553) with the central 2^-210 jvp (`--nk_central 1`), `--nk_max 5 --nk_stall 15`, step tol -1,
the step saved at product 5. Nothing else differs from R-A, so pc and jvp type are separated by A against R-Ac (same pc,
other jvp) and R-Ac against R-seq (same jvp, other pc, kfreeze 23 against 17). About 2300 s (5 central products at about
380 s, 390 s to load). If its rr at product 5 is above 1e-26 the step is saved as it is and the report says so; no more
products are run without t5's word.

Order (t5):
- gate says cause 1 (a step far above its rr): after step 3 run R-Ac and `trueres` on it, then stop.
- gate says cause 2: R-seq and its `trueres` (steps 5 and 6), then R-Ac and its `trueres`.
- gate says neither, or a control fails: stop and report; R-Ac waits for t5.
- if R-seq finds cause 1 after A was at its level: R-Ac still runs (the budget below holds), then stop.

`trueres` on s_Ac: invocation 1, items `Ac` (main central 2^-140, `--also c210`), `AAc` (A ~ Ac) and, when R_seq exists,
`AcSeq` (Ac ~ Seq), in this order; invocation 2, item `Acctl` (s_Ac x 1.001). Items are written as they finish.

Reading R-Ac (dDelta after product 5), the reference being R-seq's own dDelta when R-seq ran, else the sequential record's
-2.2358705327455252e-26; "near" is within 1e-28, Amendment 2's class width:

| dDelta of R-Ac | reading |
|---|---|
| near the sequential reference | the jvp type set the gap, not the pc |
| near A's -4.958699869359814e-27 | the pc did |
| anything else | reported as it is, with its differences to both |

Prediction (written before the run): near the sequential reference 35%, near A's 25%, a third value 40%. Basis: if the
operators carry rounding error of about 1e-25 |F| that depends on the iterate (cause 1), each (pc, jvp) pair solves a
slightly different system, and K showed that the pc alone changes the iterates. If cause 2 holds with a near-singular
block, the converged step moves with whichever of pc or jvp type moves the effective weak-direction cut, and I have no
prediction which. rho_c140(s_Ac) and its class are read by the rules of Amendment 3; the control and the c210 side check
as above.

Cap: 5 h of runs counted from the first moment `i1231-lift` prints `inactive` (wall time, the D 300 smoke and every
`trueres` included, my gaps at the gate included). `run_1222c.sh` reads that start from `cap_start.txt` and refuses a
run whose predicted end is past 5 h (exit 6). Estimated total on the longest path: smoke 5 min, R-A 23, `trueres` A
32, R-seq 112, `trueres` Seq 30, R-Ac 38, `trueres` Ac 42, about 4 h 42 min. If the cap would bind, the dropped items
are, in order: `Acctl`, `AcSeq`. A run that would end past the cap is not started; the report says which.

Reports to t5: at the gate (after step 3, with the verdict and the numbers) and at the end.

### Amendment 3b (21:10 UTC 8 Dec, t5's go after the gate; before R-Ac)

The first real gate (21:06:29 UTC) exited 11: C1 failed, C0, C2 and C3 passed. Raw `gate_1222c.md`, `gate.out`.

- C1 as written in Amendment 3 centred the control on the decimal 1e-3 with a tolerance of 1.001 rho_A = 1.754e-22. The
  control s_A x 1.001 read 0.0009999999999998899, 1.1015e-16 below 1e-3.
- Cause: the factor 1.001 is the double 1.0009999999999998898658760, so F + f J s_A = (f - 1) F + f e has the reading
  float(f) - 1 = 9.99999999999889866e-4 to f rho_A. The reading equals float(1.001) - 1 in the last bit (exact rational
  difference 0.0; one ulp at 1e-3 is 2.17e-19). The check was wrong, not the data. The smoke control, the planted P3 and
  the first selftest used tolerances of 1e-6 or more, or a planted reading of 1e-3, and could not see 1.1e-16.
- Rule from here (3b): the control's centre is float(f) - 1 computed in exact rational arithmetic, the tolerance is
  f rho + 1 ulp of the centre, and "at least 100 rho when rho <= 1e-5" stays. This applies to C1 and C7. Thresholds on
  rho, the classes and the identities are unchanged. It is a correction of the expected value, not a loosened rule.
- New mutations in `check_1222c.py --selftest` (each must exit 1): the control reading the decimal 1e-3 (`ctl1e3`), 3
  ulps off the centre (`ctl3ulp`), the R-Ac control reading 1e-3 (`ctlAc1e3`); and a replay of the recorded gate numbers,
  which must pass with 0.0009999999999998899 and fail with 1e-3. Selftest PASS, and on the real `R_A/` and `trueres.jsonl`
  the checker now reads C0 to C3 PASS, verdict cause 1, `GATE 10`. The pre-3b checker is kept as the first gate's record
  (its output is `gate.out`).

The gate's reading stands as measured (cause 1 by the rule of Amendment 3): rr_A 2.8713633582754983e-32, rho_c140 1.752e-22,
rho_f210 2.879e-22, rho_c130 1.7521033734470497e-22. The drift (rho_f210 / rr_A) is 1.0e10 and the operator factor
(rho_c140 / rho_f210) 0.609. The lean written in Amendment 3 (operator error, rho_f210 within 10x of rr_A) was wrong.

Order now (t5): R-Ac and its `trueres`, then stop. R-seq is not run. Segment 2: `seg2_1222c.sh` (R_Ac with A's pc d5b4b553,
`--nk_central 1 --nk_step_tol -1 --nk_max 5 --nk_stall 15`, then `trueres` items `Ac` (`--also c210`) and `AAc` (A ~ Ac), then
`Acctl`). Cap as in 3a (ends 01:18:21 UTC 9 Dec). `AcSeq` is dropped (no R_seq).

Report on R-Ac (t5's request; the numbers come out of `check_1222c.py --raw` with `R_Ac/`):

- rho_c140 of s_Ac next to its reported rr_Ac, and its rho_c210 (the solve's own operator, central 2^-210).
- Drift of the solve = rho_c210(s_Ac) / rr_Ac, to be put beside A's 1.0e10 (rho_f210 / rr_A). Classes, fixed now: "as much
  as A's" is at least A's / 100 (1e8); "far less" is at most A's / 1e4 (1e6); in between is reported as it is. As much: the
  central jvp does not remove the drift, so the fix for a joint release is a true-residual recompute in the GCR. Far
  less: the central jvp is the fix. In between: neither.
- dDelta of R-Ac against A's -4.958699869359814e-27 and the sequential's -2.2358705327455252e-26, by the table of 3a. All
  three steps are unconverged in the true residual unless rho says otherwise (A is at 1.75e-22), so a match of two
  dDelta values says the two solves follow the same path, not that either is the converged value.

Prediction (before R-Ac's data): as much drift 55%, far less 30%, in between 15%. Basis: the rounding of the product,
2^-424 a / h of about 1e-25 |F|, is the same for the forward and the central difference at 2^-210, and the recurred residual
cannot see it; the central difference removes only the forward truncation (h/2) a F''. The 3a prediction for the dDelta
stands (near the sequential 35%, near A's 25%, a third value 40%).

## Amendment 4 (22:32 UTC 8 Dec, t5's order after the Amendment 3 result; before any code runs on real data)

Question: with the GCR's stop on the true residual, do the two preconditioners (A's, and the stored 17) reach a true
residual of 1e-30 at D 10000 (the kfreeze-23 target at the h13 state), and do they then agree on the pending dDelta?
#1222 stays open and `wip/i1222` unmerged. Nothing in Amendments 1 to 3b changes.

### Recorded before any run (not predictions)

Amendment 3's result: cause 1, the recurred |r|/|b| of `gcr_q` is not the true residual. Same F for all (max |F|
7.655712024843051e-56, state blob8 00374a43).

| step | pc | operator | products | rr (recurred) | rho_c140 (true) | pending dDelta |
|---|---|---|---|---|---|---|
| A | 23, d5b4b553 | forward 2^-210 | 5 | 2.8713633582754983e-32 | 1.75210337344705e-22 | -4.958699869359814e-27 |
| R-Ac | 23, d5b4b553 | central 2^-210 | 5 | 1.5527233001364493e-32 | 6.906742223160747e-23 | -4.958699869360063e-27 |
| sequential h23 | 17, 893da076 | central 2^-210 | 18 | 1.1332235167181973e-32 | not measured | -2.2358705327455252e-26 |

|J (s_A - s_Ac)| / |F| = 2.0489972601991761e-22. The sequential's step was not saved, so its rho is not known.

### Design (fixed now; code on `wip/i1222`: `gcr_q`, `nk_solve`, `NK.solve` in `hp/form_s_nk.py`, flags in `hp/form_s.py`)

Every path without the new flags stays bit-identical (checked at D 300, S1).

1. **Judge.** The true residual of the iterate x is b - A_J x with A_J the central difference at h = 2^-140 (`Jvp`,
   `central=True`; two residual evaluations, about 380 s at D 10000), b the octo-double -F / a, x the octo-double
   iterate, the product in the units of b. It is the operator of `trueres` (Amendment 3), whose planted floor is 1.5e-46 of |F| (P1):
   truncation O(h^2), rounding 2^-424 a / h. It shares `Jvp` with `trueres`, so R3 below checks wiring, not the
   operator; the operator's truth is the planted P1 to P4 of Amendment 3 and the new planted test.
2. **Trigger and pass.** The stop test is the existing one with res_tol = the target: rr <= 1e-30 and the update
   |c u| / |x| <= 1e-12 (`--nk_step_tol 1e-12`; A passes the update test, 7.4e-15). When it holds, one judge product. The
   solve stops only if the judged rho <= 1e-30, in the same 2-norm of the first two parts as rr and `rel_resid`.
   Otherwise the recurred r is replaced and the GCR goes on.
3. **Replacement with re-projection.** r := the judged b - A_J x, then, for each stored pair (u_j, w_j) in order,
   c = w_j . r / w_j . w_j, x += c u_j, r -= c w_j, so that r is orthogonal to the stored w's again and the recurrence
   restarts from the true residual. Without the projection the part of r in the span of the w's stays, and the recurred
   rr cannot fall below it (mutation `noproj`). The corrections that follow are of the size of the true residual, so
   the operator error in each product (relative eps_G) enters at eps_G x rho: one replacement should cut rho by about
   eps_G, not by the recurrence's factor. This is the residual replacement of the Krylov-method literature (the plain
   form: replace at the stop; the schedule driven by error bounds is not used), refs below.
4. **Target and floor.** Target 1e-30 relative (t5: about what dDelta needs). Floors: the judge's, 1.5e-46 (planted; at the real system the check is rho_c130 within 2x of rho_c140, C2 of
   Amendment 3, run on the final step); the GCR's operator, which cuts rho by its relative error eps_G per replacement
   (A's observed rho/rr: first cycle 1.75e-22, so eps_G is at most about 1e-22 along the near-null directions; one cycle
   from there lands near 1e-44, below the target). The target is above both floors, expected, not measured. If the
   stall rule fires, the floor is the last judged rho.
5. **Stall and cap.** Stall: after the k-th judge (k >= 3, counting from 0) the judged rho_k > rho_(k-3) / 10, that
   is, the true residual cut by less than 10x over the last 3 recomputes; the solve stops, not converged,
   `true_stalled`. Cap: `--nk_max 25` counts GCR products, as before; the judge products are counted apart and reported
   (at most one per trigger). t5's "25 products per solve" read as the GCR products; the other reading (judges count)
   would cap R-seqt's second cycle at about 6 products. Both readings flagged to t5 in the report.
6. **Logged.** One `judge` record per judge in nk.jsonl: j (GCR products so far), rr (recurred), rho (judged), |r| after
   the projection (as rr), |Delta x| / |x| of the projection, dDelta before and after, seconds. `solve` gets `judges`,
   `true_stalled`, `true_converged`.
7. **Flags** (with `--nk_long 1`, the target step only): `--nk_true_tol 1e-30` (0: off, the default), `--nk_judge_hexp
   140`, `--nk_true_stall 3`, `--nk_true_mutate none|skip|noproj|judgeG` (skip: the judge is not run and the recurred r
   stands, the old stop; noproj: no re-projection; judgeG: the judge uses the solve's own operator).

References for the docstring (checked against the publisher's page on 8 Dec; the SIAM pages gave no abstract):
Van der Vorst and Ye, SIAM J. Sci. Comput. 22(3), 835-852, doi 10.1137/S1064827599353865 (2000; one index lists 2001);
Greenbaum, SIAM J. Matrix Anal. Appl. 18(3), 535-551, doi 10.1137/S0895479895284944 (1997). Their results are cited as
the source of the method and the attainable-accuracy analysis, not as a claim about this system.

### Planted truth (`hp/form_s_nk_true_test.py`, before any real data; criteria fixed now)

System of `form_s_nk_test.py` (n 40, cond 1e30, 4 weak values, rank-2 change and drift 1e-8 in the preconditioner, 120
digits, seed 1117), with a product that is not linear, as the real finite difference is (its truncation is quadratic in
u): A_G(u) = A u + eps_G |A u| g(u), g(u) = (R u) o u / |(R u) o u| for a fixed random R, o elementwise: a relative error
eps_G in every product, in a direction that depends on u, so the recurrence's r - c w treats an inexact w as exact.
eps_G = 1e-22 (A's size). The judge is A_J = the same form with eps_J = 1e-46. The exact residual is |b - A x| / |b| with
the linear A at 120 digits. Target 1e-30, step tol 1e-12, max 25.

| check | passes when |
|---|---|
| T1 premise: the old stop (judge off, res_tol 1e-30) | converged, exact rho >= 1e-26 and >= 1e6 x its own rr: it stops early |
| T2 the new stop | converged, exact rho <= 1e-30, judges >= 2, <= 25 products, first judged rho within 10% of T1's exact rho (same x), last judged rho within 2x of the exact one when that is >= 1e-44 |
| T3 no error (eps_G = 0) | the new stop returns the old stop's x bit for bit (all 8 parts), the same products, 1 judge |
| T4 coarse judge (eps_J = 1e-26, above the target) | not converged, `true_stalled`, 4 to 8 judges, at most 25 products |
| T5 cap (`--max 8`) | not converged, 8 products, no error |

Mutations, each run as a whole test with the pass criteria above; each must exit 1: `skip` (T2 fails: rho stays 1e-22),
`noproj` (T2 fails: the part of r in the span stays), `judgeG` (T2 fails: the judge sees A_G's residual, not the exact
one). A mutation that exits 0 stops the work. If T1's premise fails (no drift in the planted system) the test stops and
I report it before the real runs: a test whose old stop is already right cannot tell the new stop from it.

### D 300 smoke (after the planted test passes; `--harm 25,27 --joint 1 --kmax 31` from the h23 state, `smoke_1222d.sh`)

All with `--nk_long 1 --nk_step_tol 1e-12`; where the judge is on, `--nk_true_tol` is the old stop's res_tol (1e-26,
ETA_MIN), so that a passing judge leaves the old result unchanged.

| check | passes when |
|---|---|
| S1 the judge off, `--nk_max 2 --nk_save_at 2` | the target step equals the stored Amendment 3 smoke's (`smoke_d300_trueres/save`, same flags): bit for bit |
| S0 the judge off, `--nk_max 25` | runs to its own stop (rr <= 1e-26 and update <= 1e-12); its step, products and rr are the reference for S2 and S4 |
| S2 the judge on, tol 1e-26 | if the first judge passes: the step equals S0's bit for bit (same products, 1 judge); if it fails: the replaced path ran, it ends converged or stalled, and the final judged rho is at most 1e-26 or reported |
| S3 `trueres` on S2's step | rho_c140 equals the last judged rho within 1e-6 relative (same operator and arithmetic, so a mismatch is a wiring fault) |
| S4 `--nk_true_mutate skip` | equals S0's step bit for bit, 0 judges |

Both branches of S2 are reported with the numbers. Nothing at D 10000 starts after a failure.

### Runs at D 10000 (after S1 to S4 and the planted test pass; each starts only when `systemctl --user is-active i1231-lift` prints `inactive`; one at a time, 8 threads, `nice -n 10`)

Start state `release_ls_h13_D10000.0000.npz` (blob d129c179af06) and the flags of A (Amendment 3), plus `--nk_long 1
--nk_step_tol 1e-12 --nk_max 25 --nk_cap_s 0 --nk_stall 0 --nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3`.
Wrapper `run_1222d.sh` (the guards of `run_1222c.sh`; the cap file `cap_start_a4.txt` set at the first start, 6 h = 21600 s,
exit 6 when the predicted end passes it).

| run | pc | operator | est. | role |
|---|---|---|---|---|
| R-At | A's, d5b4b553 (kfreeze 23) | forward 2^-210 (A's) | about 1 h | the true-residual stop on A's solve |
| R-seqt | 17-pc, 893da076 (`tail_a/release_ls_h17_D10000.0000_pc.npz`) | central 2^-210 | about 3 h | the true-residual stop on the sequential's solve |

R-At first. Each saves `step_final.npz`, then `trueres` on it (central 2^-140, `--also` its own operator, the
control s x 1.001 by the 3b rule, the identity |rho_At - rho_seqt| <= |J (s_At - s_seqt)|/|F| <= rho_At + rho_seqt, and
the product itself |J (s_At - s_A)|/|F| against the stored s_A).

Cross-checks that must hold (a failure stops and is reported):

- R1: R-At's products 1 to 5 equal A's: rr_5 2.8713633582754983e-32, dDelta -4.958699869359814e-27, update
  7.419686202181725e-15, bit for bit; its first judge reads rho 1.75210337344705e-22 to 1e-9 relative (the stored
  `trueres` value of s_A). This checks the judge against the stored readout on the same x.
- R2: R-seqt's products up to its first judge equal the sequential h23 record where the stop is the same: rr
  1.1332235167181973e-32 and dDelta -2.2358705327455252e-26 at product 18 (the first judge at product 18, or earlier
  only if rr <= 1e-30 and the update test hold earlier). Not guaranteed (the record was made in a longer run);
  a difference is reported with its size.
- R3: the last judged rho equals `trueres`' rho_c140 of the saved step to 1e-6 relative, and rho_c130 is within 2x of
  rho_c140 when rho <= 1e-40 (the judge's operator converged).

### Outcome rules (fixed now)

"Reaches" = the saved step's `trueres` rho_c140 <= 1e-30 and R3 holds. dDelta is the pending dDelta of the saved step.

| result | reading | next |
|---|---|---|
| both reach, |dDelta_At - dDelta_seqt| <= 1e-28 | the converged pending dDelta; compare it with A's -4.958699869359814e-27 and the sequential's -2.2358705327455252e-26 (the D 10000 record's err_tail 2.24e-26) | report |
| both reach, |difference| >= 1e-27 | the released block is near-singular (cause 2); err_tail is not defined at that level | report |
| both reach, difference in (1e-28, 1e-27) | not decided; the numbers | report, stop for t5 |
| neither reaches | the floor (the last judged rho of each, `true_stalled` or cap, the ratio of successive judged rho) and why | report |
| one reaches | the numbers for each; no agreement claim | report, stop for t5 |

1e-28 and 1e-27 are one and ten parts in a hundred of t5's "well under 1e-27", below the 1.74e-26 gap by 170x and 17x.
No claim about which dDelta is right beyond what the data show. The ladder record is not touched. `wip/i1222` stays
unmerged; #1222 is not closed.

### Predictions (written before any run, planted or real)

- Planted: T1 premise holds (rho_exact about 1e-22, 1e10 above rr) 85%; T2 passes 80% (the second cycle's ratio about
  eps_G, 1 to 3 judges); all three mutations exit 1, 90%.
- R-At: R1 holds 95%. The first judge fails (rho 1.75e-22), the second passes, 55%; passes at the third or later 20%;
  stalls 20%. The pending dDelta moves from A's by more than 1e-28, 75%.
- R-seqt: the first judge reads rho above 1e-24, 80%. Reaches within 25 products, 50%. The first 18 products equal the
  record's, 60%.
- Both reach and agree within 1e-28: 40%; both reach and differ by 1e-27 or more: 20%; the rest (between, one reaches,
  neither): 40%. Basis: A and R-Ac agree in dDelta to 2.5e-40 at residuals 1.75e-22 and 6.9e-23, so the true residual
  alone does not move dDelta much along the directions that differ between those two, while the preconditioner's
  1.74e-26 gap shows a direction that does; after replacement the two solves have the same A_J residual at 1e-30, and
  their remaining dDelta spread is the J^-1 amplification of a 1e-30 |F| residual, which I cannot bound from these data.

### Checks

`check_1222d.py --selftest` and with the run directories applies R1 to R3 and the outcome rules to `R_At/`, `R_seqt/` and
their `trueres.jsonl`; each failing mutation (a changed rr, a flipped control, a judge rho off by 1e-3, a dDelta shifted
by 5e-28 or 5e-27, a step at another state) must exit 1. It is committed before the first D 10000 product.

Reports to t5: at the planted test, at each real run, and at the end.

### Amendment 4a (22:36 UTC 8 Dec; before the planted test runs): a second planted part through `nk_solve`

The planted test of Amendment 4 puts the product error in by hand (g(u)). A second part runs the checks through
`nk_solve` and the real difference `Jvp` on the stub system of Amendment 3 (n 16, three weak values 1e-40 up, F(z0 + d) =
F0 + J d + q d^2 + t d^3, F0 = -J s*, s* 5e-16, noise 2^-424 per entry, 160 digits), where the product error is the real
one: the forward difference's truncation (h/2) q u'^2 and rounding 2^-424 a / h. The noise is a function of the argument
(a hash of its parts), so two runs of one system are bit-comparable. The preconditioner is the QDLu of J + E, E as in the
first part (rank-2 rows, drift 1e-8). Exact residual: |F0 + J d| / |F0| with the exact J. Target 1e-30, step tol 1e-12,
max 25. Both parts run in one script (`form_s_nk_true_test.py`), and a mutation applies to both.

| check | passes when |
|---|---|
| T6a premise: old stop, forward 2^-210 | converged, exact rho >= 1e-28 and >= 1e3 x its rr |
| T6b new stop, the same | converged, exact rho <= 1e-30, judges >= 2, <= 25 products, first judged rho within 10% of T6a's exact rho |
| T7 the solve's own operator central 2^-140 | the new stop returns the old stop's d bit for bit, the same products, 1 judge, exact rho <= 1e-30 |

`skip`, `noproj` and `judgeG` must each exit 1 on the whole script (T2 and T6b fail). The premise rule of Amendment 4
holds for T6a too: a failing premise stops the work and is reported before any real run.

### Amendment 4b (22:43 UTC 8 Dec; before the planted test's second run): the planted system, after its first run

The first run (planted_a4/first_run_none.log, code of 22:36 UTC) did not test the stop. The criteria T1-T7 are the
registered ones and are unchanged; the systems that carry them changed, for these reasons found by tracing the runs.

| first run | cause |
|---|---|
| part 1: T1 PASS (exact rho 1.2, rr 1.7e-32), T2 FAIL (rho 1.2 at every judge, 25 products) | the invented product error of Amendment 4, eps \|A u\| g(u), is relative to the product before orthogonalization. The recurrence divides it by the orthogonalized norm of the new product, so at the product that captures the weakest mode the error is 1e25 times eps: 1e-22 destroyed x (rho 1.2), 1e-30 left rho 2.7e-5. A finite difference's error is not of that form |
| part 2: T6a FAIL (25 products, no stop, x to 1e255) | the stub's weakest values (1e-40) need the quad-double products to resolve 1e-60 of their norm: with the accurate central 2^-140 operator the recurred rr 1.7e-32 still sat above a true rho of 3.7e-6 (traced: the product error is 1e-72, the quad-double rounding of w is the cause), and the update test never held, so the old stop never stopped |

Changes (the instruments only):
1. The product error of part 1 is the forward difference's own truncation, a eps sigma_min q o u'^2 with u' = u/a, a a power of
   two (the Jvp's scaling), eps relative to the weakest direction's product. Traced on the part 1 system at eps from 1e-34 to
   1e-22, the true rho is 880 x eps and the recurred rr is 1e-32 at every eps, so the drift is the real kind, and eps
   1e-24 gives rho 9e-22 (the D 10000 solve: 1.75e-22). Defaults: --eps_g 1e-24, --eps_j 1e-40.
2. Part 2 uses the part 1 system family (n 40, cond 1e30, 4 weak values, seed 1222) with F0 = -J s*, the solve's forward
   difference at 2^-180 (h / sigma_min = 6.5e-25) and the judge's central difference at 2^-110 (its truncation
   (h^2/6) t / sigma_min = 1e-37, its noise 2^-424 / h relative to the weakest product 1e-65). The stub's weakest values
   (1e-40) with 2^-210 and 2^-140 stay what Amendment 3's test measured; this one tests the stop on a system whose old
   stop can stop. The real runs keep 2^-210 and 2^-140.

Checks, thresholds and mutations are as registered (Amendments 4 and 4a). The premise rule holds as before: if T1 or T6a
fails its premise now, the work stops and is reported. Everything that was run before this note is in the folder.

### Amendment 4c (22:55 UTC 8 Dec; the planted test's final design, run 4)

Amendment 4b's second run (planted_a4/run2_none_params180_110.log) had T4 FAIL and T6a, T6b FAIL, so the instruments
changed again. The criteria and their thresholds are the registered ones; none is loosened.

| run | result | cause | change |
|---|---|---|---|
| 2 (stub forward 2^-180, judge central 2^-110) | T6a FAIL: rr 8.2e-33, exact rho 8.2e-33 | the stub's truncation at 2^-180 is below its quad-double rounding: the recurrence does not drift, so the premise of the stop test is absent | scanned the forward step (planted_a4/scan_stub_hexp_*.log, planted_a4/scan_stub_hexp.py). Old stop's exact rho at forward 2^-90, -100, -110, -115, -120, -125: 5.1e-17, 6.5e-19, 2.5e-21, 9.2e-22, 2.0e-23, 6.3e-25. With judge 2^-70 or 2^-60 the new stop does not converge (the judge's own truncation, 2e-21 and up, is above the bar); with judge 2^-80 it reaches the 25-product cap at forward 2^-115 (exact 2.4e-23), converges at the cap's edge (25) at 2^-120 and in 23 at 2^-125. Chosen: solve 2^-125, judge 2^-80 |
| 2 | T4 FAIL (2 judges, converged) | a coarse judge is still a consistent operator, so the GCR converges to the solution of the operator it is judged by: it does not stall | T4's judge has a floor: noise of norm 1e-26 \|b\|, a function of its argument |
| 3 (the floor's noise hashed on float(x)) | T4 FAIL: the noise did not change with x | the correction changes x below double resolution, so the hash saw the same argument and the judge was an affine, solvable operator | hash on the argument to 60 digits |

Amendment 4b's numbers for the stub (h / sigma_min = 6.5e-25 at 2^-180, judge truncation 1e-37) were computed by hand
before any run and are wrong for the system as built: the scan above is the measurement that replaces them.

Final run 4 (planted_a4/run4_none.log, exit 0): T1 PASS (17 products, rr 7.1e-33, exact rho 8.8e-22), T2 PASS (19
products, judged 8.8e-22 then 5.5e-36, exact 5.5e-36), T3 PASS (bit for bit), T4 PASS (5 judges, true_stalled, judged rho
1.4e-26 ... 9.4e-27), T5 PASS, T6a PASS (18 products, rr 4.4e-33, exact rho 6.3e-25), T6b PASS (23 products, judged 6.3e-25,
1.7e-28, 4.5e-32, exact 4.5e-32), T7 PASS.

Mutations, whole script (planted_a4/run4_mut_*.log), each exits 1:

| --mutate | exit | checks that fire |
|---|---|---|
| skip (no judge; the old stop) | 1 | T2, T3, T4, T6b, T7 |
| noproj (replace r, skip the projection on W) | 1 | T2 (25 products, exact rho 7.2e-22), T4, T6b (exact rho 1.7e-17) |
| judgeG (judge by the solve's own operator) | 1 | T2 only (exact rho 9.6e-26 against judged 5.5e-36); T6b passes (exact 3.2e-31, 3x under the bar) because the stub's solve operator at 2^-125 is nearly as accurate as the judge: on the stub the mutation is weak, and part 1 carries it |

The stub's weak values here are 1e-30 and up (the part 1 family), not the 1e-40 of Amendment 3's trueres test; the real
runs' operator accuracy (2^-210, judge 2^-140) is not tested by this script, only by the D 300 smoke and the real
product. This test shows the stop logic and its wiring, not the D 10000 operator.

### Amendment 4d (22:57 UTC 8 Dec, t5's go after the planted test; before the D 300 smoke): S6, the replaced path on the real system

At D 300 the old stop's true residual is 2.0e-33 (Amendment 3's smoke, rr 8.8e-33), far under S2's tol 1e-26, so S2 can
only take its first branch (the first judge passes). S6 adds the second: the same release with `--nk_true_tol 1e-34`,
below the old stop's rr, so the recurrence runs on, the judge may fail, and the replaced path and the stall rule run through
the real operator and the real `Jvp`. Nothing in S0 to S4 changes. Criteria, written now:

| check | passes when |
|---|---|
| S6a | the solve ends converged (last judged rho <= 1e-34) or `true_stalled`, with no exception, <= 25 products |
| S6b | for every judge record k, `trueres` on `step_j<k>.npz` gives rho_c140 equal to the record's rho to 1e-6 relative (the judged iterate, same operator: a mismatch is a wiring fault); the control s x 1.001 reads 1e-3 within 1.01 rho + 1e-9 |
| S6c | when a judge failed and the solve went on, the next record's rr_after is the projected residual: reported with the numbers (rho before, rr_after, the next judged rho), not judged |

The judge's step files are numbered from 0 (`step_j0.npz`). Both branches are reported with the numbers. A failing S6a or S6b
stops the work before D 10000. Mutations of the check, each must exit 1: `smoke_1222d_check.py --mutate rho` (every judged rho read from the
records times 1.001) and `--mutate step` (S0's step changed by one ulp in one part). Scripts: `smoke_1222d.sh`,
`smoke_1222d_check.py`; the runs go to `smoke_d300_a4/`.
Prediction (written before the run): S6 converges at the first or second judge 55%, `true_stalled` 30%, other 15%.

### Amendment 4e (23:10 UTC 8 Dec, after the D 300 smoke's first run; before its S7)

The first run (`smoke_d300_a4/check_run1.out`, code 63076f18) passed S1 (the step equals Amendment 3's, 2 products), S0
(2 products, rr 8.764e-33), S2 (the first judge passes, rho 2.004e-33, the step equals S0's, 1 judge), S3 (trueres rho
2.004113e-33 equals the judged one, control 1.000e-3) and S4 (skip: the step equals S0's, 0 judges). It failed S6a and S6b.
S6's target 1e-34 is below the recurrence's floor, rr 8.764e-33 from product 2 on, so the stop test never passed and no
judge ran: 25 products, 0 judges, the Krylov space exhausted and the update 1e308 then NaN from product 12 (the old stop
does the same at an unreachable tol). That is the instrument's fault, not the judge's: S6 as designed could not reach
the replaced path. The recurrence's floor is about 1e-32 (a double-double sum), so the target 1e-30 of the D 10000 runs is
two orders above it.

S7 replaces S6, the thresholds unchanged. It sets `--nk_true_tol 1e-32`, above the floor, so the stop test passes at product
2, and `--nk_judge_hexp 70`, so that the judge's central 2^-70 truncation (about h^2, rho 3.835e-25 on S0's step;
2^-60 gives 4.0e-19, 2^-80 3.7e-31, 2^-100 2.0e-33 at the same step, `smoke_d300_a4/s7scan/`) fails the first judge and
the replacement and the re-projection run through the real operator, the real `Jvp` and the real wiring. Checks as
S6a to S6c with tol 1e-32 for 1e-34 and `S7` for `S6`, plus S7d: at least one judge record has a replacement
(`rr_after`), so that the test cannot pass without the replaced path. S6's failure stands in the record. S7's judge is a
different operator from the solve's (2^-70 against forward 2^-210): the contraction of the defect correction, not the judged
rho, is what S7c shows. Prediction (before the run): converged at the second judge 60%, at the third 20%, `true_stalled`
10%, other 10%. Scripts: `smoke_1222d_s7.sh` (`--mutate rho|step`, each must exit 1), `smoke_1222d_check.py` (run 1's
copy is `smoke_1222d_check_run1.py`).

### Amendment 4f (23:12 UTC 8 Dec, after S7's first check; before its rerun)

S7's solve passed S7a (2 judges, 3 products, converged; judged rho 3.835e-25 then 5.589e-38) and S7d (judge 0 replaced the
residual; rr_after 3.835e-25, update 1.264e-32), and S1 to S4 passed again. S7b failed: `trueres` read the judged steps at
2^-140 (2.004e-33 and 3.835e-25) and the records hold the judge's 2^-70 readings (3.835e-25 and 5.589e-38). The fault is
the check's: S7b is the wiring test "the judged iterate, the same operator" (4d), and S7's judge is not the 2^-140 operator
that `trueres` was set to. The rerun reads the S7 steps at the judge's h (`--hexp 70`), S2's and S3's at 2^-140 as before,
the 1e-6 threshold unchanged. No solve is rerun; the first checks' records are `check_s7.out` and
`trueres_s7_first.jsonl`. What the first reading shows, reported not judged: the second judged iterate has rho 5.6e-38 at
the judge's operator and 3.835e-25 at 2^-140, which equals the first iterate's reading at 2^-70: the replacement solved the
judge's operator, so a judge coarser than the target is a different operator. It is not the D 10000 case (judge 2^-140,
floor 1.5e-46 against the target 1e-30).
