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
