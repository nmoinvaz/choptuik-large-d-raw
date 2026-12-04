# I370-dh170/rest: #370's remaining items (findings 2 and 3, the M = 5 1e-16 exact-form rerun, the stale fixed-point log)

Machine: dh170 (Linux x86-64, 8 threads, `~/Source/choptuik-large-d/.venv`, python-flint 0.9.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/370
Branch `wip/i370-rest` (worktree `~/Source/choptuik-370rest`) from origin/main 619b84aa. Earlier part: `../README.md`, `../VERDICT.md`.

## Criteria (written before the runs they cover)

### 2. M = 5 exact-form rerun at sub-box 1e-16 (written 2026-12-04 00:40 UTC, run started 00:38:49)

Command: I97's (`lemma6_jump_M.py --M=5 --box=I97-macm3/A_M2_6a_M5_sub1e-16.json --rp=0.08 --k=20 --verbose`) with `--x` = the box's
`p` (the centre guard requires it; I97's code ran before the guard) and `--save-B`. Current code, main 619b84aa.
- The run's start box radius (4.30e-10), flat-estimate Lambda (0.4233) equal I97's log. A difference stops the work.
- Question: does the exact-form B give the run's `inv()` bound near I97's 1.28e3, with the reload of the saved B reproducing it bit for
  bit (the exact-form reload test the report used at 1e-18 and 1e-20w)? Then the 1.61e5 of I97's reloaded short-form B is the reload's
  widening. If the in-memory bound is not within a factor 3 of 1.28e3, say so: the code, or the centre `--x` (it moves w), changed it,
  and the explanation stays unproven.
- Control for the reload test: the same reload with one digit of B's midpoint changed must give a different bound or fail.
- Also reported: ρ₆ₐ, `Gslow_inv_max`, `H_max`, max radius of B, and `gslow_svd.py --B=<its B> --bound=<the run's>` on the saved B.

### 1. Findings 2 and 3: in-script controls for `gslow_svd.py` (written 2026-12-04 00:5x UTC, before the code)

The sprite's scratch controls (`scaled_inv_test.py`, `weyl_test.py`) are in no branch or raw folder; the controls here are new.
Design (all in `solver/proof/gslow_svd.py`, no change to any computed number):
- Finding 2: `planted` also checks `labels()` and `slow_fast`'s split against `lemma6_usys_M.SysXiM.pack` (a state of tagged values
  `[D odd asc, S odd asc, C even asc]`): the slow rows are the D and C slots, the u-columns the S and C slots, every label equals the
  slot's tag, and the factor `slow_fast` applies to a slow row is 1/xi_a on p rows and 1 on c rows. Mutation `--mutate=labels`:
  `labels()` takes the odd harmonics in descending order, everywhere.
- Finding 3: `--selftest` (also run before every `--B` analysis) on a planted 13 x 13 ball with exact dyadic midpoints, rows and
  columns scaled by products of powers of 2 and 3, unequal real and imaginary radii. Truths come from mpmath (50 digits), not flint:
  (a) `rad_np` gives R_ij >= rr_ij + ri_ij (the exact radii) and <= that times (1 + 1e-12);
  (b) `weyl_delta` equals sigma_max(R) of mpmath to 1e-9 relative;
  (c) Weyl: for the corner E of the ball aligned with the top singular pair (Re E = rr sign(Re w), Im E = -ri sign(Im w), w = conj(u1) v1)
      and 2 random corners, every |sigma_k(A + E) - sigma_k(A)| <= delta (1 + 1e-9);
  (d) for `ball_inv_max` (inv()), `scaled_ball_inv_max` and `precond_inv_max` (all three on the radius-0 ball): the bound equals the
      largest |entry| of the mpmath inverse to 1e-12 relative; on the ball: the bound >= (1 - 1e-12) times the largest |entry| of the
      inverse of the first-order worst corner (chosen from the midpoint inverse's largest entry), and <= 2 times it.
  Mutations: `--mutate=scaled` (mapped back with dr and dc exchanged), `--mutate=precond` (bound from the solution's midpoints,
  not its upper bounds), `--mutate=weyl` (largest entry of R in place of its 2-norm).
- Exit code 4: the ball controls fail. 1, 2, 3 unchanged. `--planted` alone does not run them; `--selftest` alone runs only them.
Pass criteria, fixed now:
- BEFORE (old script, mutation injected by a monkeypatch driver, `rest/ctl_before/`): the old `planted(5, None)` prints PASSED and the
  old script's exit is 0 under each of the four mutations, and a real-B run (I103 1e-18 B, `--bound=...`) exits 0 under the three ball
  mutations with a different printed number: nothing in the old script can fail on them.
- AFTER (new script): `--planted --M=3` and `--M=5` exit 0; `--selftest` exits 0, every line OK; `--planted --mutate=labels` exits 1 with
  the layout line FAIL; `--selftest --mutate=scaled|precond|weyl` each exit 4, naming the test that fired (expected: scaled (d) radius-0,
  precond (d) ball, weyl (b) and (c)); the old controls (`--mutate=plant` 1, `--mutate=gs` 2, `--plant-rad=1e-6` 1, malformed 3) unchanged.
- Real-B figures (I97 1e-16 B and I103 1e-18 B: kappa, inv(), scaled, precond, delta, sigma list) equal the first review's to every digit.
- A control that fails on the unmutated code stops the work. No tolerance above is loosened after seeing a run.

### After the first run of part 1 (00:5x UTC)

- The first selftest fixture failed on the unmutated code (output in `ctl_after/selftest_first_fixture.txt`): `inv()` and the scaled
  inverse returned "not proved" on a ball of relative radius 1e-6 with that scaling, so two rows of the ball bounds failed, and the
  worst corner's gain over the midpoint (4.2e-5 there, 4.2e-10 after) is set by the radius. A sweep of radii (`sweep.py`) showed `inv()` loose or
  unproved on wider balls: this is what the scaled inverse exists for, not a fault of the new code.
- Changes made after seeing it, all to the fixture and not to a bound: `BALL_RHO` 1e-6 to 1e-11; `BALL_MIN_GAIN` 1e-6 to 1e-10
  (the gain follows the radius); the `inv()` ball row checks soundness only (bound >= worst corner), with no 2x upper bound, because a
  loose `inv()` is its known behaviour (47221 against a truth of 510 here). The tolerances (1e-12, 1e-9, slack 2) were not touched.
- The criteria above said `--mutate=weyl` fires (b) and (c). It fires (b) only: the aligned corner moves sigma_1 by 0.735 of the true
  delta, so a delta too small by 21% (the largest entry of R, 1.432e-1 against 1.808e-1) stays above it. I did not loosen anything;
  (c) is blunt for that mutation. I added `--mutate=weyl_half` (delta halved: 9.04e-2) to give (c) a mutation it catches: (b) and
  (c) fire, as intended. This was added after the first run of the mutations, not before.
- `--mutate=labels` fires in `planted` (layout line FAIL) at M = 3 and 5, and the real-B runs under `--mutate=labels` exit 1 before
  the ball controls. `--mutate=scaled` fires (d) at radius 0 and on the ball; `--mutate=precond` fires (d) on the ball only (at radius 0
  the midpoints are the upper bounds).
- Final file sha256 2df09ed5269ccad1...; `ctl_after/run_after.sh` reran on it, 17 of 17 as wanted (`ctl_after/exits.txt`).
  The change is two commits on `wip/i370-rest`: the layout control (finding 2) and the ball controls (finding 3).

### 3. Regenerate `lemmas_M_runs/fixed_point_guards.log` (written 2026-12-04 01:0x UTC, before the run)

Command, from `solver/proof/` of the worktree (origin/main 619b84aa plus the two gslow commits, which touch no file the guards read):
`PY=<venv python> RAW=$HOME/Source/raw-i1162 OPENBLAS_NUM_THREADS=1 nice -n 10 bash fixed_point_guards.sh > <out>`. RAW is the raw clone
at origin/main (I103, I184, I1079-macm3 are in it).
- Exit 0, last line `FIXED-POINT GUARDS ALL AS EXPECTED`, 36 lines (the earlier run on 130ec6b3 gave 36), every verdict row `OK`,
  none `UNEXPECTED`, none skipped.
- The new log has no path, user name or machine name in it (grep `/home`, `dh170`, `nathan`).
- The 20 rows of the stored log reappear unchanged up to timing and a float's last digits, if any: the diff against the stored file is
  reported row by row, and the 16 new rows are all `OK`.
- The raw clone's state (its commit) is recorded. A run on the same code twice gives the same file (the second run is the check that
  the file is reproducible).
- A guard that fires wrongly stops the work; no threshold changes.

### After the run of part 2 (ended 00:56:20 UTC, rc 2, wall 1048 s)

rc 2 is the certificate's "rho_6a >= 1" exit, as in I97's run (`I97-macm3/exits.txt`, rc 2).
- Start radius 4.30e-10, Lambda 0.4233 (radius 2.26e-11 here, 6.91e-12 in I97), 615 steps: equal to I97's, as pre-registered.
- The run's `Gslow_inv_max` is 1112.567 (I97: 1284.968; ratio 0.866, inside the factor 3 pre-registered); rho_6a 33.9798 (I97 39.2205),
  `H_max` 1.4056e4 (I97 1.6244e4), max radius of B 3.28e-3 (I97 3.13e-3). The code (Lohner order 24 now) and the centre `--x` differ from
  I97's; I did not isolate which moves rho_6a and `H_max`. Not part of the question.
- Reload test, as pre-registered "bit for bit": NOT met, and the criterion was wrong. `enc_arb` stores a radius larger by about 1e-9 (its docstring),
  so a reload is a hair wider: `Gslow_inv_max` 1112.5669803619 against the run's 1112.5669784546 (relative +1.7e-9), rho_6a
  [33.97980560 +/- 2.46e-9] against [33.97980556 +/- 1.07e-9]. The reload is never smaller. The right reading is "within the 1e-9
  widening", and I am reporting it so, not as bit for bit.
- Control: my first two (`ctl_B34`, `ctl_B1010`, one digit of B[3][4] and B[10][10]) did NOT change any figure. Cause: B[3][4] is a D-slot
  column, in neither G_slow nor G_fast; B[10][10] is a fast row, in G_fast only, and `H_max` is attained elsewhere. They were chosen
  without checking which entries G_slow uses, so they were no-ops by construction; kept in the folder. The two controls that follow
  (`ctl_slow_a` = B[0][6], D(-5) row, S(-5) column, 4th decimal; `ctl_slow_b` = B[18][18], C(6), C(6), 4th decimal; both entries of G_slow)
  move `Gslow_inv_max` by -1.2e-7 and -3.4e-5 relative and `H_max` and rho_6a visibly. A change this size is 70 times the reload's 1.7e-9.
- `gslow_svd.py --B=m5_1e-16/B.json --bound=1.11e3` (sha 2df09ed5...): exit 0, `inv()` 1.112567e3 (equals the run's), preconditioned 1.6308,
  scaled 1.5542, midpoint's largest entry 1.5381, delta 5.143e-2, max radius of G_slow 1.61e-2.
