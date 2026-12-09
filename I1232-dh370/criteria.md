# I1232-dh370 criteria: written 2026-12-08 22:54 UTC, before any #1232 number exists

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1232. Machine dh370. Code: `solver/complexd/` on
`wip/i1232` (off `wip/i1225-complexd` b6d20b1a). Nothing below is changed after a result is seen. A change is added as
an amendment at the end, with its date and the reason.

What exists before this file: the #1225 states and records (`I1225-dh370`), #1227's evaluator
(`I1227-sprite/cutcont.py`), the A7 coefficient files (`inputs/`, from origin/main ba27c49e, blobs d274663c6 (K 48)
and c005d6457 (K 56)). One timing probe was run on a known point, 10+1i, N 32 to N 48 (75 s, 3 iterations, one
thread); it is calibration, not a result, and its log stays in the work directory.

## Conventions

- ρ(x) = Im Δ(x + i0), the upper side. The solves are at Im D = +ε.
- Δ_f is the cut formula of A7. K 48 is the target and |K 56 − K 48| is its spread over fit choices (an estimator
  of the formula's fit uncertainty, not a bound; #1227's convention).
- Every D and coefficient is parsed from a decimal string (`mpmath`, 60+ digits), never through float.
- "N change" is |ρ_N48 − ρ_N32| (or the Δ change at a point). It estimates the solve's discretization error and is
  not a bound.
- A solve counts when `newton_floor` ends with status `floor` and max|F| < 1e-7 (the #1225 rule). A failed point is
  recorded and the march follows #1225's sub-step rule (step halves, stops below 1/32 of its first value).

## Step 1: the formula's jump, desk (`cut_jump.py`)

Points x = 2.9, 2.5, 2, 1, 0, −5, −10, −15, both K. Values: Re Δ_f, ρ_f, |ζ|, and the spread |ρ_K56 − ρ_K48|.
On the cut u = (2x − 3 − D_s)/(3 − D_s) ∈ (−1, 1) and the +i0 value is ζ = u − i√(1 − u²), |ζ| = 1, from the
principal roots at D = x + i0.

| Check | Rule | Must fail under (control) |
|---|---|---|
| S1a | closed form at x + i0 equals the principal-root evaluator at x + iε, ε = 1e-30, to 1e-20, at the 8 points | closed form with ζ conjugated (`--mutate=conj`) |
| S1b | Δ_f(x − iε) = conj Δ_f(x + iε) to 1e-30 at the 8 points, ε = 1e-30 and 0.5 | the root taken wrong below the real axis only (`--mutate=halfplane`) |
| S1c | at D = 4, 10, 1000 the evaluator equals python-flint's real formula (512 bits, the repo's u − √(u² − 1) form) to 1e-30 relative | the other root (`--mutate=other`) |
| S1d | at x = 3, ρ = 0 (below 1e-40) and Re Δ_f = the file's `Delta_3` to 1e-30; for δ = 1e-4, 1e-6, 1e-8 the ratio ρ(3 − δ)/√δ agrees within 1% | evaluating at x + 0.01i in place of x + i0 (`--mutate=off`): ρ(3) ≠ 0 |
| S1e | at the stored solves 10+1i (N 32, N 48) and 5+1i (N 32) of `I1225-dh370/march`, \|Δ_solve − Δ_f\| ≤ 1e-3 | the other root: it must give \|Δ_solve − Δ_other\| > 1e-2 at 5+1i, else S1e cannot tell the branches apart and is void |

Pass for step 1: every row passes and every control fires (`cut_jump.py --selftest` runs the controls and exits
non-zero if one does not fire). A control that does not fire stops the work until the cause is known.

## Step 2: pilot solves and the pass rule

Route (both N, one thread each, nice 10, the same rule for both):

1. N 32: march `dss_c.py` from the stored 5+1i state to Re D = 2.9 at Im D = 1, then to 2.5. Tangent predictor and
   sub-steps of `march_imD.py` (`advance`, first Re step 0.25, grows ×1.5 after a solve of ≤ 5 iterations, halves on
   failure, stops below 1/32). RK counts follow Re Δ (rounded to 0.01) along Re legs and are held at the (x, 1)
   value along the Im leg at x, as in #1225.
2. N 48: re-solve the N 32 state at 5+1i at N 48 (`refine_c.py`, floor rule, RK counts of the state) and march it the
   same way. If that re-solve does not reach the floor, march N 48 from the stored 10+1i N 48 state to 5+1i first.
3. At x = 2.9 and x = 2.5, march each N from Im D = 1 to 1/2, 1/4, 1/8, 1/16 (E = {1, 1/2, 1/4, 1/8, 1/16}).
4. N 64 and N 72 did not converge in #1225 (floor at D 10); N 32 and N 48 are the only two N.

Extrapolation to Im D → 0⁺ (`rho_extrap.py`): for degree d = 2, 3, 4 take the d + 1 smallest ε of E, interpolate
Im Δ(x + iε) by a polynomial in ε and read it at 0. ρ_solve = the d = 3 value. The degree spread is
max(|ρ_2 − ρ_3|, |ρ_4 − ρ_3|). It is reported, never folded into a band.

