# Bar for the #1176 pilot (written 2026-12-04 before any run, dh170)

Main at 906de79c; hp/qd_window.py extended on branch wip/i1176-pilot (`--kfreeze`, `--plant`, defaults unchanged).
Kernel: venv choptuik-1169-bump-venv (hp at 154aa4ea, multidouble 6.8.0; no hp/src, Cargo.toml or python change since).

## Premise check

The `state` column of hp/data/delta_all.csv is empty for all 1199 dd rows (D 8.25 to about 67). Its 809 filled rows
are pinned rows at D 67.74 to 73.0. The dd rows' states are the 53 files of hp/data/states/ (one per integer D, up*
runs), whose meta D equals the row's D. So the rows are chosen by that match, not by the `state` column.

## Rows

| D | row | err (kind) | state | system |
|---|---|---|---|---|
| 10.0 | dd, run `up`, Delta 2.521078919561944483170335789551694 | 1e-16 (check) | hp/data/states/up_D10.0000.npz, sha256 6bb69db76301fc45 | M 48, 10 nodes, kc 60, no freezing cut |
| 40.020065 | dd, run `up7`, Delta 1.888451664490613837952880883599373 | 2e-15 (check) | hp/data/states/up7_D40.0201.npz, dc5f2053880e5494 | M 32, kc 420, kfreeze 13 |
| 70.114552 | pinned, T73 pin 5, Delta_full1 1.786708623588637743847247048126389 | 8.1e-17 (dd-qd gap) | T73/t73/pin5_D70.1146.npz, a50842b908a71177 | M 32, full system kfreeze 13 from the pinned state |

dd records of the first two (delta_dd.csv): |F| 6.5e-31 and 2.0e-26, max |dDelta/dF| 2.2e2 and 9.6e9. The err of a
"check" row is the size of the resolution and freezing-cut checks near its D, not the arithmetic's error.

## Tool

