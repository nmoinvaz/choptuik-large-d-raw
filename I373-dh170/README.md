# I373-dh170: RT Jacobian condition number in RT's weighted l1 norm (D 4, 10, 20)

Machine: dh170-fedora (Linux x86-64, Intel i7-7700, 4 cores and 8 threads, one process at nice 10).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/373
Code: `solver/rt/rt_cond_w1.py`, `rt_map_dump.py` and `rt_cond_w1_graph.py` on branch `wip/i373` of nmoinvaz/choptuik-large-d.
Inputs: states and profiles of #91, read only, from raw `I91-mac/`.

Every kappa_w here is a computed value of the finite collocation Jacobian at the stated state, grid and precision, from
a full inverse. It is not a bound and not RT's constant (RT preconditions J). The weights on mu and on the phase row are
conventions of this code. A "perturbation change" is the relative change of kappa_w under a 1.1e-16 relative entrywise
noise on J_c; it is not an enclosure.

## Files

| file | step | what |
|---|---|---|
| `f64.jsonl`, `f64.log` | 2 | f64 kappa_w at the D 4 and D 10 RT solutions; `control_noweights.*` is the `--mutate=noweights` control |
| `sens.jsonl`, `mapped.jsonl`, `step3.log`, `step3.sh` | 3 | weight sensitivity at the step 2 states; D 20.0437, D 10 and D 4 mapped or resampled cases |
| `diag/` | 3 | diagnosis of the failed D 20 control (`diag.sh`, `code_profile.sh`, their logs) |
| `mapped_states/`, `dumps.jsonl`, `ensemble.jsonl`, `step4.sh`, `step4.log` | 4 | stored mapped states under five BLAS settings, and kappa_w on each |
| `arb.jsonl`, `step5.sh`, `step5.log`, `step5_selftest.log` | 5 | arb kappa_w on four stored states, and the selftest with its `xcscale` control |
| `step6.sh`, `step6.log`, `step6.jsonl`, `step6_control.jsonl` | 6 | perturbation test of D 4 48x81, which step 3 ran with `--sens` only |
| `kappa_w.csv`, `kappa_w_ensemble.csv`, `kappa_w_arb.csv`, `kappa_w.svg`, `graph.log` | all | tables and graph from `rt_cond_w1_graph.py` (commit 0fbf5cdd or later) |

## Step 2: f64, RT solutions of #91 (commit 63993f66)

| D | state, grid | L | kappa_w | kappa_1 | kappa_2 | perturbation change of kappa_w |
|---|---|---|---|---|---|---|
| 4 | `res4_D4.0000_48x61`, 48x61 | 10417 | 6.603e4 | 1.041e7 | 3.263e6 | -9.1e-13 |
| 10 | `cont10_D10.0000_32x61`, 32x61 | 6945 | 4.728e8 | 1.176e15 | 3.254e14 | 6.3e-8 |
| 10 | `cont10_D10.0000_48x81`, 48x81 | 13777 | 6.229e8 | 2.943e16 | 5.462e15 | -7.8e-7 |

## Step 3: weight sensitivity and mapped states, f64 (run at commit 63993f66; table by a8ec14a9)

The sensitivity columns are kappa_w with that weight scaled, divided by kappa_w.

