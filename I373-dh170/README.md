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
