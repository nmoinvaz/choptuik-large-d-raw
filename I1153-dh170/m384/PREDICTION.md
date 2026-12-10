# PREDICTION: D 3.021 at M 384 from the parabola through 3.022, 3.024, 3.026 (#1153, t5's order of 2026-12-09)

Written 2026-12-09 16:54 UTC, before the build of the kernel finished and before any solver call at M 384 on this machine.
Machine dh170 (i7-7700, 4 cores, 8 threads, AVX2). Recipe: dh610's m319 (raw I1153-dh610/m319, `march_rn.py`, branch wip/i1153-renode a449041d).

## Desk: the four converged M 384 states (no solve)

| D | file | converged (reason, \|F\|) | Delta | margin_min |
|---|---|---|---|---|
| 3.022 | I1153-dh610/rn384/rn384_D3.0220_M384.npz | tol, 1.78e-13 | 2.2271229475503147 | 5.544e-4 |
| 3.024 | I1153-macm3/rn/rn384_D3.0240_M384.npz | tol, 2.24e-14 | 2.2499424277730085 | 5.449e-4 |
| 3.026 | I1153-dh610/rn384/rn384_D3.0260_M384.npz | tol, 4.73e-15 | 2.2718554568967524 | 5.380e-4 |
| 3.028 | I1153-macm3/rn/rn384_D3.0280_M384.npz | tol, 1.08e-15 | 2.2929411616664632 | 5.481e-4 |

Share (meta compared field by field, `loo384.out`): M 384, 20 nodes (same list), kt 36, kc 100, ks 250, A 1.45e-3, kappa 5.5, valley, vector length 32257
(zh and zl). Differ per D, as the march designs them: h, hp, segs, design, Delta, the start hash. So the layout is shared and the chart (h) is designed again
at each D, as at M 320. The 3.028 state exists, so one leave-one-out target exists (3.022 from 3.024, 3.026, 3.028); a 3.020 target needs a 3.020 M 384 state,
which has not converged.

## Leave-one-out at M 384 (`loo384.py`, outputs `loo384.out`, `loo384.csv`; M 320 control `loo320.out`)

| target 3.022 from 3.024, 3.026, 3.028 | M 320 (dh610) | M 384 | M 384 / M 320 |
|---|---|---|---|
| copy, 2-norm of z_conv - z_pred | 221.25 | 242.36 | 1.095 |
| secant | 22.842 | 24.996 | 1.094 |
| parabola | 3.9476 | 4.2098 | 1.066 |
| parabola, max-abs and where | 2.149 at p1 harmonic 51 | 2.011 at p1 harmonic 1 | |
| parabola, dDelta | -7.912e-5 | -7.913e-5 | 1.000 |

The control: `--set 320` reproduces dh610's `loo_predictor.csv` 2-norms (check 1, 6 of 6 agree in the printed digits). The planted quadratic in D is predicted to 3.7e-15
(check 2). `--mutate=swap` (weights a and b exchanged) fires: 3 of 3 checks at M 320, 1 of 1 at M 384, exit 1. The M 384 states share the weights formula and the
Delta handling with dh610's script (copied), and share no data with the M 320 states.

The parabola's miss is 1.07x larger at M 384, and its dDelta is the same to 4 digits.

## Facts from the M 320 march at the same node geometry (raw I1153-dh610/march, m318, m319)

| D | nodes | P3 | start \|F\| | K3 = F / P3 | first \|dz\| | \|F\| after call 1 | cut |
|---|---|---|---|---|---|---|---|
| 3.022 | 3.024, 3.026, 3.028 | -4.8e-8 | 4.10e-2 | 8.5e5 | 3.11 | 2.2e-4 | 190 |
| 3.020 | 3.022, 3.024, 3.026 | -4.8e-8 | 5.88e-2 | 1.22e6 | 6.13 | 4.0e-4 | 147 |
| 3.018 | 3.020, 3.022, 3.024 | -4.8e-8 | 8.04e-2 | 1.68e6 | 13.8 | 2.5e-3 | 32 |
| 3.019 | 3.020, 3.022, 3.024 | -1.5e-8 | 2.39e-2 | 1.59e6 | 1.18 | 8.07e-5 | 296 |

3.021 from 3.022, 3.024, 3.026 has P3 = (-0.001)(-0.003)(-0.005) = -1.5e-8, the same as 3.019's, on nodes shifted up by 0.002.
dh610's 3.019 prediction of the first |dz| (13.8 x 0.31 = 4.5) was 3.8x too high (measured 1.18): |dz| falls faster than P3 (about |F|^1.8 between 3.019 and 3.020).
I use the measured |dz| against |F| of the six rows above instead: 0.59 at 1.0e-2, 0.99 at 2.1e-2, 1.18 at 2.4e-2, 2.22 at 3.6e-2, 3.11 at 4.1e-2, 6.13 at 5.9e-2.

## Predictions

Written before the first M 384 call here. A prediction is wrong if the measured value is outside its range.

