# I1177-win2: the rerun's verdict, graded by the frozen rules (criteria_rerun.md at b3deeed0c, rerun_choice.md at 014ad9ade)

Written 2026-12-05 about 09:05 UTC. Points: D 259.903 and D 259.0, solved on win2 as the pilot did (form S, `ladder_new.sh`), `sv.py` at kfreeze 3 (blob c9cf9248, `--w 6 --iters 16`),
graded by `grade_1177.py` (constants as written before the run; its plumbing was tested on stand-in data before the jobs ended). Nothing was tuned.

## Verdict: B1 PASS, B2 PASS, B3 PASS, B4 PASS (NO FOLD), B5 as the pilot passed it (not regraded: no #603 row at these D)

## Output of `python3 grade_1177.py --raw .../rerun --planted-out planted_fold_1177_final_grid7_actualD.out`

```
B1 |Delta_direct - Delta_pred| <= E + err_sum
  D 259.903: Delta 1.68340625971271329799254881213, prediction 1.68340625971271329799274953049768: difference 2.007e-22, bar 7.717e-20 (E 7.09e-20 + err_sum 6.27e-21): ok
  D 259.0: Delta 1.6835426396891764172916222865, prediction 1.68354263968917641729182173135989: difference 1.994e-22, bar 8.035e-20 (E 7.75e-20 + err_sum 2.85e-21): ok
B2 final octo-double |F| <= 1e-48; k* rc 0; ks gate change <= 1e-64; err_xcheck_M <= err_sum
  D 259.903: |F| 1.69e-58, k* rc 0, ks gate change 6.68e-71, err_xcheck_M 6.00e-21 <= err_sum 6.27e-21: ok
  D 259.0: |F| 1.90e-58, k* rc 0, ks gate change 6.68e-71, err_xcheck_M 2.00e-21 <= err_sum 2.85e-21: ok
B3 at kfreeze 3: gain, sigma_1, sigma_2 within 25% of the laws; sigma_Delta within [0.5, 2] x the 250/263 interpolation; a carrying mode exists
  D 259.903: gain 1.2028e+09 (law 1.2005e+09, ratio 1.002), sigma_1 3.4816e-10 sigma_2 3.5328e-10 (law 3.4776e-10, ratios 1.001 1.016), sigma_Delta 1.6511e-06 (interpolation 1.1334e-06, ratio 1.457; 2 carrying modes, sigma_min,Delta 1.4763e-06), sv converged True: ok
  D 259.0: gain 1.2039e+09 (law 1.2060e+09, ratio 0.998), sigma_1 3.4611e-10 sigma_2 3.5155e-10 (law 3.4574e-10, ratios 1.001 1.017), sigma_Delta 1.0891e-06 (interpolation 1.1413e-06, ratio 0.954; 2 carrying modes, sigma_min,Delta 1.0510e-06), sv converged True: ok
B4 no fold: (b) fold_fit on sigma_min,Delta^2 and gain^-2 at every D, (c) R at the D below W within 0.01, (d) Newton at the D nearest below W
  fit sigma_min,Delta^2 on 7 D: D* 217.9578, |D* - W| 41.946, largest relative residual 5.12e-01
  fit gain^-2 on 7 D: D* 127.1888, |D* - W| 132.715, largest relative residual 7.54e-03
  R at D 259.8994: sigma_min,Delta 1.3928, 1/gain 1.0191 (relative to D 255.055)
  R at D 259.903: sigma_min,Delta 1.3900, 1/gain 1.0191 (relative to D 255.055)
  (a) the planted test on this grid: True; (d) Newton at D 259.903: ok
  B4: PASS (FOLD if any |D* - W| <= 2.0 or any R <= 0.1 or Newton fails; PASS needs every |D* - W| >= 5.0, every R >= 0.3 and (a))
B5 stays as the pilot passed it (no #603 row at the new D).
verdict: B1 PASS, B2 PASS, B3 PASS, B4 PASS
```

## Controls of the grader on the same data (each must flip its own criterion)