| D | state, grid | L | RT residual F | kappa_w | kappa_2 | mu x0.1 | mu x10 | phase x0.1 | phase x10 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | RT solution, 48x61 | 10417 | 2.7e-14 | 6.603e4 | 3.263e6 | 6.50 | 1.03 | 1.19 | 1.00 |
| 4 | RT solution, 48x81 | 13777 | 4.1e-14 | 8.026e4 | 9.280e6 | 5.35 | 1.03 | 1.19 | 1.00 |
| 4 | 48x61 resampled to 32x61 | 6945 | 1.3e-8 | 5.860e4 | 3.261e6 | 7.32 | 1.03 | 1.19 | 1.00 |
| 10 | RT solution, 32x61 | 6945 | 2.5e-12 | 4.728e8 | 3.254e14 | 0.99 | 1.17 | 1.00 | 1.00 |
| 10 | RT solution, 48x81 | 13777 | 1.0e-10 | 6.229e8 | 5.462e15 | 0.99 | 1.17 | 1.00 | 1.00 |
| 10 | profile mapped, 24x21 | 1849 | 2.4e-6 | 6.873e7 | 5.982e9 | 1.56 | 1.00 | 1.00 | 1.00 |
| 20.0437 | profile mapped, 24x21 | 1849 | 8.7e-8 | 1.300e11 | 2.063e13 | 0.90 | 1.98 | 1.00 | 1.00 |
| 20.0437 | profile mapped, 32x41 | 4705 | 5.3e-8 | 9.485e11 | 4.278e15 | 0.97 | 1.31 | 1.00 | 1.00 |
| 20.0437 | profile mapped, 32x61 | 6945 | 5.3e-8 | 9.909e10 | 2.297e15 | 1.00 | 1.03 | 1.00 | 1.00 |

The perturbation change of kappa_w is at most 6.4e-5 in every row (D 20.0437 32x61), so f64 resolves kappa_w in all of
them. The D 20.0437 and D 10 mapped rows are for the state the map made on this build with 2 BLAS threads. They are not
RT solutions: Newton from the mapped state does not converge in #91's `solve_mapped2.jsonl`.

### The D 20 control failed

Criterion 3 of step 3 asked for kappa_2 within 1% of #91's arb values on the same mapped profile. D 10 24x21 passes
(5.982e9 against 5.983e9). D 20.0437 24x21 fails: 2.063e13 against 2.956e13 (-30%). sigma_max agrees to 1e-12, sigma_min
does not (1.850e-11 against 1.291e-11), and the mapped state's residual F differs (8.7e-8 against 3.8e-7).

Diagnosis (`diag/`, run after the failure, so not covered by criteria posted before it):

- The profile of #91 equals a fresh dump from the hp state to 1.1e-16 (`code_profile.log`).
- The mapped state's F is bit-identical at every commit of `solver/rt` from 7713351a to HEAD (`code_profile.log`).
- The map (`gg_to_rt.GGMap`) solves a 2112 x 2080 least-squares system and an LU system. The least-squares matrix has
  singular values from 8.2e-5 to 4.5e3 (condition 5e7), which is consistent with rounding reaching the mapped state at
  about 1e-8. That the two systems are the carrier was not isolated.
- The same code and profile under other BLAS thread counts and kernels (`noise.log`):

| BLAS setting | max abs change of z | F | sigma_min | kappa_2 |
|---|---|---|---|---|
| 2 threads (step 3) | 0 | 8.70e-8 | 1.85e-11 | 2.06e13 |
| 1 thread | 2.0e-8 | 3.27e-8 | 1.30e-11 | 2.93e13 |
| 4 threads | 4.1e-8 | 1.24e-7 | 3.46e-12 | 1.10e14 |
| 2 threads, Sandybridge kernels | 5.2e-8 | 1.56e-7 | 3.26e-13 | 1.17e15 |
| 2 threads, Nehalem kernels | 3.6e-8 | 7.77e-8 | 7.36e-12 | 5.18e13 |

At D 10 the same five settings move z by 1.3e-8 to 2.1e-8 and kappa_2 by 0.08% (5.9805e9 to 5.9853e9). At D 20.0437
sigma_min is 1e-11 to 1e-13, so the near-null direction of J moves with the noise. #91's 2.956e13 is for one such state.
A 1% match to it is out of reach of another build. The control is reported as failed, not loosened.

## Step 4: the mapped state as an ensemble

Written before the run, and posted on the issue.

Runs (`step4.sh`): the D 20.0437 profile at 24x21, 32x41 and 32x61 and the D 10 profile at 24x21, each mapped under five
BLAS settings v1 to v5 (threads, kernel: v1 2 default, v2 1 default, v3 4 default, v4 2 Sandybridge, v5 2 Nehalem). Each
state is stored in `mapped_states/`, then f64 kappa_w with `--perturb=1.1e-16` is computed on each stored state.