`hp/qd_window.py --mode full` (newton_qd, the quad-double Newton with the exact Jacobian and its quad-double LU, on the
full system at the state's D, its own Taylor plan at 1e-32): the method that made the rows of data/delta_qd.csv (kernel
rows) and T84-mac's Delta_full1 (notes/QUAD_DOUBLE.md 12.4-12.5). `scan_qd.py` needs a start state and a D range,
and its solve_at is the same newton_qd call. The octo-double corrector (`anm_run.py --corrector od`) is used only if
quad-double stalls above |F| 1e-44 (scan_qd's tol_accept). Threads 2, `nice -n 10`, 1 h per D (timeout), 3 h in total.

## Bars (each can fail)

- B0 (converged): newton_qd converges (|F| <= 1e-50) or stalls with |F| <= 1e-44. Otherwise: octo-double, or reported
  as not polished.
- B1 (the issue's bar): |Delta_polished - Delta_stored| <= err of the stored row. Failing rows are reported as
  discrepancies and not overwritten.
- B2 (planted, detected at its size): the state with s = +10 x err added to its Delta component is polished the same
  way. (a) its first step's dDelta equals -s to 1e-3 relative; (b) its polished Delta equals the unplanted
  polished Delta to 1e-24; (c) B1 applied to the planted polish against the planted start (Delta_stored + s) must FAIL
  (|difference| = s > err). A planted B1 that passes means the check cannot see the perturbation: exit 1.
- Information, not a bar: the linearised shift max |dDelta/dF| x |F_stored| (delta_dd.csv) against the measured shift
  (the row err above covers discretisation checks as well, so B1 is loose by design).

The polished row's err would be the larger of the last step's |dDelta| and |polished (stored start) - polished (planted
start)|: a starts spread, an estimate, not a bound (as the "starts" err of delta_qd.csv). The floor term
max |dDelta/dF| x |F_final| is quoted beside it where max |dDelta/dF| is known.

`check_bar.py` applies B0-B2 to `pilot.jsonl`; `check_bar.py --selftest` plants a B1 check on the unplanted records
(shifting their Delta by 10 x err) which must fail, and a B2 check on a polish that returns its input, which must fail.

## Addendum B3 (written 2026-12-04 21:19 UTC, before its run; B2 stays as it is)

B2 failed at D 70 at every plant tried (+10, +2, +0.1, +0.01 and +0.001 x err; |F| at the end 2.6e-11 to 6.3e-18, not
monotone in the plant). A plant on Delta alone leaves the soft direction of the system: the stored state has |F| 8.5e-29
while its polish moves Delta by 6.4e-17, so J times (polished - stored) is about 0. B3 plants along that direction, so the
start stays near the valley floor.

- B3 start: z' = P + c (S - P) over every component, formed as an exact sum, with S the stored state (inputs/), P its
  unplanted polish (states/pin5_D70.1146_full.npz) and c = 10 x err / (Delta_S - Delta_P), so that Delta' - Delta_P = +10 x err.
- B3a (construction): the realized Delta' - Delta_P equals +10 x err to 1e-9 relative, computed from the saved file, and the
  construction at c = 1 returns S and at c = 0 returns P, array for array.
- B3b (the bar): newton_qd from z' converges (B0) and its polished Delta equals P's Delta to 1e-24 (B2b's criterion).
- B3c: B1 of the polish against the planted start (Delta') must fail (|difference| = 10 x err > err); trivially true,
  recorded.
- Control: a construction at -c (the wrong sign) must fail B3a, and a polish that returns its input must fail B3b
  (check_valley.py --selftest).
- Status: a control added after B2 failed. It does not replace B2; the report states both.

## Addendum B4 (diagnostic, written 21:23 UTC, 12 s after the four runs started at 21:23:34; no bar)

B3 failed as well (start |F| 1.7e-17, one step, stalled; see rec_D70v). To find the plant size the D 70 full-mode polish
recovers at all, the plant is added to P, the polished state, at 8.1e-24, 8.1e-22, 8.1e-20 and 8.1e-18 (rec_D70P*).
A plant is recovered when the run converges and its polished Delta equals P's to 1e-24 (B2b's criterion). The largest
recovered plant is the detection limit of a planted control at D 70; if none is recovered, no planted control of the
full-mode polish exists at D 70 and the polished D 70 value rests on B0 and B1 alone.

## Addendum B5 (written 2026-12-04 21:34 UTC, before any run of diag1176.py; t5's diagnostic, cap 1 h, so it ends by 22:36 UTC)

Hypothesis (t5, 21:31): at D 70 a near-null direction of J along S - P is why the planted polish fails. D 70.114552, full
mode, kfreeze 13, 2 threads, nice 10. S = inputs/pin5_D70.1146.npz, P = states/pin5_D70.1146_full.npz. Every norm is the
Euclidean norm over the L components of the state, the four parts summed, in f64 after the exact difference S - P.
u = (S - P) / |S - P|.

- (a) d = the first Newton step (Solver.newton_q's step, the vector newton_qd adds at lam) from the planted start
  S + 8.1e-16 in Delta (10 x err, exact sum, the plan built from that start as in rec_D70p). f_par = |d . u| / |d| (the
  norm, not its square) and f_perp = |d - (d . u) u| / |d|. (a) holds iff f_par > 0.99.
- (b) v = the right singular vector of J's smallest singular value sigma_min at P (newton_q at P on S's plan, the plan P
  was solved on), by inverse iteration on (J^T J)^-1 (qlu_solve, transpose first) from a random unit vector (seed 0), until
  successive iterates differ by under 1e-8 rad or 40 iterations. theta = arccos |v . u|. (b) holds iff theta < 1 degree.
- The hypothesis holds iff (a) and (b) hold. If it holds, the sweep's control above D 67.7 is the 1e-3 err plant on the
  polished state, judged by B2b, B0 refusing every unconverged polish. If not, report and stop.

Controls, each able to fail:

- K1 (the diagnostic is the run's step): d's Delta component equals rec_D70p's first dDelta (-6.319260781928611e-11) and
  |F| at the start equals its 1.5035801194910869e-09, both to 1e-9 relative. If not, stop: it is not the run's step.
- K2 (the projector, no solver; --selftest): d = -c (S - P) gives f_par = 1 to 1e-12; u rotated by 5 and 10 degrees
  toward a random orthogonal unit vector gives cos 5 and cos 10 degrees to 1e-12, and the 10 degree one fails (a)'s 0.99;
  a random vector fails (a).
- K3 (the estimator): seeds 0 and 1 give vectors within 1e-4 rad; sigma_min from the Rayleigh quotient of (J^T J)^-1
  equals |J v| from residual_q differences, (F(P + eps v) - F(P)) / eps at eps 1e-24, 1e-27 and 1e-30, to 5% at the
  smallest eps that agrees with its neighbour to 1e-3; the same difference on a random unit vector must read at least 10 x
  sigma_min (it fires if the difference does not tell v from a random vector).
- K4 (J against F, beyond the hypothesis; reported, no pass bar): g = (F(S + eps e_Delta) - F(S)) / eps at eps 1e-24 and
  1e-27, and J(S)^-1 g, which must be e_Delta; and d_S, the first step from S unplanted, with |d_pl - (d_S - s e_Delta)| / |d_pl|
  (the linear model of the planted step), s = 8.1e-16.
- K5 (the plan, beyond the hypothesis; reported): the plan is built from the start, and the planted records' plan_steps
  differ from the unplanted ones (D 70: 15 against 10; D 10: 34 against 30). Compare the segments of the plans of S and of
  the planted start, and F(S) on each. If they differ, K5b runs newton_qd from the planted start with S's plan set, so the
  planted and the unplanted polish solve the same discrete system; it is judged by B0 and B2b (planted polish equals P to
  1e-24). K5b is run only if the plans differ.

Reported without a bar: sigma_min, sigma_u = |J u|, |S - P| in 2- and max-norm, the Delta components of u, v, d, f_par of
d_S, |d . v| / |d|, and the five largest components (index, value) of d, u and v.

## Addendum B6 (written 2026-12-04 21:39 UTC, before any run of run_kf.sh; t5's premise check of the freezing cut, cap 1 h)

Question (t5, ERR_SCATTER.md lines 122-138): the polish solves the kfreeze-13 system (p1's harmonics above 13 frozen). Is the
cut's effect on Delta larger than the 2.4e-23 the qd rows carry? Same M 32 (kt 36, kc 146, ks 130), full mode, 2 threads,
nice 10, the plan built from the start as in every pilot run.

- D 70.114552: Delta_13 = the polished state P (inputs/pin5_D70.1146_P.npz, rec_D70, converged at kfreeze 13). Delta_15 and
  Delta_17 = qd_window.py --mode full --kfreeze 15 and 17 started from P (the harmonics freed by the release start at P's values).
- D 68.0: pin5_D68.0000 (T73/t73 at raw 8c1149fce; #940 converged it at kfreeze 13 in 124 s) polished at kfreeze 13, then
  the polished state released to 15 and 17 as above. Delta_13 is that polish.
- Bar: the cut dominates iff |Delta_15 - Delta_13| > 1e-20 at either D. Then the sweep does not start; the report gives the
  cut by D and the cost per row of a release to the kfreeze where Delta stops moving at 1e-23. If both are below 1e-20, the
  sweep goes as decided, with the measured |Delta_15 - Delta_13| added to each polish row's err.
- Measured and reported: s15 = |Delta_15 - Delta_13| and s17 = |Delta_17 - Delta_15|, the exact sum of the four parts.
  s15 is a lower bound of the kf 13 cut only if Delta moves monotonically with the cut, which s17 and the control R2 test.
- A measurement counts only if the release polish meets B0 (converged, |F| <= 1e-50). An unconverged release is reported as
  no measurement, not as a small s15.
- R1 (the release is real, each release run): the start |F| of the released system exceeds 1e-45 (P's |F| at kfreeze 13 is
  9.5e-54), so the system the solver sees changed. If the start |F| is not above 1e-45 the run did not release anything.
- R2 (sensitivity, D 70 only): a kfreeze 11 polish from P (a coarser cut) must move Delta from Delta_13 by at least s15. If
  it does not, Delta does not move monotonically with the cut and s15 is not a size of the cut; reported.

## Addendum B5b (written 2026-12-04 21:40 UTC, after B5's main run and before the subspace run; amended bar)

B5's main run: (a) holds (f_par 0.9952); (b) does not hold as written (theta 33.5 degrees), but the control K3 FAILED: seeds 0
and 1 reach vectors 11.9 degrees apart at the same sigma (3.797408e-24 to 7 digits), so the weakest singular value is a cluster
and one right vector is not defined; K3's difference quotients at eps 1e-24 to 1e-30 also fail (second-order terms exceed
sigma_min). The original (b) is not met and stays reported as not met. B5b repairs the estimator, as an amendment made after
seeing the data, not as a replacement for (b):

- Block inverse iteration on (J^T J)^-1 (qlu_solve, transpose first) with 32 random start vectors (seed 0; seed 1 for the
  control), 60 iterations, Rayleigh-Ritz each iteration; Ritz values sigma_i = 1 / sqrt(rho_i). Reported: sigma_1 .. sigma_32.
- sigma_eff(u) = (u^T (J^T J)^-1 u)^(-1/2), a quantity of the inverse only (no difference quotient). (b') holds iff
  sigma_eff(u) <= 10 sigma_min AND the angle of u to the span of the Ritz vectors with sigma_i <= 10 sigma_min is under 1 degree.
- K3' (the estimator): the spans of the Ritz vectors with sigma_i <= 10 sigma_min from seeds 0 and 1 agree to a largest
  principal angle under 1e-4 rad; the same angle against a random subspace of that dimension must read over 1 degree.
- Reported with it: the fraction of the planted step's norm inside that span, and sigma_eff of the planted step d.

## Addendum B6b (written 2026-12-04 21:42 UTC, after the first three B6 runs, before the next ones)

B6 first result (rec_kf13_D68, rec_kf15_D70, rec_kf17_D70, all converged, B0 met, R1 met with start |F| 4.8e-33 and 6.3e-33):
Delta_15 - Delta_13 = -9.948e-16 at D 70, 1e5 times the 1e-20 bar. The cut dominates by the rule written above; the sweep does
not start. Delta_17 - Delta_15 = +3.39e-18. What t5's rule then asks for is the cut by D and the cost of the release to the
kfreeze where Delta stops moving at 1e-23. Runs, all full mode, 2 threads, nice 10, from the kfreeze-13 polish of that D (P70 =
inputs/pin5_D70.1146_P.npz; P68 = inputs/pin5_D68.0000_P.npz, the rec_kf13_D68 state):

- kf 19, 21, 23, 25 and -1 (no cut) at D 70 and at D 68; kf 15 and 17 at D 68 too. A run that fails B0 is reported as such and
  retried once from the next lower converged release (labeled chained).
- Cut size at K: c(K) = Delta(K) - Delta(-1), Delta(-1) the no-cut polish. Convergence of the sequence: s(K) = |Delta(K) - Delta(K-2)|.
  "Stops moving at 1e-23": the smallest K with s(K') <= 1e-23 for every listed K' >= K (and c(K) <= 1e-23, where the no-cut run is
  the reference). If no listed K meets it, the report says that and gives the last s.
- The error of this reading: the spread of a converged polish at fixed kfreeze from different starts, here P against the chained
  start where both exist (B4's plants returned to P at 9e-29 or less); it is not an enclosure of the cut.
- R3 (the release is the cause, not the start): kf 13 polish from P reproduces P, |Delta - Delta_P| <= 1e-24 at D 70 and D 68.
- R2 (above) kf 11 from P at D 70: |Delta_11 - Delta_13| >= |Delta_15 - Delta_13|.
- R4 (pattern): s(K) falls with K from K = 17 on. A K where it does not is reported; no fit is made.
- Cost: seconds, Newton steps and the plan steps of each run, against the kf 13 run at the same D (117 s at D 70 in the pilot,
  138 s at D 68 in R0 above, each at 3 to 4 jobs on 8 threads).

## Addendum B7 (written 2026-12-04 21:44 UTC, t5's follow-up to B6, before the no-cut runs are read; kfn_D70 and kfn_D68 of the B6b queue have not started)

t5 (hc): no sweep at kfreeze 13. Three items, bars here.

1. No-cut polish cost (kfn_D70, kfn_D68 of the queue; kfreeze -1, all harmonics free, from P of that D). Bar: B0 met and seconds
   <= 2 x the kf 13 run of that D (117 s at D 70, 138 s at D 68, so 234 s and 276 s; at the same load of 3 jobs plus the diagnostic).
   Both met: the sweep is a no-cut polish of the pinned rows and the qd rows, with err = the largest of the kernel gap (2.4e-23)
   and |Delta(no cut) - Delta(highest kf run)| at that D, labeled an estimate. Not met: reported, no proposal for the sweep's form.
2. The near-null cluster without the cut (D 70): (a) one planted run, plant +8.1e-16 (10 x the D 70 row's err 8.1e-17, the pilot's
   B2 size) added to the no-cut polish Pn (inputs/pin5_D70.1146_Pn.npz), qd_window --mode full --kfreeze -1 --plant 8.1e-16
   (rec_kfn_D70p). Bars as the pilot's B2: B0; (a) the first step's dDelta is -S to 1e-3 relative; (b) the planted polish equals Pn's
   Delta to 1e-24. Any of them failing is reported as the plant not being recovered, as at kf 13.
   (b) the weakest singular values of J at Pn by diag1176.py sing (B5b's block inverse iteration, 32 vectors, seeds 0 and 1). The
   estimator's control is the same call at P of kf 13, which must read sigma_min 3.7974e-24 to 5 digits (B5's), and its seeds'
   weak spans must agree (K3': largest principal angle under 1e-4 rad within the cluster). The cluster "remains" iff sigma_min(no
   cut) <= 3.8e-23 (10 x the kf 13 value); "gone" iff >= 3.8e-21 (1000 x); between, "reduced"; the eight weakest values are
   quoted either way.
3. Table of the cut by D: c(K) = Delta(K) - Delta(no cut), K = 13, 15, ..., 25 at D 68 and D 70, from kf_table.py; the 56 qd rows
   and the pinned rows' err against c(13); the interpolation in D for rows between is proposed after the table is read.

## Addendum B7b (written 2026-12-04 21:52 UTC, after kfn_D70 and kf23_D70 ended not converged; before any run below)

Read so far at D 70 (rec_kfn_D70, rec_kf23_D70): the no-cut polish from P takes one Newton step (dDelta -9.913393474e-16, 183 s for
the step against 22 s at kf 21) and then no trial is accepted (|F| 6.7e-33, pivot 1.4e-20): B0 fails, so B7 item 1 is not met. kf 23
steps down by halves (lam 0.5, |F| 9e-17 -> 1.1e-17 over four steps, then none accepted): B0 fails, so its Delta is no
measurement. kf 15 to 21 converge (s(21) = 2.4e-22). B7 item 2 asked for the planted run on the no-cut polish, which does not exist.
Amendment, same bars with these substitutions, written before the runs:

- Chained retries (B6b): kfn_D70c and kf23_D70c from the kf 21 polish (inputs/pin5_D70.1146_K21.npz), kfreeze -1 and 23. B0 and
  R1 as before. A converged chained run is a measurement labeled chained; one that fails B0 again is reported as such.
- Planted control (B7 item 2a) on the kf 21 polish K21 as the proxy of the no-cut polish: qd_window --mode full --kfreeze 21
  --plant 8.1e-16 from K21 (rec_kf21p_D70). Bars as B7: B0, first step's dDelta = -S to 1e-3 relative, planted polish = K21's
  Delta to 1e-24. It tests whether the near-null cluster survives the release to kf 21, not the no-cut system.
- Singular values (B7 item 2b), diag1176.py sing at K21 with kfreeze 21 and with kfreeze -1 (J of the no-cut system at the state
  K21), and at P with kfreeze 13 as the control (3.7974e-24 to 5 digits, K3' under 1e-4 rad). Cluster rule as in B7 against
  sigma_min(13) = 3.7974e-24.

## Addendum B7c (written 2026-12-04 22:12 UTC, after the B7b runs were read; before the four runs below)

Read from B7b (not a run bar): the chained no-cut polish from K21 converged at D 70 (rec_kfn_D70c: 4 steps, 89 s, |F| 8.9e-54,
Delta - Delta(21) = -3.876e-24), so a no-cut polish Pn exists and B7 item 2a can be run on it as written. The planted run on K21
at kf 21 did not converge (first dDelta -6.406e-11 for a plant of -8.1e-16). Runs, all as B6's (full mode, 2 threads, nice 10):

- kfnp_D70: plant 8.1e-16 on Pn (inputs/pin5_D70.1146_Pn.npz), --kfreeze -1. Bars as B7 item 2a: B0; first step's dDelta = -S to
  1e-3 relative; planted polish = Pn's Delta to 1e-24. Any failing reads as the plant not recovered.
- kfn_D68c: no-cut from the kf 21 polish at D 68 (inputs/pin5_D68.0000_K21.npz), the D 68 counterpart of kfn_D70c. B0 and R1.
- kf21S_D70, kf21S_D68: kf 21 polish from the stored pin-5 state S itself (inputs/pin5_D70.1146.npz, pin5_D68.0000.npz), the
  recipe a sweep would run per row. Bars: B0; |Delta - Delta(21 from P)| <= 1e-24 (the start does not matter); seconds reported
  against the kf 13 run of that D (117 s, 138 s) and against two stages (kf 13 then kf 21).

## Note B7d (2026-12-04 22:13 UTC; a recording change, no new bar)

diag_sing_*.json holds the 8 weakest values; the released systems' 8 weakest (kf 21: 4.4e-31 to 3.9e-26; no cut: 2.2e-34 to 2.0e-33) are
below the kf 13 cluster, so the second pass (diag_sing32_*.json) records all 32 values of the block to see where the kf 13 pairs
(3.797e-24, 7.96e-22, 3.13e-19, 2.61e-16, each twice) sit in the released spectra. Same estimator, same states, same seeds.

## Addendum B8 (written 2026-12-04 22:28 UTC, t5's go at turn 3080 on the offers; before any run below)

t5: (1) the cut at D 73.0 and the two 8.1e-20 plants (kf 21, no cut); c(D) is then measured at D 68, 70.1146 and 73 and interpolated over
67.7 to 73.3. The runs are those of B6 and B7 at D 73.0. Start S = inputs/pin5_D73.0000.npz, a copy of
I940-dh610/runs/states/pin5_D73.0000_full.npz (the state of the row D 73.0 of delta_all.csv, kind qd, err 2.4e-23, kfreeze 13).

1. The cut at D 73.0. Runs (full mode, 2 threads, nice 10): kf13_D73 (kf 13 from S), then from its polish P73 (inputs/pin5_D73.0000_P.npz):
   kf13P_D73, kf15_D73, kf17_D73, kf21_D73; then kfn_D73c (no cut, chained from the kf 21 polish). Bars as B6 and B7: B0 on every run
   that is read as a measurement; R1 (a release starts with |F| above 1e-45); R3 (kf 13 from P equals P to 1e-24); R4 (s(K) falls with K
   from 17); B1 for kf13_D73 (|Delta - Delta stored| <= 2.4e-23). c(K) = Delta(K) - Delta(no cut, chained).
   Predictions, written now: c(13) = +9.29e-16 if the line through D 68 and D 70.1146 continues (slope -2.16e-17 per unit D), +9.913e-16
   if it is held. Reading: |c - 9.29e-16| <= 2% of c reads "the line continues"; |c - 9.913e-16| <= 2% reads "held"; elsewhere the
   cut bends and the three points' interpolation is quoted with its spread. A run that fails B0 is no measurement and is not
   replaced by a looser one.
2. Planted control of the kf 21 polish and the no-cut polish: plant +8.1e-20 (1e-3 x the D 70 row's err 8.1e-17, the largest plant
   B4 recovered at kf 13) added to Delta of the polished state of that system: kf21q_D70 (K21 at D 70, kfreeze 21), kfnq_D70 (Pn,
   kfreeze -1), kf21q_D68 (K21 at D 68), kf21q_D73 (K21 at D 73). Recovered iff B0 and |Delta(planted polish) - Delta(unplanted polish
   of the same state)| <= 1e-24 (B4's criterion); the first step's dDelta against -S is quoted. Not recovered: the ladder 8.1e-22 and
   8.1e-24 on the same state, so that the largest recovered plant of each system is known; no ladder run when the first one is recovered.
   Mutation control (kf_table.py --selftest): a record whose polished Delta is the unplanted Delta + S (a polish that returns its input) must read
   "not recovered", and one at the unplanted Delta must read "recovered".
3. Seconds are quoted against the kf 13 run of that D, for the sweep's cost.

B8 result, first part (22:35 UTC, before the ladder runs): kf21q_D70 and kf21q_D68 (8.1e-20 plant on the kf 21 polish) did NOT converge
(3 steps, 328-329 s, |F| 9.9e-18 and 1.4e-17): not recovered. The ladder of item 2 runs for kf 21 at D 70 and D 68 (8.1e-22 and 8.1e-24, tags
kf21q22_D* and kf21q24_D*, list b8_ladder.txt); the same bar (B0 and |polish - unplanted Delta| <= 1e-24). A plant that is not recovered at 8.1e-24 means
the control cannot reach the system's basin at any size above the rounding and is reported as such.

Addendum B8b (2026-12-04 22:39 UTC, after kf21_D73 was read; before the runs below)

kf21_D73 (kf 21 from P73, one stage) did NOT converge: 7 steps, 531 s, |F| 2.26e-18, Newton's |F| halving per step from step 2 on (7.2e-17, 3.6e-17,
1.8e-17, ...), as kf 23 and 25 from P at D 70 and kf 21 from the stored state at D 68 and 70. B0 fails: it is no measurement and is not replaced by a
looser one. kf15_D73 and kf17_D73 converged (6 steps, 154 and 156 s, |F| 3.8e-53 and 3.2e-53); kf13P_D73 reproduces P73 (R3 read in kf_table.txt).
Chained runs, as B7b did at D 70, labeled "c" everywhere (rows of freezing_cut.csv say which record they come from):
 1. kf21_D73c: kf 21 from the kf 17 polish (inputs/pin5_D73.0000_K17.npz, a copy of states_kf/kf17_D73/pin5_D73.0000_P_full.npz).
 2. kfn_D73c: no cut from the kf 21 polish of step 1 (inputs/pin5_D73.0000_K21.npz) when step 1 passes B0.
 3. If step 1 fails B0: kf19_D73c from the K17 state, then kf21_D73c from the kf 19 polish, then step 2. Each stage's start is the previous stage's
    polish. A stage that fails B0 stops the chain and the cut at D 73 is reported as c(13), c(15), c(17) only (no c(21), no no-cut value).
Bars: B0 on every record read as a measurement; R1 on each release; c(K) = Delta(K) - Delta(no cut, chained); the 8.1e-20 plant at D 73 (kf21q_D73,
kfnq_D73) only after the D 70 and D 68 ladders show which plant sizes the kf 21 and no-cut polishes recover.
Predictions, written now (c(13) at D 73 and what the three points give): the line through D 68 and D 70.1146 continues to 9.29e-16, held is
9.913e-16 (B8 item 1). The interpolation spread is the difference between the quadratic through the three points and the piecewise-linear line.

Results B8c (2026-12-04 22:45 UTC; D 73 cut)
 kf21_D73c (kf 21 from the kf 17 polish): converged, 5 steps, 144 s, |F| 2.0e-53 (B0 met). kfn_D73c (no cut from its polish): converged, 4 steps,
 100 s, |F| 2.3e-53 (B0 met). R3: kf 13 from P73 reproduces P73 to 7.9e-49. kf_table.txt reads these as the labeled chained rows (21c, -1c).
 c(K) at D 73.0 = Delta(kf K) - Delta(no cut, chained): c13 +9.2997e-16, c15 -2.5823e-18, c17 -5.8860e-20, c21 +3.6039e-24 (chained from kf 17).
 Predictions of B8b: the line through D 68 and D 70.1146 continues to 9.291e-16, the measured 9.2997e-16 is 0.09% above it (met); the held
 value 9.913e-16 would be 6.6% above the measurement (not met). So c(13) is linear in D over 68 to 73 and the interpolation, not the hold, is what
 the rows take. Interpolation spread (quadratic through the three points minus the piecewise-linear line): at most 1.25e-19 (0.013% of c) over
 D 67.7 to 73.3, at D 71.56; slopes -2.157e-17 and -2.127e-17 per unit D. The 0.3 beyond D 68 and D 73 are the end segments continued
 (an extrapolation, quadratic and linear differ there by 1e-19 at most).
 hp/data/freezing_cut.csv of the pull request is made by `python3 freezing_cut.py RAWDIR` from rec_kf13_D68, rec_D70, rec_kf13_D73 and their kf 15,
 17, 21 and chained no-cut records.

Results B8d (2026-12-04 22:59 UTC; the plant ladders of B8 item 2, read with kf_table.py; the bar was B8's: B0 and |polish - unplanted Delta| <= 1e-24)
 | system | D | plant 8.1e-20 | plant 8.1e-22 | plant 8.1e-24 |
 |---|---|---|---|---|
 | kf 21 | 68.0 | no (3 steps, \|F\| 1.4e-17) | yes (polish - Delta(21) 1.8e-29) | yes (1.3e-28) |
 | kf 21 | 70.114552 | no (\|F\| 9.9e-18) | no (\|F\| 1.9e-16) | yes (1.2e-27) |
 | kf 21 | 73.0 | no (\|F\| 8.3e-17) | no (\|F\| 6.1e-20) | no (\|F\| 1.9e-17) |
 | no cut | 70.114552 | no (\|F\| 1.4e-7) | no (\|F\| 5.4e-15) | yes (4.0e-28) |
 | no cut | 73.0 | no (\|F\| 6.5e-5) | not run (8.1e-24 failed) | no (\|F\| 5.1e-16) |
 The 8.1e-20 plant (1e-3 x the D 70 row's err, recovered at kf 13 in B4) is NOT recovered at kf 21 or with no cut at any D, so item 2's control as written
 fails at every D where it was run. The largest plant recovered is 8.1e-22 at kf 21 D 68, 8.1e-24 at kf 21 D 70 and with no cut at D 70, and none at D 73
 (kf 21 and no cut). 8.1e-24 is 0.34 of the kernel gap 2.4e-23. A smaller plant cannot stand in for the control: the criterion is 1e-24, so a plant
 under it passes B0-only. The first step's dDelta of every run is 8 to 8e4 times the plant (as in B4), which this does not explain. The D 68 no-cut ladder was not run.
 What each unrecovered run is: a polish that stalls (|F| halving per step) or does not accept a step; none returned its input, none is a B0 pass.
 Controls: kf_table.py --selftest exits 0 (control 5: a polish that returns its input reads not recovered).

Addendum B9 (written 2026-12-04 23:06 UTC, t5's decision on (3) at hc after turn 3083; before any run below)

t5: (3) is the kf 21 polish of the 56 rows with err_kind "kernel" (53 kind qd, 3 kind pinned qd) and nothing else; the 754 pinned rows do not run.
The 8.1e-24 plants at D 68 and 70.1146 (B8d) are B0 for the local polish only: they do not test the move the polish makes (c13, about 1e-15) or the
near-null cluster (B5b, B6b). So a route cross-check is added, and a row takes the kf 21 value only where the plant and the route check both cover it.

1. Route cross-check, kf 21 Delta of the system of the row at D 68.0, 70.114552 and 73.0 (the three D of freezing_cut.csv), from two starts.
   Start P = the kf 13 polish of the stored state (inputs/pin5_D<D>_P.npz).
   - D 68 and D 70.1146: route 1 straight, kf 21 from P (rec_kf21_D68, rec_kf21_D70, made before this bar, converged); route 2 chained,
     kf 21 from the kf 17 polish of P (tag rt21_D68, rt21_D70; the kf 17 polishes are states_kf/kf17_D68 and kf17_D70, copied to
     inputs/pin5_D<D>_K17.npz).
   - D 73.0, where straight stalls (B8b): route 1 is rec_kf21_D73c (kf 21 from the kf 17 polish of P, inputs/pin5_D73.0000_K17.npz, made before this
     bar, converged); route 2 is kf 21 from a different kf 17 state, the kf 17 polish of the kf 15 polish of P (13 -> 15 -> 17 -> 21):
     rt17b_D73 (kf 17 from inputs/pin5_D73.0000_K15.npz, a copy of states_kf/kf15_D73/pin5_D73.0000_P_full.npz), then rt21b_D73 (kf 21 from
     rt17b_D73's polish, inputs/pin5_D73.0000_K17b.npz). If rt17b_D73 fails B0, the fallback, written now so that it is not a variant chosen
     after the failure: kf 17 from the stored state S itself (inputs/pin5_D73.0000.npz, tag rt17s_D73, then rt21s_D73), a start that skips P.
   Two routes share the code, the kernel and the stored state; they do not share the path of the iteration, which is what a stall or a basin
   would change. They are not independent of the system itself. Said so in the notes.
   Records: full mode, 2 threads, nice 10, 1 h cap (run_kf.sh), the same plan as the kf 13 run of that D.
   Bars (each can fail; route_check.py applies them and exits 1 on a failure):
   - RB0: every record read converged with |F| <= 1e-50. A run that fails B0 is no measurement and is not replaced by a looser one; the D then
     has no route check, and the rows there keep option A's err.
   - RB1: |Delta(route 1) - Delta(route 2)| <= 1e-24 (t5's bar), the exact sums of the four parts. The route difference is quoted, not rounded
     into the bar.
   - RB2 (control on real data): the same check applied to kf 17 against kf 21 of the same D (their difference is c17 - c21, 5.9e-20 or more)
     must FAIL at all three D.
   - RB3 (mutation control, route_check.py --mutate=route and --selftest): route 2's Delta moved by +2e-24 must fail RB1; moved by +0.5e-24 must
     pass; a record with conv false or |F| 1e-17 must fail RB0.
   Prediction, written now: the route difference is at most 1e-26 at D 68 and D 70.1146 (B4 and B8d recovered plants at 1.3e-28 to 1.2e-27
   on these states, and kf 13 from P reproduces P to 7.9e-49 at D 73), and at most 1e-25 at D 73. A result above 1e-25 anywhere is reported as
   a miss of the prediction even when RB1 passes.
   Pilot and stop rule: D 73.0 first (the hardest point: straight stalls, no plant is recovered). Stop everything below, run nothing else,
   and report to t5 when (a) rt17b_D73 and the fallback rt17s_D73 both fail RB0, or rt21b_D73 (and rt21s_D73) fails RB0, or (b) RB1 fails at D 73.
   Only if D 73 passes do the D 68 and D 70.1146 route-2 runs go (4 runs, about 600 s in total).

2. The rows. After step 1 passes at the three D (if it passes at D 68 and D 70.1146 only, the rows in 68.0 to 70.114552 run and the rest do
   not, since a row beyond the route check's D has nothing to be read against). The 56 rows are polished chained, kf 13 -> 17 -> 21 from the
   row's stored state S (the straight route stalls at D 73 and above, and the chain is one recipe for every row), 4 jobs, 2 threads each,
   nice 10, 1 h cap per stage, one pilot row per state family first (pin5 at D 70.1; pin7 `_full` at D 69.1; T84-mac pinned7_dz at D 72.0), which
   stops the rows if a pilot fails B0 on any stage. Rows 68.0 <= D <= 70.114552 run first.
   Per-row bars:
   - B0 on each of the three stages, |F| <= 1e-50. A row whose stage fails B0 has no kf 21 value; it is listed, and keeps option A's err.
   - B1: |Delta(kf 21) - (Delta_stored - c13(D))| <= err_stored (the kernel gap, 2.4e-23) + 0.15 c13(D), the bar of t5's earlier decision, with
     c13(D) the interpolation of hp/data/freezing_cut.csv. Prediction, written now: every row within 3e-4 c13 (about 3e-19), for the
     interpolation's own spread is 1.3e-4 c13 and the other terms (c21 4e-24, the stored row's kernel gap 2.4e-23) are a thousand times
     smaller. A row beyond 3e-4 c13 and within the bar passes B1 and is listed as a miss of the prediction (the cut table is then not a line).
   - B1c (the control of B1): the same check on the stored Delta shifted by +0.2 c13(D) must fail for every row; row_check.py --selftest
     and --mutate=shift.
   - A row that moves beyond the bar goes to the discrepancy list, is not overwritten, and gets the control of AGENTS.md (a --mutate that
     must fail), as decided before.
   Which rows take the kf 21 value (the claim of the table, written now): those with D in [68.0, 70.114552], the span between the two D where
   the plant (B8d: 8.1e-24 recovered, 1.3e-28 and 1.2e-27) and the route check (RB1) both pass; 24 rows, 3 rows are below 68.0 and 29 above
   70.114552 (D 73 included, where no plant is recovered). Those take err = kernel gap + |c21| + the route difference, c21 and the route
   difference taken at the measured D nearest, the err_kind named "kernel + c21 + route" (an estimate; the route difference is a cross-check
   of two runs), and the Delta of kf 21. The other 32 keep option A's err and the stored Delta; they are polished anyway, for B0 and B1
   (B1 on them is the only test of the cut table between D 70.1 and 73 that does not use the cut's own records).
   The change to delta_all.csv goes through the exporters in a later pull request after #1184 is merged; this addendum is the runs only.

B9 outcome at 2026-12-04 23:18 UTC (the bars above are unchanged; nothing below was run after the stop)

1. Route check: RB0 to RB3 met at all three D (route_check.txt). |difference| 9.4e-48 (D 68), 2.0e-47 (D 70.1146), 1.6e-46 (D 73), against the
   bar 1e-24 and the prediction 1e-26 (D 73: 1e-25). RB2 fires at all three (kf 17 against kf 21: 6.6e-20, 6.3e-20, 5.9e-20). route_check.py
   --mutate=route exits 1, --selftest exits 0. D 73 used the primary pair (rt17b_D73 from the kf 15 polish, then rt21b_D73); the fallback was not run.
   The two routes share the code, the kernel and the stored state; the agreement says the iteration's path does not change the fixed point, and
   it does not test the system. The near-null cluster (B5b, B6b) is not tested by it.
2. Pilot rows (row_check_pilots.txt; row_check.py --selftest exits 0, --mutate=shift exits 1, --mutate=strparts exits 1):
   D 69.1 (pin7 _full, I940-dh610): B0 on all three stages, kf 13 re-polish - stored 9.4e-50, dev 3.0e-21 = 3.0e-6 c13: B1 ok, prediction met.
   D 70.1 (pin5 _full, I940-dh610): B0 on all three stages, kf 13 re-polish - stored -3.5e-28, dev 6.0e-22 = 6.1e-7 c13: B1 ok, prediction met.
   D 72.0 (T84-mac pin7_D72.0000_pinned7_dz.npz, a pinned-mode state of the row's err_kind kernel): kf 13 stage NOT converged, |F| 2.7e-19 after
   6 steps and 362 s (step 0: |F| 3.3e-32, dz 4.1e-9, smallest pivot 4.3e-16, F_new 2.9e-18; then lam 0.5 to 0). B0 fails: the stop rule of B9
   item 2 fires, no further row was started. The kf 17 and kf 21 stages of that row did not run (the chain stops on B0).
   Mistake caught before any bar was read: row_check.py first read the CSV's float64 parts as decimal strings (an error of 1e-17); it now
   reads them as float64 and stops unless their exact sum equals the Delta column to 1e-60 (control --mutate=strparts, exit 1).
3. Not run: 53 of the 56 rows. The two pilots that passed are the two state families of the 24 rows in 68.0 to 70.114552 (all I940-dh610 _full).
   The families without a pilot: T84-mac pin7 _full (D 71.5), T81 conv_pin7 (D 72.8). The 3 T84-mac pinned7_dz rows (D 72.0, 72.4, 73.1) start
   from pinned-mode states that full-mode Newton does not accept (the earlier probe rec_P7, a T73 pin 7 state, stalled the same way).

B10 outcome at 2026-12-05 00:03 UTC (t5's go at 2026-12-04 23:2x UTC on the 22 rows and on the one-step rows; the bars of B9 are unchanged, nothing was loosened)

1. The 22 rows of rows_in.txt (run_rows_in.log, row_chain.sh: kf 13 from the stored state, kf 17 from that polish, kf 21 from that) and the pilots of
   B9 item 2 (D 69.1, 70.1), 24 rows of D 68.0 to 70.1, all pass B0 on the three stages (conv, |F| <= 1e-50) and B1 (row_check_all.txt,
   row_check_all.csv; 8659 job-s in all, per stage 43-79 s, 121-157 s, 114-181 s). The kf 13 re-polish of the stored state differs from the stored
   Delta by 6.9e-28 at most (the stored states are converged solutions of the kf 13 system). |Delta21 - (Delta_stored - c13(D))| is 9.3e-6 c13 at most
   (prediction <= 3e-4 c13, bar err_stored + 0.15 c13): ok and prediction met on all 24. B1c (the stored Delta shifted by +0.2 c13) fires on all of them
   (25 of 25 counting D 72.4). row_check.py --mutate=shift exits 1 (B1 ok 0 of 25), --mutate=strparts exits 1, --selftest exits 0. The exit code of
   the plain run is 1 because D 72.0 and D 73.1 fail B0 (item 2), as the run was planned.
   With D 70.114552 (B9 item 1: kf21_D70 and rt21_D70, B0 and the route check pass; no B1 there: its stored dd Delta differs from the qd kf 13 value by
   -6.353e-17, its own err, so B1 would test nothing) these are the 25 rows that take the kf 21 value.
2. The three T84-mac pinned7_dz rows (rows_stall.txt, started 23:25 UTC; the kf 13 stage from the stored pinned-mode state in full mode). Delta(polish) -
   Delta_stored is the "move" column of hp/data/delta_kf21.csv:

   | D | dz at the stored step | kf 13 polish | \|F\| | steps | seconds | move |
   |---|---|---|---|---|---|---|
   | 72.0 | 4.065e-9 | not converged (stalls) | 2.7e-19 | 6 | 362 | 2.398e-23 |
   | 72.4 | 1.574e-9 | converged | 1.9e-53 | 5 | 128 | 3.839e-24 |
   | 73.1 | 5.971e-8 | not converged (lam 0.5 steps, then 0) | 7.4e-18 | 10 | 572 | 4.647e-20 |

   So the rows are not alike: D 72.4 converges at kf 13, 21 and 17 (B0 ok on all three; kf 21 dev 1.7e-4 c13, inside the prediction 3e-4 c13) and moves 0.16 kernel gaps; D 72.0 stalls and moves 1.0 kernel gap; D 73.1 does not converge (|F| falls by
   half per step, then the step is refused) and moves 4.6e-20 = 1.9e3 kernel gaps = 5e-5 c13. For D 72.0 and D 73.1 the move is a lower bound on the
   distance to the converged Delta, which the iteration did not reach. All three stay one-step values (no |F| after the step) in the table.
3. onestep_survey.py (onestep_survey.txt): of the 57 qd-valued rows of delta_all.csv, 53 come from a converged record, 4 are one-step values:
   D 72.0, 72.4, 73.1 and D 73.265722 (pins qd + cut, F_full 3.5e-25, dz 7.9e-6), which was not measured here.

Addendum B11 (written 2026-12-05 04:17 UTC, t5's approval of the plan I sent at 04:15 UTC, hc turn 3133 and after; before any run below)

t5's terms: gate (2) of my message, with (a) the new err_kind registered in hp/data/err_kinds.csv as a cross-check (the agreement of the kf 21 polish with
stored - c13; the two share the kernel and the stored state, and its row says so), err = max(3e-4 c13, the row's measured |D21 - (stored - c13)|);
(b) a row takes it only if B0 holds on every stage and B1 is within the 3e-4 c13 prediction, a miss keeps stored + cut and is listed; (c) 72.0 and 73.1
take it if the kf 17 -> 21 probe converges (B0 on both stages), and keep their value and err unchanged if it fails, with no stored - c13 subtraction;
(d) B9's outcome as gate (1) would have given it is reported too: the rows past the plant's reach are named; (e) the c13(D) points go into the cut table
only if they agree with the 3-point interpolation within its 1.3e-4 c13 spread, or the disagreement is explained. Branch wip/i1176-kf21b from main
95673449.

Runs (row_chain.sh, run_kf.sh and row_check.py as in B9 and B10; 2 threads and nice 10 per job, 4 jobs, 1 h cap per stage):
 1. Pilots, one per state family without one: D 71.5 (T84-mac pin7 _full), D 72.8 (T81 conv_pin7), D 73.0 (I940 pin5 _full, where the chain needs kf 17).
    The 4th slot runs the probe of item 7 for D 72.0. Stop everything and report if a pilot fails B0 on any stage.
 2. The other 26 rows of rows_out.txt (without 72.4 and 73.1, which ran in B10), D ascending. A row failing B0 on a stage is listed and keeps its stored
    value; two failures in a row stop the sweep.
 3. Bars per row: B0 on each stage (conv, |F| <= 1e-50); B1 |D21 - (stored - c13(D))| <= 2.4e-23 + 0.15 c13; B1c (the stored Delta shifted +0.2 c13 must
    fail B1 on every row; row_check.py --mutate=shift exits 1, --selftest exits 0). Prediction, written now: |D21 - (stored - c13)| <= 2e-4 c13 (about
    2e-19) at every row past D 70.1. In range the maximum was 9.3e-6 c13; the cut table's interpolation spread is at most 1.3e-4 c13 (B8c); D 72.4 gave
    1.7e-4 c13. A row above 3e-4 c13 is a miss: it keeps stored + cut and is listed.
 4. c13(D) measured at each row: c13 = D13(polish) - D21 + c21, with c21 = +3.6e-24 (D 73) to +4.0e-24 (D 68). Compared with freezing_cut.csv's
    interpolation at that D; (e) decides the table.
 5. Plant control on the kf 21 polish of the chained K21 state: 8.1e-24 at D 71.5 (after its chain) and at D 72.4 (K21 of B10's rwD72.4_k21), B8's bar (B0
    and |polish - unplanted D21| <= 1e-24). Prediction, written now: not recovered at 72.4 (none at D 73, B8d); at 71.5 no prediction (recovered at D
    70.1146 and not at 73). The result sets the span the plant reaches; it is reported as such (d) and does not gate the rows under (2).
 6. Route check 2 at D 71.5: route 1 is the row's chain (kf 13 -> 17 -> 21), route 2 is kf 13 -> 15 -> 17 -> 21 from the same kf 13 polish (rt15_D71.5,
    rt17b_D71.5, rt21b_D71.5). RB0, RB1 (1e-24), RB2 (kf 17 against kf 21 must fire) and --mutate=route as in B9 item 1; prediction <= 1e-25.
 7. Probes for D 72.0 and D 73.1: kf 17 straight from the stored state (rows/T84-mac__pin7_D7x.0000_pinned7_dz.npz), then kf 21 from that polish; B0 on both
    stages. Reason (written before the run): the kf 13 stage stalls with |F| halving per step, the signature that stalled kf 21 at D 73 and that the
    chain cured, and kf 17 straight from P converged at D 70 and D 73 (B6b, B8b). One probe per row; a failure leaves the row at its stored value and err
    (t5 (c)), no second variant. D 73.265722 does not run (its err is 5e-16 pins qd).
Stop rules: a pilot failing B0 on any stage; two failures in a row in item 2. A control that fires on real data stops the work until the cause is known.

## B11 item (e), the fit of the chord profile (written 04:4x UTC, before the 26-row sweep finished; the points of D 71.5, 72.4, 72.8, 73.0 and the in-range rows were already in)
Seen so far: past D 70.1146 the table's interpolation differs from the measured c13 by 2.3e-4 c13 at D 71.5, 1.7e-4 at 72.4, 6.8e-5 at 72.8
(above the 1.3e-4 c13 spread at 71.5 and 72.4); in range the difference is 9.3e-6 c13 at most, S-shaped. t5: "fit the chord profile when all 29 are in".
c13_fit.py fits the measured points c13_meas(D) (c13_points.csv, row_check.py --c13) with the three table nodes. Written now:
 F1. A quadratic on each side of the node D 70.114552 (continuous at the node, slopes free) reproduces every measured point to 1e-5 c13 (the in-range
     level); the profile is then the chord error of a convex c13(D), explained, and its curvature is quoted per segment.
 F2. The fit's curvature on [70.114552, 73] explains the profile past 70.1146 as a quadratic bubble: the measured profile at every point past 70.1146 is
     within 1e-5 c13 of the chord error of that quadratic. (F1 and F2 are one test, two readings; the first is the stricter.)
 F3. Planted truth: points at the real D with a known piecewise quadratic, noise 1e-7 c13: the fit recovers the curvatures to 5%; adding 5e-5 c13 to one
     point must make F1 fail (control).
 Decision: the 29 points go into freezing_cut.csv only if the profile past 70.1146 is within the 1.3e-4 c13 spread (it is not, at 71.5 and 72.4) or F1 and
 F3 hold AND the table can take them without dropping a column (the table's c15, c17, Delta_none are not measured at these D). Otherwise they stay in
 data/delta_kf21.csv's c13_meas column and in c13_points.csv, and the table keeps its three nodes.

## B11 outcome (written 2026-12-05 05:19 UTC, after the sweep ended 05:11 UTC; the bars above were not changed)

Runs: pilots 71.5, 72.8, 73.0 and the 72.0 probe (04:19 UTC), the 26 other rows D ascending on 4 jobs (sched_b11_sweep.log, 04:5x to 05:11), the plants at
71.5 and 72.4, route check 2 at 71.5. row_check_all.txt / row_check_all.csv hold every row; c13_points.csv the measured c13; c13_fit.txt the fit.

Item 1 and 2, B0 and B1 (row_check.py on I1176-dh170; 56 rows listed, 55 with a kf 21 value):
 - B0 held on every stage of 55 rows (conv, |F| <= 1e-50). No pilot and no sweep row failed; the stop rule did not fire.
 - B1 ok 55 of 55 (|D21 - (stored - c13)| <= 2.4e-23 + 0.15 c13). B1c (stored +0.2 c13) fires 55 of 55; row_check.py --mutate=shift exits 1 (B1 ok 0
   of 55), --mutate=compare exits 1, --mutate=strparts exits 1, --selftest exits 0, --compare data/delta_kf21.csv agrees on 55 of 55.
 - |dev|/c13 (dev = D21 - (stored - c13), c13 the table's): below D 68, 3 rows, at most 1.34e-5; D 68.0 to 70.114552, 24 rows, at most 9.31e-6 (the in-range
   level of B8c); past D 70.114552, 28 rows, at most 2.32e-4 (D 71.65). Every row is inside the 3e-4 c13 gate (B2): the largest uses 77% of it.
 - Prediction (<= 2e-4 c13 past D 70.1) missed at 9 rows, all inside the gate: D 71.4 2.23e-4, 71.462207 2.27e-4, 71.5 2.28e-4, 71.6 2.31e-4, 71.65 2.32e-4,
   71.948161 2.24e-4, 72.0 2.20e-4, 72.061921 2.15e-4, 72.15 2.05e-4. The prediction was a guess from three points (71.5 not among them); the profile
   peaks at 2.3e-4 c13 near D 71.6.
 - Delta(kf 13 polish) - Delta_stored is at most 3.0e-23 over the 55 rows (the kernel gap, 2.4e-23, B8c): the stored value is the kf 13 polish of the same state,
   so dev measures the cut table's interpolation error and nothing else. The agreement is not independent of the stored state and the kernel (the err_kinds
   row says so).
 - Stage cost, mean seconds per row (2 threads, nice 10): kf 13 74, kf 17 150, kf 21 136.
Probes (item 7): D 72.0 kf 17 straight from the stored state converged (|F| 2.4e-53, 6 steps, 142 s), kf 21 converged (5 steps): it takes the value, dev
 2.09e-19 (2.2e-4 c13). D 73.1: kf 13 stalls (|F| 7.4e-18, 10 steps), kf 17 straight does not converge (|F| 1.4e-16 after 5 steps, 427 s) and kf 21 is not
 run: the row stays one-step, value and err unchanged, no stored - c13 subtraction (t5 (c)). One probe, no second variant. D 73.265722 did not run.
D 72.4 (B10's chain, converged at 13, 17, 21, dev 1.6e-19 = 1.7e-4 c13) takes the value under (b), as t5 confirmed.

Item 5, plant control (8.1e-24 on the kf 21 polish; B8's bar: B0 and |polish - unplanted D21| <= 1e-24):
 D 71.5 (after its chain): NOT converged, |F| 1.17e-17, 2 steps, 331 s. D 72.4: NOT converged, |F| 1.55e-17, 2 steps, 331 s. Both fail B0, as at D 73
 (B8d, |F| 1.9e-17): the plant is recovered at D 68.0 and 70.114552 and at no D past it. Prediction (not recovered at 72.4; none for 71.5) held.
(d) B9 as gate (1) would have given it: only D 68.0 to 70.114552 is covered by the plant and the route check together (25 rows, already at kf 21). The plant
 reaches no row past D 70.114552 (28 rows: 70.15 to 73.0, among them 72.0, 72.4 and 73.0) and none of the 3 rows below D 68.0 (67.742203, 67.8, 67.9). Under gate (1) those 31 rows keep stored + cut with err 9.3e-16 to 1.0e-15. Under gate (2) they take the kf 21 value with err = max(3e-4 c13, |dev|)
 = 2.8e-19 to 3.1e-19, kind "kf21 vs cut" (a cross-check, not a plant bound).

Item 6, route check 2 at D 71.5 (kf 13 -> 17 -> 21 against kf 13 -> 15 -> 17 -> 21 from the same kf 13 polish): |difference| 1.06e-46 (RB1 bar 1e-24,
 prediction <= 1e-25): ok. RB2 control (kf 17 against kf 21): 6.1e-20, fires. route_check.py --mutate=route exits 1 (2.0e-24), --selftest exits 0.
 route_check_b11.txt covers D 68, 70, 71.5, 73.

Item (e), c13_fit.py on 55 points (the 3 table nodes among them; c13_points.csv):
 - The table's interpolation differs from the measured c13 by at most 1.3e-5 c13 below the node D 70.114552 (3 rows below D 68 and 24 in range) and by up to 2.32e-4
   past it. 18 rows (D 70.85 to 72.55) exceed the interpolation's 1.3e-4 c13 spread of B8c.
 - F1 FAILS: the two-sided quadratic through the node (slope and curvature below -2.157e-17 and 2.1e-23; above -2.157e-17 and 1.02e-19, absolute c13 per D and
   D^2) leaves at most 1.53e-5 c13 (D 73.0), rms 6.6e-6; the bar was 1e-5. The residual is S-shaped (+1.0e-5 at D 70.6, -8e-6 at 72.15, +1.5e-5 at 73), a
   cubic term. F2 fails with it (same residual). F3 holds: c13_fit.py --selftest exits 0 (planted curvatures recovered, +5e-5 c13 on one point fails F1).
 - Post hoc, not a pass: one polynomial through all 55 points leaves 7.6e-6 c13 at degree 3 and 3.4e-7 at degree 4.
 - The disagreement is explained as the chord error of a smooth c13(D) whose curvature rises past the node (a bubble of 2.3e-4 c13 peak), but F1 failed, so by
   the decision rule above the points do not enter data/freezing_cut.csv: the table keeps its three nodes, and the measured values stay in data/delta_kf21.csv's
   c13_meas column and in c13_points.csv. The rows' values are D21 and do not use the table; the table enters their err only through the 3e-4 c13 band, which
   the largest measured interpolation error (2.32e-4 c13) respects.
