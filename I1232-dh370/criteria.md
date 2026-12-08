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