Pass criteria:

1. Determinism control: a second v1 dump at D 20.0437 24x21 equals the first bit for bit (max abs dz = 0). Control that
   must fail: v2 differs from v1 by more than 1e-10.
2. Step 3 reproduction: kappa_w of the stored v1 state equals step 3's within 1e-6 at each D 20.0437 grid (1.3003e11,
   9.4846e11, 9.9094e10) and at D 10 24x21 (6.8725e7).
3. Noise reaches kappa_2: at D 20.0437 24x21, kappa_2 over v1 to v5 has max/min above 10, and at D 10 24x21 below 1.01
   (the diagnosis above, repeated on stored states).
4. kappa_w is fixed by the state to platform noise only if max/min of kappa_w over v1 to v5 is below 2. Otherwise the
   D 20.0437 value at that grid is a spread, and the closing comment gives its min and max.
5. The rise of kappa_w from 24x21 to 32x41 and its fall at 32x61 (factors 7.3 and 9.6 in step 3) is a grid effect only
   if the min over v1 to v5 at 32x41 stays above the max at 24x21 and above the max at 32x61. Otherwise it is noise.
6. Resolved in f64: the perturbation change of kappa_w is below 1% on every stored state.

Each number is a computed value of the matrix at a stored state. The spread over v1 to v5 is a spread over five
platform realizations of one map. It is not a bound, and it is not a confidence interval.

### Step 4 result (unit `i373-s4`, 09:38:22 to 09:46:14 UTC on 2026-12-03, 25 runs all exit 0, code e42cc051)

| criterion | verdict | numbers |
|---|---|---|
| 1 determinism control | pass | repeat of v1: max abs dz 0; v2 differs by 2.04e-8 |
| 2 reproduces step 3 | pass | kappa_w of stored v1 equals step 3's at all four cases (relative difference 0) |
| 3 noise reaches kappa_2 | pass | D 20.0437 24x21: max/min 56.9; D 10 24x21: 1.0008 |
| 4 kappa_w fixed by the state | **fail at D 20.0437** | max/min over v1 to v5: 57.2 (24x21), 11.7 (32x41), 3.46 (32x61); D 10 24x21: 1.0008 |
| 5 rise and fall is a grid effect | **fail** | 32x41 min 8.10e10 is below the 24x21 max 7.43e12 and the 32x61 max 2.71e11 |
| 6 resolved in f64 | pass | largest perturbation change 3.5e-4 (D 20.0437 32x61 v2) |

Each state, in f64 (`ensemble.jsonl`; BLAS settings in `dumps.jsonl`; also `kappa_w_ensemble.csv`):

| case | setting | RT residual F | sigma_min | kappa_w | kappa_2 |
|---|---|---|---|---|---|
| D 20.0437 24x21 | v1 2 threads | 8.70e-8 | 1.85e-11 | 1.3003e11 | 2.063e13 |
| | v2 1 thread | 3.27e-8 | 1.30e-11 | 1.8954e11 | 2.934e13 |
| | v3 4 threads | 1.24e-7 | 3.46e-12 | 7.0391e11 | 1.102e14 |
| | v4 2 threads Sandybridge | 1.56e-7 | 3.25e-13 | 7.4339e12 | 1.173e15 |
| | v5 2 threads Nehalem | 7.77e-8 | 7.36e-12 | 3.3232e11 | 5.183e13 |
| D 20.0437 32x41 | v1 | 5.33e-8 | 1.74e-13 | 9.4846e11 | 4.278e15 |
| | v2 | 3.77e-8 | 9.33e-13 | 1.1415e11 | 7.968e14 |
| | v3 | 8.32e-8 | 3.51e-13 | 1.3084e11 | 2.118e15 |
| | v4 | 1.22e-7 | 6.05e-13 | 8.1022e10 | 1.229e15 |
| | v5 | 5.00e-8 | 7.02e-13 | 1.2399e11 | 1.059e15 |
| D 20.0437 32x61 | v1 | 5.33e-8 | 4.81e-13 | 9.9094e10 | 2.297e15 |
| | v2 | 3.77e-8 | 2.78e-13 | 2.7070e11 | 3.972e15 |
| | v3 | 8.32e-8 | 2.79e-13 | 2.2829e11 | 3.957e15 |
| | v4 | 1.22e-7 | 3.19e-13 | 7.8139e10 | 3.468e15 |
| | v5 | 5.00e-8 | 3.39e-13 | 1.5351e11 | 3.259e15 |
| D 10 24x21 | v1 to v5 | 2.42e-6 to 2.44e-6 | 1.31e-8 to 1.32e-8 | 6.871e7 to 6.876e7 | 5.980e9 to 5.985e9 |

