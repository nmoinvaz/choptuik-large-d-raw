# I1230-mm5: report on #1230, fitting the 24 near-null coordinates across D

Machine mm5 (Mac mini M5 Pro, 18 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1230.
Report written 2026-12-06 00:16 UTC (clock); section 7 added 00:29 UTC. Status words as in AGENTS.md. Every ± below is named by kind.

## Answer

No. From the stored coordinates of the 22 ladder states, a fit across D does not give #1129's 24 near-null coordinates to 1e-20.
The only two coordinates that matter for Delta (v22, v23) are predicted at D 1000 (left out of the fit) to 1.1e-7 and 8.5e-8. They
are needed to 1.4e-21 and 2.7e-22 for 1e-26 in Delta. The stop rule fixed before the run fired for both: **the fit does not reach
the 1e-26 level**. No start is quoted. The result is numerical evidence, not a bound.

## Premise (from #1129 and the issue)

Delta's error from the frozen coordinates is w.a, with w = V^T e_Delta. Only the top of w is large:

| coordinate | w | error allowed for 1e-26 in Delta (alone) |
|---|---|---|
| v23 | 3.724e-5 | 2.7e-22 |
| v22 | 6.998e-6 | 1.4e-21 |
| v21 | -2.94e-6 | |
| v20 | 7.3e-7 | |

#1129's degree-2 start gave w.a = 6.8e-16. The ladder fit gives Delta to 5.9e-24 (E, from the issue).

## 1. The R_B test (t5's design, old kernel): no verdict

Does the frozen solve need R_B = F_full - F_noB (bands 1 and 2) when the 24 coordinates are frozen at their true values?
Criteria `rb_test/criteria_rb.md` (written 22:58 UTC 2026-12-05, before the script existed), script `rb_test/rb_test.py`,
D 1000 planted state z0, kernel built from #1129's own branch (`site_i1129_n1`, 7ef20bd5, multishoot 4.1.0, multidouble
git 09f1118, isa neon).

| quantity | value |
|---|---|
| K1: max abs F_noB(z0) mine - #1129's stored FA0 | 0.0 (bar 1e-100) |
| K2: R_B(z0) vs #1129's RB1 + RB2 | 4.8e-127 (bar 1e-70; #1129's own difference 4.8e-127) |
| V1: n, sigma_24, sigma_25, abs(V^T e_Delta)^2, gain_P | 24, 5.223e-28, 2.505e-23, 1.445e-9, 2.334e20, all equal #1129's |
| I1: shift from (I - UU^T) R_B vs from R_B | relative 5.6e-147 |
| max abs R_B(z0) | 2.9834e-44 (row 162; nonzero rows 144 to 287) |
| r_proj = max abs (I - UU^T) R_B; ratio to max abs R_B | 2.9834e-44; 1.0000 |
| shift, V from K | +1.5769e-33 |
| B1: bound gain_P x r_proj | 6.96e-24 (holds) |
| shift, random V, seeds 1 to 7 | +3.4737e-31, +1.8716e-31, -1.7969e-31, +5.0001e-31, -4.9928e-33, -1.7846e-31, +3.2679e-31 |

**Verdict: none.** The control C1 (random V must shift Delta by more than 1e-20) did not fire: R_B(z0) is 3e-44, so any frozen set
gives a tiny shift (at most 5.0e-31 over seven seeds). By criteria_rb.md as written the test cannot tell V's role. The relative
criterion r_proj / max abs R_B <= 1e-27 measured 1.0000 and fails as written. `rb_test.py` prints "FAIL" for the pass rule; t5's
reading of the criteria (C1 not fired, so no verdict) is the one adopted. The control bar (1e-20) was set without checking
R_B(z0) against #1129's RB1 + RB2; the fault is in the design, not the run (t5, comment 7448109160).

What the run does measure: at D 1000, dropping bands 1 and 2 moves Delta by 1.58e-33 with K's 24 directions frozen and by at most
5.0e-31 for any of seven random frozen sets. What decides Delta's error is the frozen values' error along w.