Pass rule (the issue's), at x = 2.9 and at x = 2.5 separately:

    |ρ_solve − ρ_f|  ≤  3 × max( |ρ_N48 − ρ_N32| , |ρ_K56 − ρ_K48| )

with ρ_solve = ρ_N48 (d = 3), ρ_f = the closed-form K 48 value of step 1. A point is evaluated only if all five ε
converged at both N. Otherwise its row says "not reached", with the last converged D and N; that is neither a pass nor
a fail of the formula.

Flags, reported with every verdict and not part of it:
- vacuous: 3 × max(…) ≥ |ρ_f|, the band is as large as the signal;
- extrapolation-limited: the degree spread exceeds |ρ_solve − ρ_f|.

Planted truth for the extrapolation (E1, run before the solves are read): apply `rho_extrap.py`, the same code path,
to Im Δ_f^{K48}(x + iε) at the same x and E and compare the result with step 1's closed-form ρ_f(x). The error e_x of
the scheme itself is reported at both x. E1 passes at x when e_x ≤ the band 3 × |ρ_K56 − ρ_K48| (no solve in it).
Control: the same call with the wrong sign of ε (`--mutate=eps`) must move the result by more than e_x + band.

If E1 fails at x, a correct solve cannot pass the pass rule at x through the extrapolation alone. The rule is
still reported as stated. In addition, and declared here before any solve: the same-scheme comparison, the
extrapolation of Im(Δ_solve − Δ_f^{K48})(x + iε) over E (both N), is passed at x when its value, d = 3, is
≤ 3 × max( |N 48 − N 32 of that extrapolation| , the same extrapolation for K 56 − K 48 ). A failure of the stated
rule with the same-scheme comparison passing is reported as "extrapolation-limited, formula consistent". A failure of
both is reported as "the formula's cut is not where Δ's is, or a shared solve error the N change cannot show".

What a failure says, from the N change (as the issue asks): the rule fails only if |ρ_solve − ρ_f| exceeds three
times the N change, so the N change does not explain it: the formula's cut is not where Δ's is, up to a shared
discretization error that the N change cannot show (N 32 and N 48 share the nodes, RK counts and the floor rule).
When the band is vacuous the pass says "unresolved", not "agrees".

Also reported at each point: Δ_solve − Δ_f (complex), the Newton history, the seconds. At the pilot point the same
rule at ε = 1: |Δ_N48 − Δ_f| ≤ 3 × max( |Δ_N48 − Δ_N32| , |Δ_K56 − Δ_K48| ), complex modulus (gate P2).

Planted truth for the fit and the pass rule's code (`rho_extrap.py --selftest`): synthetic Im Δ(ε) = ρ0 + a ε +
b ε² + c ε³ (known coefficients) with N 32 and N 48 copies offset by known amounts; the d = 3 value must return ρ0 to
1e-12, the rule must pass for an offset inside the band and fail outside it, and the mutation with the sign of ρ_f
flipped must fail.

## Pilot (2.9 + 1i)

Gate (reported after the pilot; the run goes on unless P1 fails):
- P1: both N reach 2.9+1i by the rule above.
- P2: the ε = 1 form of the pass rule, stated above. It can fail; a failure is a finding.

Predictions, written now:

| Piece | Solves | Seconds per solve | Wall |
|---|---|---|---|
| N 32, 5+1i to 2.9+1i | 15 to 40 | 35 to 70 (#1225: median 34 s at 2 threads; one thread under load 12 to 14) | 10 to 50 min |
| N 48 re-solve at 5+1i | 1 | 75 to 400 (the probe: 75 s, 3 iterations, at 10+1i) | 2 to 7 min |
| N 48, 5+1i to 2.9+1i | 15 to 40 | 100 to 200 (#1225 Re 20 leg: median 100 s at 2 threads; each sub-step also builds a tangent) | 25 to 135 min |
| N 48 fallback: 10+1i to 5+1i | 29 | 100 to 200 | 50 to 100 min, only if the re-solve fails |

Both N run at the same time, one thread each. Pilot end: 0.5 to 2.4 h after launch, up to 4 h on the fallback.
Odds: N 32 reaches 2.9+1i at 85%, N 48 at 60% (N 48 at 10+1i was already near its floor, and the real-axis lifts at
D 3.0x need 384 to 512 harmonics, so the discretization may not hold at Re D < 3.2). Predicted Δ change N 48 − N 32 at
2.9+1i: 1e-3 to 3e-2 (it is 4e-7 at 10+1i and about 1e-4 at 5+1i).

## Stop rule

6 h of runs, read as the wall-clock time during which any #1232 solve is running (concurrent jobs counted once). Two
threads at most while the #1231 lifts run, `nice -n 10`, `OMP_NUM_THREADS=1` per job. Report after the pilot, then
every 3 h.

## Step 3 (desk, no solves)

A report: the accuracy ρ must have on [D_s, 3] so that Δ is good to 1e-12 at D = 10 and 1e-20 at D = 100,
propagated through the integral with step 2's shape of ρ (the formula's shape where step 2 did not reach); the three
solvers' expected accuracy, cost per point and build work. Nothing is built.

## Amendments (each dated; what is amended is stated, and nothing is amended after a step-2 number exists)

A1, A3, A4 follow a dry run of `cut_jump.py` into scratch (2026-12-08 23:03 UTC), which was read before these were written. The dry run
showed: S1a failed on an absolute 1e-20 (worst 3e-2 at x = -15, K 56, where |Delta_f| is 2e27); S1d's ratio rows agree with the
sqrt law to 5.4e-2, 5.4e-4, 5.4e-6 (K 48) and 9.9e-2, 1.0e-3, 1.0e-5 (K 56) at delta = 1e-4, 1e-6, 1e-8; the stored `Delta_3`
is a 15-digit string, so 1e-30 cannot hold against it. S1b, S1c, S1e passed. No check was loosened to hide a failure:
each change below has its cause stated.

- A1 (S1d, Delta_3): Re closed(3) is compared with the file's `Delta_3` (a 15-digit decimal string) to 1e-13 relative, not 1e-30.
  The 1e-30 level is held by the comparison with python-flint's real formula at D = 3.
- A2 (route, N 48 at 5+1i): a state saved after a tracked Re leg stores the leg's frozen `Delta_ref` (2.521), not the one its
  last solve used (3.2, in the march record). The N 48 re-solve takes `--dref 3.2`, the value of the N 32 solve it refines.
  The first attempt, with 2.521, started at max|F| 4.15 and was stopped by hand after 6 iterations (max|F| 1.6, log kept as
  `logs/refine_N48_5p1_dref2.521_stopped.log`). Re-solving at 3.2 does not change the start, max|F| 4.15, so the cause of the
  start is the N 32 to N 48 resample at 5+1i and not the counts; the amendment keeps the re-solve at the counts of the solve it refines.
- A3 (S1a): the tolerance is relative, |closed - evaluator(x + 1e-30 i)| / |closed| < 1e-20. The difference is eps |Delta_f'|
  and |Delta_f| runs to 1e27 on the cut, so an absolute bound does not measure the closed form. The control (`--mutate=conj`) must still fire.
- A4 (S1d, sqrt law): the rows at delta = 1e-6 and 1e-8 must agree with C = -4 sum c_k k^2 / sqrt(3 - D_s) to 1e-2 and 1e-3, and the
  row at 1e-4 is reported only. The deviation scales as delta (the next term of the expansion in sqrt(3 - x), of relative size about
  delta k^2 / (3 - D_s)), so 1% at delta = 1e-4 was too tight for a K 48 polynomial.
- A5 (E1, written 2026-12-08 23:10 UTC, before `rho_extrap.py` was run on any file and with no solve in it): step 1's table
  shows 3 × |ρ_K56 − ρ_K48| = 5e3 at x = 2.9 and more at every other x (|ρ_f| = 2.2 at 2.9), so E1 as written passes at every x and
  its control (the result moving by more than e_x + band) cannot fire. E1 stays as written and is reported. Added: E1′, passed at x
  when e_x ≤ 1e-2 |ρ_f(x)|, the scheme resolving the formula's own jump to 1%. Its control, the formula evaluated at x − iε in place of
  x + iε (`--mutate=eps`), moves the result by 2|ρ_f| and must fail E1′. E1′ is run at all eight x of step 1, so that the
  control fires where e_x is small. If E1′ fails at 2.9 or 2.5, the same-scheme comparison of the stated section is the reading of
  the solves there.
- N 48 at 5+1i (route item 2 of step 2, not an amendment): the re-solve of A2 ended at `maxit` (12) with max|F| 0.78 and Δ still moving
  (change +0.138 − 0.068i against the N 32 value), so it did not reach the floor. The fallback of the route applies: N 48 is
  marched from the stored 10+1i N 48 state (`scripts/chain_N48_from10.sh`, launched 2026-12-08 23:07 UTC, code `logs/code_commit_N48c.txt`).
  The non-converged state is kept as `march/refine_c_N48_D5_+1_maxit_not_converged.npz`.
- A6 (scope, written 2026-12-08 23:21 UTC on t5's hc after the pilot report; no step-2 number exists): the formula's jump gives no
  target (step 1), so step 2's comparison and its Im D descent are dropped. The N 48 march (started 2026-12-08 23:07:33 UTC) is a
  solver-reach test only: can N 48 cross Re D = 3 at Im D = 1. It is stopped when it reaches 2.9+1i (no Im D leg follows) or at the 2 h
  cap, 2026-12-09 01:07:33 UTC, whatever the state (`scripts/watch_N48_cap.sh`, `logs/n48_stop.txt`). The N 32 stop at 4.71875+1i
  stands as its reach. `rho_extrap.py` stays as written and is not run on solves. Step 3 is widened as t5 asked: what the pilot showed;
  how far each N marches; the solve on the cut directly, at real D < 3, for the conjugate pair Delta(D +- i0) by a path around D = 3,
  whether `dss_c.py` can be posed that way, its cost, and the accuracy of rho the Cauchy integral needs; and a plain yes or no on a
  fit-free formula.

## Stage A: the on-cut solver (A7, written 2026-12-08 23:26 UTC, before any Stage A run)

Order of Nathan through t5 (hc and issue comment 7534490363, 2026-12-08): build the solver that works on the cut. Step 2's comparison
with the formula and step 3's scope are replaced by this; the accuracy part of step 3 moves to Stage B. Stage A is `dss_c.py` in
float64, complex unknowns at real D = x_t < 3, reached from the real solution at D 10 by a path in the upper half plane that crosses
Re D = 3 at Im D = 2 (then 4 if 2 stalls) and descends at Re D = x_t to the real axis. Targets x_t = 2.5, then 2, 1, 0 as reach allows.
Budget 8 h of runs from 23:26 UTC, at most 2 threads (nice 10, one thread each) beside the lifts, code on `wip/i1232`
(`solver/complexd/march_path.py`, `stageA_report.py`). Posts at the first on-cut solve and at the end of Stage A; reports every 3 h.

Paths (P2; P4 is P2 with Im D = 4 and the first leg 10+2i -> 10+4i):
- reach: from the stored #1225 state at 10+2i (N 32 and N 48, raw I1225-dh370 march/) along Im D = 2 to Re D = 5, 3.5, 3, 2.5
  (RK counts follow Re Delta, rounded to 0.01, as in the pilot), sub-steps at most 0.5, halved on failure, stop below 1/64 of 0.5.
- descent at x_t: Im D = 1, 0.5, 0.25, 0.125, 0.0625, 0.03125, 0 (the RK counts held at the x_t + 2i value), sub-steps at most
  0.25. The last solve is at real D = x_t, seeded from x_t + 0.03125i by the tangent predictor.
- Every converged point is saved with the Delta_ref its solve used (the pilot's Marcher.save stored the frozen one).

Solve rule (changed from the pilot, stated before any run): Newton to the floor rule, `--cut` 1e-9, `--maxit` 12, success when max|F|
ends below **1e-6** (pilot: 1e-7). Reason: the pilot's N 32 march stopped at 4.71875+1i with floors 1.05e-7 to 1.29e-7, which is
the floor rising with decreasing Re D, not a Newton that fails; the pilot measured nothing that makes 1e-7 the right bar. The error of an on-cut value
is not the floor but its N change (C3) and the Cauchy-Riemann check (C4). Rows with floor 1e-7 or above are flagged F in the report.

Checks (each is run once with its control, which must fail; a control that does not fire stops the work):
- C1 real axis, D > 3. From the N 32 state at 5+1i (Delta_ref 3.2, its true value), descend at Re D = 5 to real D by the same
  Im D legs, solve at real D with complex unknowns. Pass: |Im Delta| <= 1e-13 (the issue's bound; reported met or not met, not
  loosened, as check_real_axis.py does), and |Delta_c - Delta_r| of check_real_axis.py (f) at the final state within the spread of dss.py's
  own solve from other starts at the same N. Control: check_real_axis.py `--control` (n + 1e-3 must fail).
- C2 conjugate. At x_t = 2.5, N 32: seed conj(z) of the x_t + 1i state at x_t - 1i, descend by the mirror legs to real D.
  Pass: |Delta_lower - conj(Delta_upper)| <= 3 max(floor_upper, floor_lower), i.e. <= 3e-6 at floors
  below 1e-6, reported with the floors. Control: the lower descent with `--mutate conj` must fail it.
- C3 N change. N 32, 48 and 64 at each on-cut point, by the same path at N 48 and N 64 where the resampled solve at the point does not
  converge. The change is the estimator: an on-cut value is *resolved to |Delta_64 - Delta_48|* when that is below |Delta_48 - Delta_32|,
  else *N-limited* and not quoted. Control: planted change (N 32 value plus 1e-3) must be classed N-limited.
- C4 Cauchy-Riemann at x_t + 0i: central differences of Delta along the real and imaginary directions at h = 2e-2 and 1e-2, each
  Richardson-extrapolated; pass when they agree within 1e-4 |Delta'| (floors 1e-8 give about 1e-6 of noise at these h). Control:
  `--mutate conj` (#1225) must fail it at the same points.
- C5 formula where it holds, a planted-truth check at transit points: at Im D = 2 and Re D >= 4 (|zeta| < 1, K 48 and K 56 agree
  there) |Delta - Delta_K48| <= 3 |Delta_K56 - Delta_K48| + 1e-5 (the pilot's solve minus formula at Im D = 1 is 1e-6 to 2e-6).
  A failure stops the work until explained. Control: Delta_K48 at conj(D) must fail it.

Measured, without a pass rule: rho(x_t) = Im Delta(x_t + i0) with its N change; for each stop, the Re D, Im D, N and status, and the
floor and the kept singular values of J (smallest kept / largest, count below the cut) at the last converged points, which show whether
the solutions stop existing (a fold or branch point of Delta on the cut) or only the discretization gives out.

Predictions (before any run; one thread, nice 10, load 15):
- seconds per N 32 solve 100 to 180, N 48 200 to 250 (the pilot's);
- N 32 reaches Re D = 2.5 at Im D = 2 with floors below 1e-6: 40%. If it stalls, the stall is above Re D = 3: 70%;
- N 32 solves at real D = 2.5: 30%; N 48 at 2.5: 25% (it needs more than the N 32 pilot at Im D = 1 gave);
- C2 passes where C1 does: 90%; C4 passes: 80%; C1's 1e-13 bound is met at N 32: 20% (the floor is 1e-8 to 1e-7);
- the first on-cut solve, if there is one, lands within 2 h of the launch at N 32.
- A8 (2026-12-08 23:34 UTC, six minutes into the first launch, which is kept in `march/aborted_first_launch/`): the first sub-step of 0.5
  from 10+2i and the next of 0.25 both ended at `maxit` 12 (1.4e-3, then 1.8e-7 from 7.2e-6 two iterations before): Newton was converging
  and was cut off, so `--maxit` is 24. The sub-step grows after a solve of 8 iterations or fewer (pilot solves take 6 to 8; the pilot's 5
  never fired) and the first sub-step is 0.25 (`--h0`). The solved points do not depend on these; the success rule (floor, below 1e-6) is A7's.
- A9 (2026-12-08 23:53 UTC, 19 minutes into the A8 launch): at Im D = 2 a sub-step of 0.25 starts Newton at max|F| 4e-3 and needs 13 to 15
  iterations (214 to 245 s, once 24 iterations and no convergence, 455 s); a sub-step of 0.125 starts at 1e-3 and needs 6 (115 s). The
  per-unit cost is the same and the failures are not, so the Re leg is resumed from the 9.375+2i point with sub-steps of at most 0.125
  (`--h_re 0.125`, scripts/chain_A_N32_resume.sh). The records of the A8 launch stay in march_A_N32_P2.jsonl (same tag).
- A10 (2026-12-09 01:09 UTC, after t5's request, before the data below 5.34+2i): the N 32 floor at Im D 2 (max|F| at the floor rule) is 1.0e-8 at 5.97, 1.4e-8 at
  5.84, 2.6e-8 at 5.72, 3.9e-8 at 5.59, 7.3e-8 at 5.47, 1.17e-7 at 5.34: x11.7 in 0.63 units, 1.7 decades per unit. Exponential fits on the
  last 0.6, 1.5 and 2.5 units (1.74, 1.02 and 0.76 decades per unit) cross the solve rule 1e-6 at Re D 4.8, 4.4 and 4.1, and reach 1.4e-3,
  1.4e-5 and 2.2e-6 at Re D 3. All three cross before 3. Prediction: the N 32 march at Im 2 stalls (floor above 1e-6 or maxit) between Re D 4.8 and 4.1,
  70%. The N 32 floor at Im 1 (pilot) was 8e-8 at 4.88 and 1e-7 at 4.72, 0.6 units lower in Re than the Im 2 floor at the same height; N 48 at Im 1
  is 7e-9 at 5.56 and has not risen yet.
- A11 (2026-12-09 01:09 UTC, t5's order): at 01:45 UTC, or when the N 32 march at Im 2 stops (floor above the solve rule, or sub-step below hmin), whichever is
  first, the N 32 unit i1232-a-n32c is stopped, its data kept (march_A_N32_P2.jsonl, pts_A_N32_P2/), and N 48 starts at Im 2 from
  inputs/march_N48_plain_adaptive_D10_+2.npz (D 10+2i, Delta_ref 2.521), tag A_N48_P2, same path, --h_re 0.125 --h0 0.125, one thread
  (scripts/chain_A_N48.sh). Stop rule: the floor watcher (scripts/floor_watch.py) refits log10(max|F|) against Re D by least squares on the
  converged records at Im D 2 within the last 0.6, 1.5 and 2.5 units of Re D, every 0.5 units of Re D once 2.5 units are done (Re D <= 7.5),
  and takes the Re D at which each line crosses 1e-6 (none when its slope is not negative). A refit predicts a crossing before 3.0 when the
  median of the three crossings is above 3.0. Two refits in a row that predict it stop the unit (reported to t5, data kept). The cap stays
  07:26 UTC. The N 64 cost per solve is stated in that report: from N 32 98 s (Re D < 6.5, Im 2, 0.125 steps) and N 48 206 s (Im 1) the
  cost goes as N^1.85, so N 64 is predicted at about 380 s per solve (measure it by one refine_c resample when a thread is free).
  Note on the reading: the float64 floor rises with decreasing Re D and with Im D and is lower at N 48 than at N 32 at Im 1; that it is N
  truncation is not shown (it is the residual floor of the float64 solve, and may be roundoff growth). The N 48 run is what tests it.
- A12 (2026-12-09 01:42 UTC): C1 as written (the descent from 5+1i returns the real solution, |Im Delta| < 1e-13, Delta equal to dss.py's) FAILS. The descent
  lands at real D 5 on Delta 3.21164 - 0.01869i, max|Im z| 21.3, floors 1e-15; the real solution is 3.22180 (check_real_axis (f)
  passes from np.real(z), which tests the code, not the landing). Im Delta along the descent: 0.5 -0.1184, 0.25 -0.0595, 0.125 -0.0314,
  0.0625 -0.0200, 0.03125 -0.0211, 0 -0.0187; the slope at 0.5 and 0.25 is 0.24, and the line does not reach 0. J has kept singular values
  5e-8 (Im D 0.25) to 1.2e-6 (0.03125) against a largest 8.5. Diagnosis, written before it runs: the reverse march from the real solution
  at D 5 up to 5+1i (scripts/chain_A_C1up.sh) is analytic continuation. If it ends at the 5+1i state (Delta 3.1976-0.2408i) the descent jumped
  branch below Im D 0.25; if it ends elsewhere the 5+1i state (and the march that made it) is not the continuation of the real solution.
  Prediction: it ends elsewhere (the descent's Im Delta slope of 0.24 at Im D 0.5 to 0.25 is smooth), 55%.
- A13 (2026-12-09 01:47 UTC, t5's checks of A12; desk part first, `cr_desk.py`, log logs/A_C1_cr_desk.log): the formulas' Delta(5) = 3.2217019446, Delta'(5) = -0.2343925, Delta''(5) =
  0.0342582 (K 48 and K 56 agree to 1e-9; central differences with h 0.1 and 0.05, Richardson). The formula's Delta(5 + iy) equals its Taylor
  Delta(5) + iy Delta' - y^2 Delta''/2 to 3.2e-7 at y 1/32 and 2.6e-6 at 1/16 (the cubic term), as it must. N 32's real solve is 9.55e-5 above the
  formula at D 5 (the N error of Re Delta). Against the formula (solve minus formula, Re, Im):
  descent 5+1i -> 5: y 0.75 +6.9e-5, +3.4e-4; y 0.5 +7.5e-5, -4.9e-5; y 0.25 +5.3e-4, -7.6e-4; y 0.125 +8.0e-4, -2.1e-3; y 0.0625 -5.6e-4, -5.3e-3.
  Reverse march from the real solution: y 0.0625 +9.4e-5, -7.0e-6; y 0.03125 +9.5e-5, -3.6e-6 (the real solve's own N offset in Re, Im on the formula).
  Reading: the reverse march is the continuation (formula to the N 32 offset); the descent from 5+1i is on it to y 0.5 and off it at 0.25 and
  below, so t5's desk reading (on the continuation to 0.125) is corrected: the departure is between 0.5 and 0.25, with the table's Delta'(5) of
  -0.225 4% from the formulas' -0.2344. (The 5+1i state is on the continuation at the N 32 level: the formula's 5+1i is 3.19782-0.24111i, the state
  3.1976-0.2408i.) Result of A12's prediction: the reverse march ends at 5+0.03125i on the continuation; its end at 5+1i is pending.
  Prediction for `near_null.py` (A13b; the singular vectors of J at 5+0.0625i and 5+0i against w = dz/dtau, the time shift of every block, the
  unit-period FFT derivative of the odd/even extension, Delta's entry 0): the phase row (F_1 - F_-1)/2iN is analytic and has derivative
  Re F_1[p1]/N along w, so it pins the complex shift, not only its real part; overlap of the weakest singular vector with w below 0.3, 65%. The control
  `--mutate_w` (random w of the same block profile) must give an overlap near 1/sqrt(L) = 0.04. If the overlap is above 0.8 the complex solver needs a complex
  phase condition and the criterion goes here before any code.
- A14 (2026-12-09 02:13 UTC; results of A13b and the reverse march first, then the C1b plan, written before C1b runs):
  A13b, `near_null.py` (logs/A_nearnull.log, control logs/A_nearnull_control.log), N 32, D 5, sigma_max 8.5:
  | state | weakest sigma | overlap of v_min with w = dz/dtau | the two weakest: overlaps | \|Jw\|/\|w\| | \|w\| |
  | real solution | 1.38e-6 | 0.001 | 0.001, 0.001 | 0.085 | 31 |
  | descent, y 0.0625 | 1.70e-6 | 0.450 | 0.45, 0.40 | 0.0094 | 349 |
  | descent, y 0 | 3.44e-6 | 0.665 | 0.67, 0.23 | 0.0074 | 485 |
  | control: random w, real solution | 1.38e-6 | 0.024 | 0.02, 0.07 | 0.55 | 33 |
  The prediction (overlap below 0.3, 65%) missed at both descent states, and it holds at the real solution. The criterion's trigger (above 0.8) did
  not fire, so no phase-condition change is proposed. Reading: (i) the real problem's J at D 5 has the same weak spectrum (1.4e-6, 1.6e-6, 7e-6, 8e-6;
  all in the p blocks) with overlap 0.001 against the shift, below the random control's 0.02-0.13: the weak modes are not the time shift;
  (ii) the shift is pinned: the phase row . w is 2.6 (real solution) against |row||w| 5.5; (iii) |J w|/|w| of 0.085 is 5 orders above sigma_min,
  so w is not a near-null vector there; (iv) the overlaps 0.45 and 0.67 are at the descent's states, whose |w| and |z| are 11-16 times and 1 times
  the real solution's (|z| about 23): they are large-amplitude p states, and the weak vectors are p vectors.
  `state_diff.py` (logs/A_state_diff.log): the descent's real-axis landing minus the real solution has |dz| = 36 (|z| = 24), 98.3% of its square on the four
  weak right singular vectors of the real J (sigma 1.4e-6 to 8e-6), |J dz|/|dz| = 4e-3, and both states have F of 1e-15: at real D the complexified N 32
  system has a second solution at Delta 3.2116-0.0187i along a nearly flat valley of the p blocks. Mechanism, as read from the descent log: the first legs
  stopped at floors of 1e-8 with 21, 17 and 19 Newton iterations (the reverse march: 3-4 per solve, floors 1e-10 to 1e-15 up to y 0.5); a residual of
  1e-8 over sigma 1e-6 is a step of 1e-2 along the valley, and the pseudo-inverse cut of 1e-9 (sigma >= 8.5e-9) keeps all of them.
  The reverse march (REACHED 5+1i, seen at 02:10 UTC) ends at Delta 3.198103-0.241500i, not at the descent's start 3.197598-0.240755i: A12's prediction "ends
  elsewhere" (55%) holds. The two 5+1i states differ by |dz| = 4.5 of |z| = 22.7 and dDelta = 5.1e-4 - 7.4e-4i; both have F of 2e-8 and 8e-8,
  and the formula's 3.197815-0.241105i lies 4e-4 from each. N 32 does not tell them apart there.
  C1b, unit i1232-c1b, scripts/chain_A_C1b.sh: the descent of A12 with the same path and settings, from the reverse march's 5+1i state, (a) cut 1e-9 and
  (b) cut 1e-5 (sigma >= 8.5e-5, drops the 8 weakest). Predictions: (a) returns to the real solution (|Delta - 3.2217975| < 1e-6, <= 8 iterations per solve),
  50%: the same code that made the up path, on a state that is on it. (b) returns, 70%. If (a) fails and (b) returns, the cause is the pseudo-inverse on
  the weak valley and C1 is met with cut 1e-5 (to be re-checked at Im D 2 and for the cut-side states before use). If both fail, the descent is path
  dependent at N 32 and the on-cut states are not to be quoted from descents; the on-cut solves must come from a march up from a real solution.
- A14a (2026-12-09 02:15 UTC, correction, t5's point 1): the "Delta'(5) of -0.225" in A13's reading is t5's figure from the table (their desk reading),
  quoted by me and not computed by me. No A13/A14 bar used it: every comparison there is against cr_desk.py's formulas' Delta'(5) = -0.2343925 (K 48 and K 56,
  central differences, Richardson), which agrees with t5's stored-rows value -0.2344. A13's sentence "with the table's Delta'(5) of -0.225 4% from the formulas'
  -0.2344" is the quotation, and the departure of the descent at y 0.25 does not depend on it.
- A15 (2026-12-09 02:15 UTC, t5's point 2, predictions written before any of (a)-(c) is run beyond what state_diff.py already printed): after C1b, before anything
  else, cap 1 h, nice 10, one thread. Scripts: seg_F.py (b), refine_c.py with --dref 3.2 on both states (c).
  (a) already measured by state_diff.py (logs/A_state_diff.log): Delta(landing) - Delta(real) = -1.016e-2 - 1.869e-2i (landing 3.2116412 - 0.0186912i, real
  3.2217975), max|F| 1.33e-15 (landing) and 7.8e-16 (real), both at Delta_ref 3.2. To be re-printed with the other numbers at the same dref.
  (b) |F| at t = 0.1 ... 0.9 on z(t) = (1-t) z_real + t z_landing (and the ends): prediction, an interior maximum above 1e-3 (barrier along the straight line),
  75%; all nine below 1e-6 (flat valley), 10%. The basis: |J dz|/|dz| = 4e-3 at the real solution gives a linear estimate |F| near 0.15 at t = 1, which the
  actual 1e-15 at t = 1 contradicts, so dz is not in the valley's tangent and a straight line is not a path along it. A barrier on the line does not rule out a
  curved valley between the roots.
  (c) refine_c at N 48 (cut 1e-9, maxit 12) from each N 32 state: prediction, the real one converges (max|F| < 1e-6) to Delta within 1e-4 of the formula
  3.2217019 (85%); the landing state converges to a root at 3.20-3.22 - 0.01...-0.03i (the second root survives, Delta differing from the real N 48 one by 5e-3
  to 5e-2) 55%, falls onto the real root 25%, does not converge 20%. N 48 cost per solve of about 200-400 s makes (c) the part that can exceed the 1 h cap.
- A16 (2026-12-09 03:13 UTC, C1b result; predictions of A14: (a) 50%, (b) 70%): both missed.
  (a) cut 1e-9, from the reverse march's 5+1i: the descent needed 17-22 iterations per solve on the first leg and landed at real D 5 on Delta 3.15626-0.04150i
  (not 3.2217975): Delta by y: 0.5 3.21693-0.11900i (reverse march 3.21703-0.11837i), 0.25 3.22264-0.06108i (3.22068-0.05877i), 0.125 3.22866-0.03150i
  (3.22152-0.02933i), 0.0625 3.19678-0.04077i, 0.03125 3.17025-0.05045i, 0 3.15626-0.04150i. C1 FAILS again, from a start that is on the up path: the descent
  is path dependent at N 32 (the downward march is not the inverse of the upward march); and it lands on a different point than the first descent
  (3.21164-0.01869i), so the landing is not one second root but a point on a valley.
  (b) cut 1e-5: STOPPED on the first leg: at 5+0.99219i the floor is 3.3e-6 (> 1e-6 rule) and 1.4e-5, 2.8e-5, ... at the larger steps, at 1 iteration: truncating
  the 8 weakest directions leaves a residual in them above the rule. The cut cannot be raised to 1e-5 as a cure.
  Consequence for the plan, written before the A15 numbers: a descent to real D is not a valid way to reach a state; an up march from a real solution is (A13).
  Whether on-cut states can be reached by any march from the real axis is the question A15 (b), (c) bear on.
- A17 (2026-12-09 03:21 UTC, A15 results and the next run; written before the maxit-40 refinement of the landing state has a result):
  (a) Delta(landing) - Delta(real) = -1.016e-2 - 1.869e-2i; max|F| 1.3e-15 and 7.8e-16 (A14 / state_diff.py, Delta_ref 3.2).
  (b) max|F| on the straight segment (logs/A_roots.log), t = 0, .1, ..., 1: 7.8e-16, 6.5e-3, 1.2e-2, 1.5e-2, 1.8e-2, 1.9e-2, 1.8e-2, 1.6e-2, 1.2e-2, 7.1e-3, 1.3e-15.
  A barrier on the line (prediction: an interior maximum above 1e-3, 75%): hit. Delta runs linearly in t by construction and says nothing here.
  (c) refine_c to N 48, cut 1e-9, maxit 12 (Delta_ref 3.2): the real state converges in 4 iterations to Delta 3.2217048385 (formula 3.2217019446, 2.9e-6 apart;
  the N 32 -> 48 change -9.27e-5) (prediction within 1e-4 of the formula, 85%: hit). The landing state starts at max|F| 5.5e-2 (the real's resample: 5.7e-3), takes damped
  steps (0.03-0.5) and stops at maxit with max|F| 3.5e-3 at Delta 3.2019-0.0170i: not converged, which is the 20% outcome of the prediction; whether the
  second root survives at N 48 is open. Run: the same refinement with --maxit 40 (unit i1232-roots40, outdir march/roots_land40, one thread, within the 1 h
  cap that ends at 04:13). Prediction: it converges (floor rule, max|F| < 1e-6) to a root with Delta between 3.19 and 3.22 and Im Delta between -0.005 and
  -0.03, 45%; converges onto the real root (Delta 3.22170, Im 0), 20%; does not converge in 40, 35%.
- A18 (2026-12-09 03:30 UTC, result of A17's maxit-40 refinement, logs/A_roots40.log, march/roots_land40/): the landing state refines at N 48 to a root, floor after 23
  iterations, max|F| 2.8e-15, at Delta 3.186667-0.015344i (N 32: 3.211641-0.018691i; change -2.50e-2 + 3.3e-3i). The second root survives at N 48 and still differs from
  the real N 48 root (3.2217048) by -3.5e-2 - 1.5e-2i. Against A17's prediction (converges, Delta in 3.19-3.22 and Im in -0.005 to -0.03, 45%): converged, Im in
  the band, Re 3.1867 just below it: a miss on the Re band by 3e-3. It moves 2.5e-2 from N 32 to N 48 where the real root moves 9.3e-5: the second root's Delta
  is not converged in N (it is an N-dependent point of a valley, not a discretization of a fixed solution), so no Delta of it is a value of anything.
  Reading, for the criterion of C1: C1 passes only for a state reached by an up march from a real solution (the reverse march: formula within the N offset
  at y 1/32 to 1, 3-4 iterations a solve to y 0.5), and the on-cut solves have no real solution to start from. Open for t5: whether the up march can be
  continued from Re D > 3 into Re D < 3 at small y (the cut side) and how a state there is told from a valley point (the N change: the valley points move
  by 1e-2 between N 32 and 48, the real branch by 1e-4).
- A19 (2026-12-09 03:33 UTC, t5's two approved proposals; criteria and predictions before any run; code: classify.py, --halve_its of march_path.py, wip/i1232):
  C1 is recorded as FAILED, cause: every descent from 5+1i lands on a root whose Delta moves by 1e-2 and more from N 32 to N 48 (2.5e-2 at the first
  landing, which has a complex Delta 3.2116-0.0187i at real D 5; the real root moves 9.3e-5), A15 (a)-(c) and A18.
  Classifier (classify.py, --selftest with the mutation 'invert' that must fail a control): the refinement N 32 -> N 48 (refine_c.py, cut 1e-9, --maxit 40, floor rule
  max|F| < 1e-6) is converged or it is UNCONVERGED (not classified, and a stop). Converged: |Delta_48 - Delta_32| <= 1e-3 BRANCH, >= 1e-2 SPURIOUS, between UNDECIDED.
  Controls: real D 5 root (9.27e-5) BRANCH, landing root of A18 (2.52e-2) SPURIOUS, C1b landing (D 5, 3.1563-0.0415i at N 32) SPURIOUS (run first, N 48, one thread).
  Up march (chain_A_branch.sh), N 32, march_path.py with --halve_its 8 (a converged solve of more than 8 iterations halves the NEXT sub-step; the point is kept;
  my reading of "halves the step"), floor rule as before, --maxit 24, h_re 0.25, h_im 0.1, h0 0.1, grow_its 8:
  real D 5 (state inputs/march_N32_real_to5_D5_+0.npz) along the real axis to D 3.5; check at 3.5: |Im Delta| < 1e-13 and Delta - formula (K 56 Taylor, refine_c's Delta_f)
  compared with the N 48 value; N 48 refinement and classification at (3.5, 0) as a control (must be BRANCH); then 3.5 -> 3.5+0.3i, then at y 0.3 to Re D 3.0, 2.75, 2.5.
  At each of (3.5,0.3), (3.0,0.3), (2.75,0.3), (2.5,0.3): N 48 refinement from the N 32 state, classify, record Delta_32, Delta_48, the formula value and both
  differences (not quoted as a result). The leftward march stops at the first checkpoint that is not BRANCH (spurious, undecided, unconverged) and reports where.
  y 0.15 only if y 0.3 reaches 2.5+0.3i with four BRANCH checkpoints. Cap 3 h (until 06:35), nice 10, one thread beside the N 48 Im 2 run.
  Predictions: C1b landing at N 48 converged and SPURIOUS 65%, unconverged 30%, other 5%. Real D 3.5 solve reached at N 32 with every sub-step <= 8 iterations 55%,
  reached with some halvings 35%, stops 10%; |Im Delta| < 1e-13 at 3.5 85%; Delta_N48 - formula at (3.5,0) below 1e-5 80%. (3.5,0) BRANCH 90%.
  (3.5,0.3) reached 85%, BRANCH 70%, UNDECIDED 15%, SPURIOUS 10%, unconverged 5%. (3.0,0.3) reached given (3.5,0.3) 75%, BRANCH given reached 55%.
  (2.75,0.3) BRANCH given reached 45%. (2.5,0.3) reached with every checkpoint BRANCH 20%; the first non-BRANCH checkpoint is most likely UNDECIDED (the branch's own N change
  grows toward the branch point at 3, 1e-3 is small): undecided 40%, spurious 30%, unconverged 30% (given a stop at a checkpoint).
- A20 (2026-12-09 03:48 UTC, results of A19's first steps; the chain stopped at its own rule): 
  C1b landing at N 48 (D 5, N 32 3.1563-0.0415i): UNCONVERGED, the floor rule stopped it at it 4 with max|F| 0.20 (resample 0.33), Delta_N2 3.18474-0.03358i, |change| 2.96e-2: not
  classified, so the third control of A19 (must be SPURIOUS) cannot be met by this refinement; prediction unconverged 30% (the minority outcome).
  Real march at N 32 from D 5: sub-steps 5-7 iterations to 3.75; the step to 3.5 failed (stalled floor, max|F| 0.71), halved to 3.625, then 3.5 reached (10 its, Delta_ref 3.46,
  Delta 3.4868363450 with |Im Delta| 5.6e-14, below 1e-13: hit 85%); no sub-step above 8 iterations except the last.
  The N 48 refinement at (3.5, 0) is UNCONVERGED: the resample starts at max|F| 0.84 (at D 5: 5.7e-3), the first Newton step gives 4.5 with damping 0.004 and the floor rule stops
  at it 0 with |change| 0. The N 32 Delta at 3.5 is +6.40e-2 above the formula's (Delta_f of refine_c); at D 5 it is +9.5e-5. Predicted: (3.5,0) BRANCH 90%, formula difference
  below 1e-5 (80%) at N 48: both MISSED (no N 48 value). The chain stopped at its rule (the real start is not BRANCH); no checkpoint at y 0.3 has been run.
  Reading: N 32 does not resolve the real solution at D 3.5 (error 6e-2 against the formula, if the formula is right there), so a N 32 -> 48 change cannot be 1e-3 there
  and the resample is not a start Newton can use. Diagnostic before asking t5 (one thread, N 32 states already stored at 4.5, 4.0, 3.75, 3.625 on the real march): refine each at N 48
  (maxit 40) and classify, to find where the branch stops being BRANCH. Predictions: BRANCH at 4.5 85%, at 4.0 70%, at 3.75 45%, at 3.625 30%; first non-BRANCH at 3.75 or above 65%.
- A21 (2026-12-09 03:58 UTC, A20 diagnostic result, logs/A_branch_diag.log, and a calibration run started within the thread budget; t5 not yet asked):
  N 32 -> 48 on the REAL axis, stored N 32 states of the march 5 -> 3.5: D 4.5 BRANCH (|change| 5.7e-4), D 4.0 UNDECIDED (8.3e-3), D 3.75 SPURIOUS (1.45e-2), D 3.625 SPURIOUS (1.43e-2).
  N 48 against the formula: +6.5e-5, +2.0e-4, +8.2e-4, +2.7e-3 (so N 48 also moves with D, in the same direction). The first control of A19 (the real branch must be BRANCH) holds at D 5
  and 4.5 and FAILS below 4: the 1e-3 / 1e-2 thresholds cannot classify any state at Re D <= 4 with N 32 as the base, so the checkpoints at 3.5 .. 2.5 cannot be classified by it.
  Predictions of A20 against it: 4.5 BRANCH hit; 4.0 BRANCH (70%) missed; 3.75 BRANCH (45%) missed; 3.625 BRANCH (30%) missed; first non-BRANCH at 3.75 or above (65%) hit.
  Calibration (not the A19 march): the N 48 real solution along the real axis from the N 48 root at D 5 (march/roots_real, Delta_ref 3.2) to D 3.5 (march_path.py, --halve_its 8), then N 48 -> 64
  refinements at D 4.0 and 3.5 with the same classifier: does the real branch pass it at N 48 -> 64? Cost per N 64 solve measured on the way. Predictions: the N 48 march reaches 3.5 70%; N 48 within 1e-2 of the formula
  (3.42281) at 3.5 60%; N 48 -> 64 change at 4.0 below 1e-3 (BRANCH) 75%; at 3.5 BRANCH 35%, UNDECIDED 40%, SPURIOUS/unconverged 25%.
- A22 (2026-12-09 04:00 UTC, t5's changes to A19-A21; criteria, controls and predictions before the N 64 data exist):
  (1) Real axis: no classifier. e_N(D) = |Delta_N - Delta_dd| against the stored dd value of hp/data/delta_all.csv (4.5 3.3411373844586, 4.0 3.4454524022278, 3.75 3.4667561198814, 3.5 3.4227909330885)
  for N 32, 48, 64 (branch_err.py, one table; the dd error bars 4.7e-9 .. 6.4e-13 are the floor of e_N).
  (2) Error against N: at each D with three N the spectral fit e_N = A exp(-b N) (two parameters, three points: its residual is the spread over fit choices of the pair (32,48) against (48,64));
  the N for e = 1e-4 at 3.5, and extrapolated to Re D 3.0 and 2.5 by the trend of log e_N and of b with Re D over the real-axis points (an extrapolation spread over fits, not an enclosure),
  with the cost per solve at N 32, 48 and 64 from the jsonl and refine_c seconds. STOP RULE (t5): if 1e-4 at Re D 3 needs N > 128 or more than about 1 h per solve, stop and report: then the march below 3 needs another representation.
  (3) Off the axis, classification by convergence rate. r(state) = |Delta_48 - Delta_64| / |Delta_32 - Delta_48| from refinements N 32 -> 48 -> 64 of the same state (each converged: floor, max|F| < 1e-6, else UNCONVERGED).
  PASS (branch) if r(state) is within a factor 3 of r_real at the same Re D (r_real from the real-axis states: 4.0 and 3.5 now; for Re D below the lowest real point the nearest measured r_real is used, which is a weaker test
  and is said so); FAIL (false root) otherwise. Controls, run before any checkpoint: the real-axis states at D 5 (N 64 refinement of roots_real, whose N 32 and 48 values exist) and D 4.0, 3.5 pass against their own
  r_real by construction (not a test), so the non-trivial controls are: (a) r_real(4.0) within a factor 3 of r_real(3.5) (is r smooth enough to carry a reference to lower Re D: if not, the factor 3 is not usable);
  (b) the D 5 landing root of A18 (N 32 3.2116-0.0187i, N 48 3.1867-0.0153i, refined to N 64) FAILS against r_real(5); (c) the mutation 'invert' (the test on r_real/r) fails (a)/(b).
  Start of the up march: 4.5 (N 32 still passes the fixed thresholds there).
  Predictions: r_real(5) 1e-2 or below (spectral convergence) 70%; (a) holds (4.0 vs 3.5 within 3) 55%; (b) the landing root at N 64 converged 75%, and FAILS (r above 3 r_real(5)) given converged 85%.
  N for 1e-4 at 3.5: 56 to 72, 60%; N for 1e-4 at Re D 3.0 above 128 20%, at 2.5 above 128 45%. N 64 solve at the real axis 3.5 takes under 20 min (refine N 48 -> 64 total) 65%.
- A23 (2026-12-09 04:32 UTC, a finding of the N 48 real march of A21, and its repair; the prediction and the plan are written before the rerun):
  The N 48 march along the real axis with complex unknowns (march_A_B_real_N48.jsonl, moved to march/aborted_N48real_complex/) stepped 4.75, 4.5, 4.25, 4.0 (5-6 its, Im Delta 1e-14), 3.75 (12 its, 284 s) and
  3.625 (17 its, 424 s): the iterates wandered off the axis (Im Delta 5e-3 at it 10) and the solve ended at a ROOT WITH Im Delta = -1.09e-3, max|F| 5.1e-15, Delta 3.459887,
  while the N 32 -> 48 refinement of A20 found a real root at 3.625 (Delta 3.459951, max|F| 1.8e-15). Two roots of the complexified system within 1e-3, one real: the weak directions of J (kept sigma_min / sigma_max
  4.7e-7 at 3.625) carry the Newton noise off the axis, as at D 5 (A14). The prediction of A21 that the N 48 march reaches 3.5 (70%) is not met; the march was stopped at 3.625 by me (04:31),
  its state at 3.625 is complex and not used. The D 5 N 64 control chain (unit i1232-ctl64, waiting on that march) was stopped with it and is relaunched below.
  Repair for the calibration only: every Newton iterate is projected onto the real states (--real 1 in march_path.py and refine_c.py, newton_floor(project=...)); at real D the true solution is real, so this removes
  the valley's imaginary directions and nothing else. Not used off the axis. Rerun from the N 48 state at 3.75 (real, Im 1e-15), steps h0 0.0625 and h_re 0.125 (the step 0.125 to 3.625 was too long), --halve_its 8,
  then N 48 -> 64 (--real 1) at 4.0 and at 3.5; then the D 5 controls (the real root with --real 1, the landing root without). Predictions: the projected march reaches 3.5 80%, all real (|Im Delta| < 1e-13);
  e48(3.5) between 3e-3 and 3e-2 70%; e64(3.5) < 3e-3 65%; N for 1e-4 at 3.5 between 60 and 80 60%. N 64 refine at 3.5 under 20 min 65% (A22).
- A24 (2026-12-09 04:45 UTC, the N 48 run at Im D 2, unit i1232-a-n48, stopped by the solver, not by the watcher's rule): the march from 10+2i reached Re D 5.84375 and stopped on the leg to 5+2i: six sub-steps from 5.71875
  down to 5.83984 ended at the floor rule above 1e-6 (max|F| 6.3e-6, 2.8e-6, 1.8e-6, 1.35e-6, 1.16e-6, 1.05e-6; step below 1/32 of the first). The floor of the converged points rose with falling Re D:
  6.47 1.9e-8, 6.34 2.1e-8, 6.22 2.9e-8, 6.09 1.1e-7, 5.97 2.9e-7, 5.84 8.3e-7 (the watcher's refits: 7.72 no crossing, 7.22 no, 6.72 no, 6.22 crossing 1e-6 at 2.5-4.7 'True'; one True, the rule needs two in a row, the
  refit at 5.72 never happened). Reading: N 48 at Im D 2 reaches 5.84 where N 32 reached about 5.2 (A13), i.e. 0.6 further, not the 2.5 the cut needs; this is the floor of the double-precision residual of the
  state's resolution, the same one that makes the N 32 and 48 real branch drift in A20-A23. The cost of an N 64 solve is being measured on the real axis (A23's chain). No on-cut state was reached; nothing is quoted.
- A25 (2026-12-09 05:11 UTC, the N 64 calibration at 3.5; written before the rerun): the projected N 48 march reached 3.5 (Delta 3.432073701677, real, 10 its, 249 s; A23's 80% hit, e48(3.5) = 9.3e-3 inside the 3e-3..3e-2 band).
  The N 48 -> 64 refine at 3.5 died at iteration 0: the resampled state's residual is non-finite in 128 entries (one block, indices 256-383), at every Delta_ref tried (3.43, 3.44, 3.45) and at N 56 (112 entries).
  Residual of the resampled state is finite at 3.75 (max|F| 1.26e-2) and 3.71875 (1.48e-2), non-finite at 3.6016 and 3.5488 (the same block): the 48 -> 64 resample of the states below about 3.65 sends the shooting
  integration through a singularity. (The D 5 and 4.0 refines, 4 its and 184 s at 4.0, are not affected.) Plan, replacing A22's refine at 3.5: refine N 64 at 3.75 (--real 1), then march N 64 along the real axis
  3.75 -> 3.5 (march_path --real 1, h0 0.0625, h_re 0.0625, --halve_its 8), the N 64 state at 3.5 being the point of comparison. Predictions: the N 64 refine at 3.75 converges (85%); the N 64 march reaches 3.5 (65%);
  e64(3.5) < 3e-3 (60%); cost per N 64 solve 150-350 s (70%). The duplicate D 5 controls in chain_A_branch_N48realP.sh were stopped with it (unit i1232-ctl64b runs them).
- A26 (2026-12-09 07:00 UTC, the calibration's result; the N 64 march stopped by t5's order at 3.664, after its solve at 3.659 ended): numbers in logs/A_calib_summary.log (solver/complexd/calib_summary.py on wip/i1232; mutation `--mutate invert` flips (a) and (a') to FAIL).
  N 64 real march from 3.75: 6 converged (3.734, 3.727, 3.715, 3.697, 3.684, 3.664) and 5 failed (3.6875 floor 2.7e-5 832 s, 3.719 floor 6.1e-4 272 s, 3.671 floor 1.6e-6 349 s, 3.654 maxit 2.3e-3 1054 s, 3.659 floor 1.25e-6 603 s). Converged max|F| rose 2.5e-15 (3.734), 8.4e-14 (3.697), 9.6e-13 (3.684), 4.4e-7 (3.664). N 48 failed once in 8 (3.6875), converged to 1e-14 down to 3.5.
  Cost: N 48 ok solves 144-268 s (24 s per iteration), N 64 ok solves 186-479 s (43 s per iteration, 1.8x); the N 64 refine at 3.75 took 722 s (16 its), at 4.0 184 s, the D 5 control 141 s.
  N 64 - N 48 (N 48 cubic through its four nearest points, control 2.2e-5): -8.5e-4 at 3.75 (same D), -1.3e-3 at 3.697, -1.5e-3 at 3.684, -1.6e-3 at 3.664: the change grows as D falls.
  r: 5 3.0e-2, 4.0 2.0e-2, 3.75 5.9e-2. Predictions graded: r(5) at or below 1e-2 (70%) missed; (a) within 3 (55%) hit at 3.75 instead of 3.5 (ratio 2.98, borderline; r(3.5) not measured); (b) landing root at N 64 converged (75%) missed (40 its, change +9.4e-2+6.3e-2i, 1929 s); N 64 march reaches 3.5 missed; cost per N 64 solve 150-350 s (70%) hit for converged median 322 s, not for the five fails; N for 1e-4 at 3.0 above 128 (20%) not above (99-114); at 2.5 (45%) undecided (121-164).
  Stop rule (t5): at Re D 3.0 N for 1e-4 is 99-114 by two extrapolations from two points (not an enclosure), under 128; at 2.5 it is 121-164, straddling 128. Time per solve at N 100-114 from the 43 s per iteration at N 64 and the 1.8x per 1.33x of N: about 100 s per iteration, 15-40 min per converged solve, but the N 64 march already fails 5 of 11 solves below 3.75 and does not converge below 3.66 in double precision, whatever N. Cause not tested. The criterion's N estimate does not cover that.