Over the 15 D 20.0437 states kappa_w lies between 7.8e10 and 7.4e12 with no grid trend. The mapped states are not RT
solutions (F 3e-8 to 2e-7), sigma_min of J is 3e-13 to 2e-11, and the near-null direction moves with the 1e-8 noise in
the map. The spread is over five platform realizations of one map. It is not a bound and not an interval.

## Step 5: arb cross-check on stored states

Written before the run, and posted on the issue (comment 7374274363).

Runs (`step5.sh`, unit `i373-s5`): `rt_cond_w1.py arb.jsonl --state mapped_states/X.npz --arb 256 --arb2 384` at A
`D10_24x21_v1`, B `D20_24x21_v1`, C `D20_24x21_v4`; then D `D20_32x41_v1` with `--arb 128` only if A to C are resolved.
The arb Jacobian is the central differences of the arb residual at the f64 state.

Pass criteria:

1. Guard with control: `--selftest` exits 0 and `--selftest --mutate=xcscale` exits 1 (`step5_selftest.log`).
2. Resolved in arb: delta = |I - JX|_w below 1e-6 in every run, and at A to C kappa_w at 256 and 384 bits agree within
   1e-6.
3. f64 against arb on the same stored state: kappa_w differs by less than 1e-3 at A, B, C and D (f64: 6.8725e7, 1.3003e11,
   7.4339e12, 9.4846e11). Control that must fail: B's arb value against v4's f64 value differs by far more than 1e-3.

Each arb kappa_w is computed from the arb J and its inverse at the stated bits, with the norm sums read at f64
midpoints. delta bounds the relative error of |J^-1|_w by delta/(1 - delta) for that stored J. It says nothing about an
RT solution at D 20.

### Step 5 result (unit `i373-s5`, 09:49:10 to 11:12:14 UTC on 2026-12-03, 4 arb runs and 2 selftests, all exit 0 except the `xcscale` control, which exits 1 as required; `rt_cond_w1.py` at 63993f66)

| criterion | verdict | numbers |
|---|---|---|
| 1 guard with control | pass | `--selftest` exit 0; `--selftest --mutate=xcscale` exit 1 (both arb-path checks fail, rel 0.42 and 0.45) |
| 2 resolved in arb | pass | delta at most 5.7e-21 (D at 128 bits); 3.5e-62 or below at A to C; kappa_w at 256 and 384 bits agree exactly at f64 resolution |
| 3 f64 against arb below 1e-3 | pass | A -8.7e-10, B -4.7e-6, C -2.4e-4, D +4.2e-4 |
| 3 control that must fail | pass | B's arb value against v4's f64 value: -0.983 |

| case | bits | kappa_w arb | kappa_w f64 | arb / f64 - 1 | delta | error bound on kappa_w | seconds |
|---|---|---|---|---|---|---|---|
| A `D10_24x21_v1` | 256, 384 | 6.87254e7 | 6.87254e7 | -8.7e-10 | 1.6e-66 | 1.1e-58 | 487 |
| B `D20_24x21_v1` | 256, 384 | 1.30030e11 | 1.30030e11 | -4.7e-6 | 4.8e-64 | 6.3e-53 | 551 |
| C `D20_24x21_v4` | 256, 384 | 7.43213e12 | 7.43390e12 | -2.4e-4 | 3.5e-62 | 2.6e-49 | 809 |
| D `D20_32x41_v1` | 128 | 9.48860e11 | 9.48464e11 | +4.2e-4 | 5.7e-21 | 5.4e-9 | 3131 |