Each check was seen to fail under its mutation (`run_rb_mutations_old.log`): `--mutate=kernel` fails K1, `rb` fails K2, `bar`
fails V1, `wrongU` fails I1, `ctlV` fails only C1.

## 2. Step 1: where each coordinate can be formed (`step1/avail.py`, `avail.json`)

Only p1's odd harmonics above a state's kfreeze are held values. The held part of coordinate i at D is bounded by
Cauchy-Schwarz; a coordinate is formable at D if that bound is at most 1e-21.

| coordinates | formable at |
|---|---|
| v22, v23 | all 22 D (250 ... 20000) |
| v00 to v21 | 4 D: 250, 300, 1000, 1291 |

**Assumption.** M 32 states (D 250 to 519) have no harmonics above 31, so their held part is taken as D 1000's p1 amplitude above
31 (`amp31` in avail.json). This is a proxy, not a measurement.

States are the ladder states joined to x_J = sqrt(1/2) (`make_starts.sh`, `join_start_held.py`). The wiring was checked against
#1129's own planted D 1000 start (`control_d1000.py`: agrees to 1e-60; its `--mutate=shift` control fails as it must).

## 3. Step 2: the planted-truth test, registered as FAIL

`step1/criteria_step2.md` (written before the run), runs `planted_fit_v22v23_t21.json` (21 trials; scored) and
`planted_fit_v22v23.json` (15 trials; defect below), scored by `score_planted.py`.

| rule | result |
|---|---|
| 1, accuracy in noise-limited cells (p90 at most 10 eps) | PASS (p90 0.78 to 1.02 eps poly6, 2.1 eps pole_far at 1e-16, 6.4 and 1.8 eps asym at 1e-20 and 1e-16) |
| 2, an error bar covers in at least 90% of trials in every full cell, clean and mutated | PASS for all three: lowest coverage loo_rms 1.000, spread 0.976, loo_nbr 0.905 (at the edge) |
| 3, detection of a 10 eps shift at one D (interior caught at least 0.90, false flags at most 0.10) | **FAIL** in 7 checks over 4 cells: poly6 at 1e-16 (0.85; flags 0.12), pole_far at 1e-16 (0.32), asym at 1e-20 (0.21; flags 0.21), asym at 1e-16 (0.62; flags 0.12) |