| quantity | prediction | wrong if | basis |
|---|---|---|---|
| start \|F\| | 0.019 (0.011 to 0.035); K3 1.25e6 (--k3) | outside 0.011 to 0.035 | K3 1.22e6 at 3.020 on the same nodes x 0.95 (3.018 to 3.019) x 1.07 (the M 384 miss) x P3 |
| start steps (tilted) | 2000 (1950 to 2080) | outside | M 384 solves used 1991 (3.022), 2051 (3.024), 2084 (3.026) |
| first \|dz\| | 1.0 (0.5 to 2.5) | outside | \|dz\| against \|F\| (table above), 1.07 for M 384 |
| \|F\| after call 1 | 1.0e-4 (3e-5 to 1e-3), cut 190 (30 to 800) | cut below 10 (the stop rule fires) | cuts 296 (3.019), 190 (3.022), 147 (3.020), 32 (3.018) |
| call 1 cuts \|F\| by 10x or more | probability 0.8 | | macm3's M 384 solve at 3.020 (start \|F\| 0.056) gave no descent twice; this start is 3x lower |
| calls to \|F\| < 1e-12 | 3 (3 to 4) | 5 or more, or floor_cut before | 3.019 at M 320: 8.1e-5, 6.6e-7, 4.5e-13 |
| converged (reason tol) | probability 0.6 | | |
| converged Delta | 2.215345 (2.215343 to 2.215347) | outside | cubic through the M 320 values at 3.019, 3.020, 3.022, 3.024 gives 2.2153453 (the other cubic, 3.020 to 3.026, 2.2153444), plus dDelta(M 384 - M 320) -3.9e-8 (the ratios per 0.002 fall 1.98, 1.90, 1.83 from 3.022 up to 3.028; the next is about 2.05 and the half step is its square root) |
| dDelta(M 384 - M 320) at 3.021 | -3.9e-8 (-3.4e-8 to -4.6e-8), not measurable here: no M 320 solve at 3.021 | | as above |
| converged margin_min | 5.5e-4 (5.3 to 5.7e-4); stop below 2.8e-4 (--margin_min) | below 2.8e-4 | 5.38 to 5.54e-4 in the four states |
| wall per call, 8 threads, this machine | 9500 s (7000 to 13000) | outside | dh610 call at M 384 5225 s at 6 threads of its 20 (i7-12700, t_jac 5109 s); this machine has 4 slower cores: x1.8, a guess |
| peak memory | 2.5 GiB (1.8 to 4) | above 6 GiB | dh610's peak_rss 1862 MB at call 1 |

### What fits in the cap

| item | calls | at 9500 s per call |
|---|---|---|
| 3.021 to 1e-12 (feeder tolerance) | 3 | 7.9 h (+ the build of the start state, about 0.1 h) |
| 3.021 to 1e-28 and the replan (dh610's last-D recipe) | 5 | 13.2 h |
| 3.020 after 3.021 | 3 more | 7.9 h more |

So the cap of 10 h holds 3.021 at the feeder tolerance and not 3.020. I run `march_rn.py` with D 3.021 then 3.020, so 3.021 stops at 1e-12 (the feeder tolerance)
and 3.020 follows only if 3.021 converged; 3.020 would not finish inside the cap at this speed. I report after 3.021 and say then whether 3.020 started. The measured call time
replaces the 9500 s figure after the first call.

## Stop rules

1. Call 1 of a D does not cut \|F\| by 10x: stop and report (watcher on the jsonl, killed by pid).
2. The pilot's own rules (--start_max 0.4, at most 3 calls to \|F\| < 1e-3, each cutting by 2x, floor_cut) and march_rn's margin check.
3. The two build controls (--mutate sign, --mutate zero) must each exit 1 before the real build.
4. The cap: 10 h from the first solver call for steps 2 and 3 together.
5. i1231-lift must be inactive when a run starts. 8 threads, nice 10.

## Scored against the run (2026-12-10 03:57 UTC)

D 3.021 at M 384, call 1 of at most 12, started 17:21:41 UTC 9 Dec, ended 03:57:09 UTC 10 Dec: no step. The f64-Jacobian Newton step gave no decrease of
\|F\|; the retry with the dd4 Jacobian (M > 128: no exact dense Jacobian) gave none either; pilot reason `line search`, 0 steps, rc 1
(`m384_D3.0210_M384.log`, `run.out`). `m384_D3.0210_M384_fail.npz` has zh and zl bit-identical to the start state `m384s_D3.0210_M384.npz`
(checked with numpy), so there is no call-1 state. The 10x watcher (stop rule 1) did not run: it needs the second jsonl row.

| quantity | prediction | measured | scored |
|---|---|---|---|
| start \|F\| | 0.019 (0.011 to 0.035) | 1.6533e-2 | hit (K3 = 1.102e6 against the 1.25e6 used) |
| start steps (tilted) | 2000 (1950 to 2080) | 2260 (1991 in x on the true chart) | miss |
| first \|dz\| | 1.0 (0.5 to 2.5) | none: no step | not scored (no step) |
| \|F\| after call 1, cut | 1.0e-4 (3e-5 to 1e-3), cut 190 | \|F\| unchanged, cut 1 | miss: the cut is below 10 |
| call 1 cuts \|F\| by 10x or more (probability 0.8) | yes | no | miss |
| calls to \|F\| < 1e-12 | 3 (3 to 4) | not reached | miss |
| converged (reason tol), probability 0.6 | yes | no | miss |
| converged Delta | 2.215345 | none; the start's Delta is 2.215373295258 | not scored |
| converged margin_min | 5.5e-4 | start 5.562e-4 (no step taken) | not scored |
| wall per call, 8 threads | 9500 s (7000 to 13000) | 38184 s | miss: 4.0x the guess; dh610's call on 6 of 20 threads at M 384 took 5225 s |
| peak memory | 2.5 GiB (1.8 to 4) | 2970 MB as logged (peak_rss_mb) | hit |

Notes.
- The probability I gave for a 10x cut (0.8) was too high: macm3's 3.020 start (\|F\| 0.056) and this start (\|F\| 0.0165) both give no descent, so the start \|F\|
  is not what decides it. At M 320 the same recipe's calls cut 32x to 296x from \|F\| 0.024 to 0.080.
- The wall of one call is 10.6 h here, 7.3x dh610's 5225 s (its 6 threads of an i7-12700 against 8 threads of an i7-7700), and the call ended without a step.
- Not tested here: why the step does not decrease \|F\| (the dd4 retry gives the same, so the f64 Jacobian is not the cause alone).