```
== mutate delta: verdict: B1 FAIL, B2 PASS, B3 PASS, B4 PASS
== mutate gain: verdict: B1 PASS, B2 PASS, B3 FAIL, B4 PASS
== mutate kstar: verdict: B1 PASS, B2 FAIL, B3 PASS, B4 PASS
== mutate sigma: verdict: B1 PASS, B2 PASS, B3 FAIL, B4 FOLD
```

## The sv rows at kfreeze 3 (this rerun's two, with the pilot's five)

| D | gain | sigma_1 | sigma_3 (share) | sigma_4 (share) |
|---|---|---|---|---|
| 250 | 1.24437e9 | 3.2961e-10 | 1.0879e-6 (0.841) | 2.0492e-6 (0.539) |
| 255.055 | 1.22580e9 | 3.3800e-10 | 1.0621e-6 (0.970) | 2.7190e-6 (0.238) |
| 258.068 | 1.20734e9 | 3.4479e-10 | 1.2960e-6 (0.740) | 2.3079e-6 (0.671) |
| **259.0** | 1.20389e9 | 3.4611e-10 | 1.0510e-6 (0.959) | 2.8775e-6 (0.281) |
| 259.8994 | 1.20282e9 | 3.4815e-10 | 1.4794e-6 (0.771) | 2.0664e-6 (0.635) |
| **259.903** | 1.20281e9 | 3.4816e-10 | 1.4763e-6 (0.769) | 2.0708e-6 (0.638) |
| 263 | 1.18176e9 | 3.5482e-10 | 1.0633e-6 (0.954) | 2.9856e-6 (0.296) |

Predictions read against these (rerun_choice.md section 2): at D 259.903, R = sigma_min,Delta(D)/sigma_min,Delta(255.055) = 1.390 (no-fold world 0.7 to 1.4; fold world 0.0055 to 0.0157);
at D 259.0, R = 0.990 (no fold 0.7 to 1.4; fold 0.30 to 0.60). 1/gain: 1.019 and 1.017 (no fold about 1.0; fold 0.008 and 0.43). Delta differs from the ladder's prediction by -2.0e-22 at both D (bars 7.7e-20 and 8.0e-20).

## What is and is not shown

The full form-S system's weakest Delta-carrying mode and Delta's gain are smooth through D 259.903, 3.0e-4 below the order-130 system's fold W = 259.9033: sigma_min,Delta changes by 0.2% from D 259.8994 to 259.903 and the gain by 3×10⁻⁶ (relative), where a square-root fold
at W would send them to 0.0055 to 0.016 of their values at 255.055. This is a statement about the system at these two new D and the five old ones, for the carrying modes of the 6 weakest, at kfreeze 3. It does not exclude a fold in the 0.0003 between 259.903 and W, nor a fold of
another structure that does not show in these modes. B5 was not regraded.

## Deviations from the plan in rerun_choice.md (all recorded)

1. The first launch (03:59 UTC) was seeded with the pilot's M 48 tail states, which `form_s_lastnode.py` (M = 32 only) cannot read: both guesses looped 2 h 52 min and were stopped (`rerun_failed_m48seeds/`). The run graded here is the relaunch of 06:51:58 UTC, seeded from the pilot's **M 32** final states (`rls13/release_ls_h13_D*.npz`, kfreeze 13) of D 255.055, 258.068, 259.8994 (`inputs_m32_blobs/blobs.txt`). The seed does not enter any criterion; the guess max |F| was 9.3e-14 and 1.7e-12.
2. The plan said seeds `release_ls_h23_*` (M 48); that sentence of rerun_choice.md stays as written.
3. The tools, HP (d40a9c62 + ks_gate 3b3bfc60), kernel (site_d100k), venv, threads (3 each), `sv.py` blob (c9cf9248, copied into the worktree's `hp/i1087/`) are as planned; `PYTHONPATH` separator is the one change (tools_diff.txt).
4. Every Newton stage stopped at its floor by the pilot's rule; none was restarted.
5. Times: guess+jump 14 s; M 32 release 8.2 and 11.0 min; M 32 h13 9.6 and 13.2 min; tail 62.1 and 64.5 min; k* 9.6 and 9.9 min; whole job 90.1 and 99.2 min; sv.py 24.1 and 25.8 min (predicted 12, 12, 70, 14, 128 and 40 min: `predicted_times.md`).