The differences between f64 and arb are in |J^-1|_w: |J|_w agrees to 1e-15 in all four (`arb.jsonl`, `ensemble.jsonl`).
Both cases' f64 differences are larger than the perturbation change of step 4 (C: 2.4e-4 against 1.7e-5; D: 4.2e-4
against 1.9e-6), so the 1.1e-16 entrywise perturbation test understates the f64 error of the inverse by a factor of
14 to 220 here. All four stay inside the 1e-3 bar.

The arb values confirm that the spread of step 4 is real: kappa_w of the stored state B (1.3003e11) and of the stored
state C (7.4321e12) are values of the matrix, 57 times apart, for two realizations of one map.

## Step 6: perturbation test of D 4 48x81 (unit `i373-s6`, 11:18:50 to 11:30:35 UTC on 2026-12-03, both runs exit 0)

Correction of step 3: its post said "resolved in f64, 9 of 9". It is 8 of 9, since `cont10_D4.0000_48x81` ran with
`--sens` only (`sens.jsonl` has no perturbation). Step 6 runs it. Criteria posted before the run (comment 7376518151).

| criterion | verdict | numbers |
|---|---|---|
| 1 repeat equals `sens.jsonl` within 1e-6 | pass | kappa_w 80255.60461387855 in both, bit-identical |
| 2 perturbation change at 1.1e-16 below 1% | pass | 3.9e-11 |
| 3 control: at 1e-4 the change exceeds 1e-6 and 1000 times the 1.1e-16 change | pass | 6.3e-4, 1.6e7 times |

kappa_w 8.0256e4, |J|_w 173.01, |J^-1|_w 463.89 (the same |J^-1|_w as 48x61 at D 4).

## Reading, and what each number is

| D | state | grid | kappa_w | kind |
|---|---|---|---|---|
| 4 | RT solution (#91) | 48x61, 48x81 | 6.603e4, 8.026e4 | computed, f64, resolved (perturbation change -9.1e-13 and, from step 6, 3.9e-11) |
| 10 | RT solution (#91) | 32x61, 48x81 | 4.728e8, 6.229e8 | computed, f64, resolved (6e-8, 8e-7) |
| 10 | hp profile mapped | 24x21 | 6.8725e7 (6.871e7 to 6.876e7 over five BLAS settings) | computed, arb 256 and 384 bits, delta 1.6e-66 |
| 20.0437 | hp profile mapped, not an RT solution | 24x21, 32x41, 32x61 | 7.8e10 to 7.4e12 over 15 states | computed, f64; arb at 4 states (differences at most 4.2e-4); a spread over BLAS realizations of the map, not a bound |

No kappa_w here is a bound. kappa_w is that of the unpreconditioned collocation Jacobian in RT's weighted l1 norm. It
is not RT's constant. The weights on mu and on the phase row are conventions of this code (mu x0.1 multiplies kappa_w
by 5.3 to 7.3 at D 4; every other variant is within 2).

## Commands (from the checkout, `wip/i373`, python from `choptuik-large-d/.venv`)

- Step 2 and 3: `step3.sh` (the step 2 states are its first three runs); f64 runs are
  `rt_cond_w1.py OUT.jsonl STATE.npz... --perturb=1.1e-16 [--sens]`, mapped cases `--profile PROF.npz --grid=NtxN`.
- Step 4: `step4.sh`. Step 5: `step5.sh`. Step 6: `step6.sh`; its selftests are `rt_cond_w1.py --selftest [--mutate=xcscale]`.
- Tables and graph: `python3 solver/rt/rt_cond_w1_graph.py <this folder>` (prints the tables of `graph.log`).
