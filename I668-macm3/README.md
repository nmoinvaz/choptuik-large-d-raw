# I668-macm3: #668, the frozen E6 estimator's 35-plant run as CSVs, its step 1 controls, and (step 2) the oracle noise floor

Machine: macm3 (MacBook Air M3, hc name macbook-air-m3), one process at nice 10, t5n's session. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/668

Source: `I668-rpi5/plants.json` (the 35-plant run of 2026-11-18, E6 as frozen at 43481472), read by
`solver/inner_amp/e6_plants_csv.py` on `wip/i668` (choptuik-large-d). No plant was rerun and nothing was estimated.

- `e6_plants.csv`: one row per plant (35): kind, node wf, far-end modulus R, far end P1, estimate, error, spread, noise on the
  two draw sets (547000+i, 668000+i), members counted of 17, and the C1, C3 and C3' verdicts recomputed with the frozen bars
  (0.02, 0.01, 0.01). The script exits 1 if its failure lists differ from the verdict stored in `plants.json`; its control
  `--mutate=c1bar` (C1 bar 0.03) exits 1.
- `e6_members.csv`: one row per plant and member (595): degrees, lp, equations in surplus nu, chi2, chi2/nu, whether the gate
  counted it, its zero and that zero's distance from P1.
- `selftest_E6_rebased_f290ba96.log`: `pade_farend_w.py selftest` after `wip/i668` was rebased onto main b5526afd (f290ba96):
  PASS, S1-S4 and the B-regression, each mutation firing.
- `e6_plants.svg`: E6's error and noise against the far end's modulus R, one marker per plant, from `e6_plants.csv`
  (`solver/inner_amp/plot_e6_plants.py`).

## Step 1: the frozen E6 controls (2026-12-03, `step1/`)

Code: `solver/inner_amp/pade_farend_w.py` (frozen) and `e6_scale_check.py`, `step1_csv.py` on `wip/i668` (choptuik-large-d,
7c161724). Driver: `step1/run_step1.sh` (two chains at nice 10). Exit codes: `step1/exit_codes.txt` (1 = the mutation fired).

- `step1_controls.csv`: one row per control: rule, what fired, verdict. `step1_real_members.csv`: the gate's 17 members on each
  of the four real (series, node) points (68 rows): degrees, lp, nu, chi2, chi2/nu, counted.
- `plants_mutate_{unweighted,err_reversed,noise1000,err_flat}.json`, `real.json`, `real_mutate_{scale1.03,sigma7}.json`,
  `e6_scale_check*.csv`, `logs/`: the runs' raw output.
- `real --mutate=scale1.03` and `--mutate=sigma7` crashed at their comparison (`complex(*None)`) because the unmutated real
  series has no estimate; their JSON was written first. `e6_scale_check.py` runs the same transform on the development plants.

## Step 2: the oracle's noise floor (2026-12-03, `oracle/`)

Code: `solver/inner_amp/pade_far_floor.py` and `plot_oracle.py` on `wip/i668` (choptuik-large-d, f3d723a7). Driver:
`oracle/run_step2.sh` (plain controls, then the floor run, then the five control mutations; exit codes in `oracle/exit_codes.txt`,
1 = the mutation fired). `oracle/run_controls.sh` ran the first controls only.

- `oracle_floor.csv`: one row per plant (D1 and the five judged): the plant's end R, M, the oracle's noise (largest shift of the
  fitted end over the 10 draws 547000+i and over 668000+i), the rms shift, the Gauss-Newton standard deviation.
  `oracle_floor.json`, `oracle_draws.csv`: every draw's fitted R, shift, iterations, chi2.
- `controls.csv` (`.json`): the controls (v), (i), (iv), (ii), (iii) on the final code, all passing. `controls_mutate_*.csv`: each
  control's mutation, every one firing. `oracle_vs_e6.svg`: the oracle's noise against E6's on the six plants.
- `controls_run1_plain_GN.*`, `logs/controls_run1_plain_GN.log`: the first controls run (e5eba523, plain damped
  Gauss-Newton): (i) failed on D1 and D2 (no descent from R + 0.05: the weighted problem is curved on a scale of 1e-7 of the Newton
  step); the other controls passed. The error-floor continuation of 37ee2031 fixed it; the rerun is `controls.csv`.

## Pulls (2026-12-03, `pulls/`)

Code: `solver/inner_amp/pulls.py`, `plot_pulls.py` on `wip/i668` (choptuik-large-d, 999ef9c9; the reading and the control are in
`pulls.py`'s docstring, committed at aff7e6c4 before any run). The gate's residuals of the three best E6 members at each of the
four real points, as pulls |residual| / error of equation n against k = n + 2, and the same on D1 with its measured-error noise.

- `pulls.csv` (series, rank, members' degrees, lp, k, pull), `pulls_members.csv` (chi2, nu, share of chi2 at k >= 21, peak k),
  `pulls_control.csv` (D1's rms pull per k over the 10 draws 547000+i), `pulls_vs_k.svg`. `*_mutate_err_x0.1.*`: the weights at
  0.1 x the measured errors (every pull x10.0). `pulls.log`, `pulls_mutate_err_x0.1.log`: stdout.

## Sigma pairs (2026-12-03, `pairs/`)

Code: `solver/inner_amp/sigma_pairs.py` on `wip/i668` (choptuik-large-d, 294f7d74; the reading and the control are in its docstring,
committed at 9024c382 before any ratio was computed). A desk check on the stored `solver/inner_amp/scan*/sigF_*.json` files, nothing
recomputed: |sigma_k(scan45J1250) - sigma_k(partner)| / err_k for k = 13..22, the reference's quoted error (the one E6's weights use)
and the partner's own.

- `sigma_pairs.csv` (one row per node, partner, k: delta, both errors, both ratios), `sigma_pairs_table.csv` (one row per node and
  partner: ratios k13..k22, max over 17..20, the files' commits in choptuik-large-d). `sigma_pairs.log`, `sigma_pairs_mutate_shift19.log`
  (the control, which must pass), `sigma_pairs_mutate_wrongk.log` (must fire).
- The K49 J1250 and K49 J1500 files were made on dh610 and win2 (I1003-dh610, I1003-win2 READMEs); K43 J1500 on the Mac and win2
  (T94-mac, T94-win2, I390-mac).