**The test is registered as FAIL.** Cause for pole_far and asym: the degree LOO picks is 8 to 14 of 21, and a fit that flexible
absorbs a 10 eps shift at one D. This does not explain poly6 at 1e-16 (degree 6, the truth's; a marginal miss).

**Defect.** The 15-trial run cycled the shifted D over the 15 smallest of the 21 fitted D and never shifted the six largest,
against the criteria's "every fitted D". Rerun with 21 trials (same seeds for the first 15). Both runs fail rule 3 the same way.

**Amendment** (`step1/criteria_step2_amendment.md`, pushed e3dbb845a before the real fit ran): rule 3 becomes reported, not scored;
the real run claims no outlier detection and uses only the LOO accuracy and the error bars that passed rule 2. No threshold moved.

## 4. Step 3: the real fit (`step1/fit_real.py`, `fit_real.json`, `fit_real.log`)

D 1000 left out; 21 fitted D; Chebyshev basis in x = 1/(D-1) on [x(20000), x(250)], 150-digit least squares, degree by
leave-one-out (PRESS rms, ties to the lower degree), at most degree 14. a = predicted - stored at D 1000.

| coord | degree | a | allowed | a / allowed | loo_nbr | loo_rms | spread | LOO above 1e-20 |
|---|---|---|---|---|---|---|---|---|
| v22 | 3 | -1.13337e-7 | 1.43e-21 | 7.9e13 | 2.17e-7 | 5.71e-7 | 1.21e-6 | 21 of 21 |
| v23 | 1 | +8.53767e-8 | 2.69e-22 | 3.2e14 | 1.40e-7 | 1.59e-7 | 1.57e-7 | 21 of 21 |

Stop rule (fixed in the amendment before the run): LOO errors above 1e-20 at more than half of the fitted D, or degree at least 8.
Both coordinates stop on the first condition. Formal w.a = -7.9e-13 + 3.18e-12 = 2.4e-12, which is not quoted as a start (3500 times
#1129's 6.8e-16).

**Kinds of error bar. None is rigorous.**

* loo_nbr: the larger held-out error at the two fitted D beside the target (896 and 1291). An estimator, not an enclosure.
* loo_rms: rms of the held-out errors over all fitted D, dominated by the end points. An estimator.
* spread: range of the prediction over the degrees within 2 of the chosen one. A spread over fit choices.

Each covers a here (a is 0.52 and 0.61 of loo_nbr).

**What the LOO errors look like.** Smooth in D (v23 changes sign 3 times over 20 neighbors, v22 4 times); no jump at the M 32 to
M 48 step (D 519 to 622) or at the kfreeze changes (23, 25, 31). rms LOO by degree has a floor: v23 1.6e-7 to 1.9e-7 at degrees
1 to 4, rising from degree 5; v22 5.7e-7 to 6.9e-7 at degrees 2 to 4. More terms do not help.
Smallest held-out error at any D: 1.3e-9 (v23, D 747) and 1.4e-8 (v22, D 6666).

**Readings, unverified, untested:** (1) the stored coordinates are determined by their own solves only to about 1e-7 along these
directions; (2) they carry structure in 1/(D-1) the Chebyshev basis cannot take. The planted test and the cross-check say the 1e-7
is not the fit's own arithmetic.

**Independent check** (`step1/crosscheck_fit.py`): monomial basis, mp.qr_solve, brute-force LOO; shares no code with fitlib. Worst
relative difference from fit_real in a and every LOO error 4.65e-40 (bar 1e-30). Its control `--mutate=degree` fails as it must
(relative difference 30.5, rc 1).

**The other 22 coordinates** (v00 to v21): stored values at D 250, 300, 1000, 1291 only, listed in `fit_real.log`. No fit and no
claim, as ordered. The order's premise, "Delta does not depend on them (w lies on v22 and v23)", holds only to about 10% of |w| (v21's w is 8% of v23's), not
to the 1e-26 level: see section 5.

## 5. Discrepancies and corrections

* w is not zero on the other 22 coordinates. From `V_D1000.json`: v21 -2.94e-6, v20 7.3e-7, v19 to v11 between 1.4e-8 and 1.4e-7, all
  of them smaller than v22's 7.0e-6 and v23's 3.7e-5. For 1e-26 in Delta each alone would need: v21 3.4e-21, v20 1.4e-20, v17 and v18 7e-20
  to 8e-20 (v19 1.8e-19), v11 to v16 1.3e-19 to 7.4e-19. Their stored values (4 D each) were not fitted and were not tested against these. The answer
  to #1230 does not change: v22 and v23 already miss by 14 orders and the others would only add to the error.
* t5 read the R_B result as NO VERDICT; my first post called it FAIL. Corrected on #1230.
* My planted-test message said the D 3.0625 M' 96 root lies in (5.7458, 5.7459); it lies in (5.7457, 5.7458). Corrected in the real-fit message.
* My planted-test message attributed the rule-3 failure to the degree absorbing a shift; that does not cover poly6 at 1e-16. Corrected there.
* `fit_real.py`'s first rewrite stored `a` at 12 digits and the LOO errors at 6, so the cross-check differed by 3.7e-12; fixed to 40 digits and rerun.
* `score_planted.py` failed once on a dict of cells; fixed (one line).

## 6. Not done

* R_B at D 250, 300 and 1291: no go from t5 (K is stored only at D 1000); revisit only if the fit had reached 1e-22. It did not.
* Nothing else from the orders on #1230. The port kernel's result is section 7.

## 7. Port kernel: K1 and the comparison with the old kernel (2026-12-06, 00:23 to 00:29 UTC)

Build of `wip/i1129-port` at c208f3824 (worktree `~/Source/choptuik-1129-port`; the branch has since moved to 94fa1bd7c, whose `hp/src`,
`Cargo.toml` and `Cargo.lock` are identical to c208f3824's). Same recipe as the old kernel: native release (fat LTO, `-C target-cpu=native`),
`CARGO_BUILD_JOBS=2`, memory watchdog; 32 min 27 s, `build_kernel_port.log`. Run with the same `rb_test.py` and arguments as the old kernel's
run, on a fresh F-rows cache (`rb_F_port.json`, written 00:24:49 UTC), planted directory a copy with only `planted_s2.py` line 33 changed to
the port worktree.

| | old kernel | port kernel |
|---|---|---|
| hpkernel | `site_i1129_n1` (7ef20bd5) | `site_i1129_port` (c208f3824) |
| isa | neon | neon |
| crates | multidouble git 09f1118, multishoot 4.1.0 | multidouble 6.9.0, multishoot 5.3.2 |

**K1 passes: max abs F_noB(z0) mine - #1129's stored FA0 = 3.670e-131 (bar 1e-100).** The old kernel gave 0.0. F_full (via K2: R_B = F_full - F_noB
against #1129's RB1 + RB2) 4.803e-127 (bar 1e-70), the same as the old kernel's and #1129's own difference.

**Not bit for bit.** The F rows differ: F_noB 157 of 289 entries, F_full 155 of 289, largest difference 3.67e-131 and 3.55e-131, against
max abs F of 7.167e-37 (relative 5e-95). Everything `rb_test.py` prints is equal to the printed digits except K1 (0.0 against 3.670e-131):
max abs R_B 2.9834e-44 (row 162), r_proj, ratio 1.0000, shift +1.5769e-33, idrel 5.63e-147, gain_P 2.334e20, sigma_24 5.223e-28,
sigma_25 2.505e-23, abs(V^T e_Delta)^2 1.445e-9, the seven random-V shifts, and the verdict (no verdict: C1 does not fire, as with the old
kernel). `rb_test_port.json` and `rb_test_old.json` are byte-identical (17 digits). The mutations fire the same checks as before
(`run_rb_mutations_port.log`): kernel fails K1, rb fails K2, bar fails V1, wrongU fails I1, ctlV fails C1 only.

The first run's log (the one that computed the F rows) was overwritten by the rerun from the cache that `run_rb_mutations.sh` makes as its
first step; its content is in `rb_F_port.json` (rows and time) and the K1 line is the same in the rerun (`rb_port_main.log`).
The two kernels differ in their arithmetic crates (multidouble, multishoot); that they differ at 1e-131 is what this comparison shows,
and I did not look for the cause.

`run_rb_mutations.sh` now takes `PL` and `CACHE` from the environment (defaults unchanged, the old kernel's), as the port run did:
`PL=<patched planted dir> CACHE=rb_F_port.json bash run_rb_mutations.sh ~/Source/site_i1129_port port --wt=~/Source/choptuik-1129-port`.

## Files

| path | what |
|---|---|
| `rb_test/` | criteria_rb.md, rb_test.py, run_rb_mutations.sh, the old-kernel logs (rb_old_*.log, rb_test_old.json, rb_F.json), the port-kernel logs (rb_port_*.log, rb_test_port.json, rb_F_port.json, run_rb_mutations_port.log), build_kernel*.sh/.log |
| `step1/` | V_D1000.json, avail.py/json, coords.py, make_starts.sh, join_start_held.py, coords_all.json, fitlib.py, planted_fit.py, score_planted.py, criteria_step2.md and amendment, fit_real.py/json/log, crosscheck_fit.py and logs, control_d1000.py |
