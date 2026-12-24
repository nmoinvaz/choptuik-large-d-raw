# I1326-mm5: the third and fourth echoing solutions, at D = infinity and at finite D

Machine: mm5 (Mac, M5 Pro), from 2026-12-22.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `zeros7/`: the third and fourth zeros of the selection rule at M = 7 and the finished count at M = 3
  (`solver/inner_stokes/third_zero.py`, notes/HARMONY.md "A third zero?"). `z1/` and `z2/` hold the tunes and solves of the
  two zeros, `final/full/` the count's grids and points, `final/strip1/` the first strip, `REPORT.md` every command.
  The record paths inside the files are those of the machine.
- `third/`: the solves at finite D, added by their own run.

## third/: the solves at D 1291 and the walk down

Code: branch wip/i1326-third-solve (from wip/i1326-third-seed, `hp/second_seed.py inputs --zero=`).

`third/` holds the runs. `inputs/`: the M = 7 slope records at each zero and the D = infinity data made from them.
`seeds/`: form-S starts at D 1291. `layout/`: the stored M = 32 state at D 1291 that gives the nodes (I1326-win2
known_D1291/jump). `second.sh`, `verdict.py`, `variant_state.py`: copies of I1326-win2's.

## Bars, written 2026-12-23 09:04 UTC, before any solve

- Slopes: at each zero the runs at radius 0.10 and 0.12 give the same Delta_1 to 1e-6.
- Control (`second_D1291/`: the second solution through the same route): Delta = 1.509092157644954039179862846
  within 1e-20, full residual (kfreeze 13) at most 1e-48, and the held Delta misses that bar.
- Z1, Z2 (`z1_D1291/`, `z2_D1291/`), counted only if the control passes: full residual at most 1e-48 after harmonic 13,
  Delta inside the forecast sent to t5 before the solve, A = sqrt(D - 2) |first harmonic of p1| within 1% of its own
  zero's and more than 5% from every other solution's A, and the held Delta more than 1e-20 from the final one.

### third/ slopes (2026-12-23)

- `zfull/`: full Newton steps of Z1 and Z2 at R 0.10 and 0.09 from the zeros7 records. The two radii end on the same p to 7e-34.
- `slopes/tuned_*`: the slope at those points, the one in use. Delta_1 at R 0.09 and 0.10 agree to 1.4e-13, g_max <= 3.2e-40.
- `slopes/slope7_z*`: the first try at the point plus its full step. g_max 1e-23 or worse and the radii disagree. Not for use.
  Their R 0.10/0.12 pair replaces the bar above, which now reads R 0.10 and 0.09 after full Newton steps.
- `slopes/slope7_second_*`: the control. R 0.10 gives the stored 17.0459474869818438, R 0.12 is off by 6.7e-11.
- `forecast_delta.json` (run/forecast_delta.py), `forecast.md`: written before any form-S solve.

### third/ solves at D 1291 (2026-12-23)

- `second_D1291/`: the control passed. Delta 1.509092157644954039179862846137788744503, the stored value less 1.4e-28,
  full residual 3.1e-59, held Delta off by 7.9e-8.
- `z1_D1291/`: the held solve converged with `form_s.py jump --own 1` (branch wip/i1326-own-step, 0014a4668).
  `z1_D1291_try1/` and `try2/` are the two runs without it. `rls13_try1/`: harmonic 13 with the default inner step cap
  of 6, which the inner solves hit. `rls13/` ran with `--it_in 20` (`h13_own.sh`) and was stopped: `release_ls` at
  0014a466 did not pass `--own` to its inner solves with `--res od` (fixed at 1d21d341), and they did not converge.
  Z1 at D 1291 is the state after harmonic 11 (`rls/`): Delta 1.40248627, harmonic 13 not released (its first step would
  move Delta by 1e-9), full residual 9.9e-40 (`state_res.py`, `state_res.txt`).
  Correction: `rls/` ran under `--ddelta 1`, so harmonics 9 and 11 count as released with their last steps not taken
  (9.4e-12 and 3.2e-9, dDelta -5.3e-13 and -5.2e-11). 1.40248627 is unchanged at its quoted digits.
- `walk_z1/`: Z1 walked down from that state (`walk_own.sh`, commit ab3f0071f).
  Z1 at D 896: Delta 1.41004791, harmonic 13 not released (first step 3.97e-8, above the walk's limit of 1e-8).
  Harmonic 11 was not released at `--tol 1e-30` (`D896/rls/`): the Delta-floor rule fired on a step of 2.15e-7 that was
  still large, because a target |F| of 1.8e-37 counted as small. `D896_h11tol/` released it at `--tol 1e-44`, used for
  every release since. `D1057.8/` is the retry that was stopped by hand. Rows (`h_table.py D896/rls D896_h11tol`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 2 | 1.4100479410028516094 | 1.5e-42 | 3.54e-22 (not taken) | -2.8e-23 | yes |
| 7 | 2 | 1.4100479070198996688 | 2.8e-49 | 2.29e-24 (not taken) | -6.3e-26 | yes |
| 9 | 1 | 1.4100479059447920425 | 5.3e-32 | 1.53e-14 (not taken) | -5.6e-16 | yes |
| 11 | 4 | 1.4100479088551319324 | 8.9e-48 | 1.70e-20 (not taken) | -1.8e-22 | yes |

  Z1 at D 747: Delta 1.41497267, harmonic 13 not released (first step 6.03e-8). Rows (`h_table.py D747/rls`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 3 | 1.4149726965413692045 | 4.2e-47 | 3.92e-46 (not taken) | +1.7e-45 | yes |
| 7 | 2 | 1.4149726731740439427 | 6.7e-50 | 1.76e-24 (not taken) | +4.3e-26 | yes |
| 9 | 1 | 1.4149726737386432823 | 2.0e-45 | 5.85e-15 (not taken) | +2.5e-16 | yes |
| 11 | 1 | 1.4149726728183713059 | 2.3e-50 | 7.03e-15 (not taken) | -1.9e-17 | yes |

  1/n test on D 1291, 896, 747 (branch wip/i1326-third-solve, `hp/third_solution_fit.py`; quadratic in 1/(D-2), bar
  written before the fit = 3 x the second solution's miss): Z1 gives Delta_inf 1.385301 against 1.386560 (miss 1.26e-3)
  and A 4.365172 against 4.359122 (miss 6.05e-3). Both are over the "undecided" limits (1e-3, 3e-3), so by the rule
  written beforehand: another solution. The targets are M = 7 truncated values and the bar, taken from the second
  solution's converged limit, holds no truncation error. In w/w_inf the fit is 1.186668, which is the M = 7 value moved
  back by 0.11 of the M 5 to 7 shift. A moves by 2.3 of its shift. The Z1 zero at M = 9 would decide; it has not been run.

  Z1 at D 519: Delta 1.42796519, harmonic 13 not released (first step 1.46e-7). Cubic on D 1291, 896, 747, 519:
  Delta_inf 1.385299 (quadratic 1.385301), A 4.365166 (4.365172). Rows (`h_table.py D519/rls`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 2 | 1.4279651815433151745 | 3.9e-48 | 9.65e-27 (not taken) | +1.2e-27 | yes |
| 7 | 2 | 1.4279651806183564160 | 5.3e-56 | 3.96e-30 (not taken) | +8.9e-32 | yes |
| 9 | 1 | 1.4279651808922581822 | 9.2e-47 | 5.78e-16 (not taken) | +1.7e-17 | yes |
| 11 | 1 | 1.4279651853111962547 | 4.2e-47 | 1.77e-13 (not taken) | -7.1e-16 | yes |

  Z1 at D 425.1: Delta 1.43735300, harmonic 13 not released (first step 2.42e-7). The walk added this point when D 360
  did not release harmonic 9 (stopped at a 2x cut of the target after a first h9 step of 7.63e-8; at D 425.1 that step
  is 1.45e-8). `disc_z1/`: held solves of released states that take no step, for the kc+20, ks+200 and halved-step
  lines; `D519_ks160` is their control (ks+200 2.8e-17 against 9.7e-63 at ks 796). Rows (`h_table.py D425.1/rls`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 2 | 1.4373530077156999704 | 5.6e-57 | 1.40e-35 (not taken) | +1.9e-36 | yes |
| 7 | 2 | 1.4373530078091475979 | 2.1e-59 | 1.72e-33 (not taken) | -8.5e-35 | yes |
| 9 | 1 | 1.4373530075323513725 | 8.4e-47 | 3.35e-16 (not taken) | +6.6e-18 | yes |
| 11 | 1 | 1.4373530033223697523 | 1.0e-45 | 1.65e-13 (not taken) | -8.5e-16 | yes |

  Z1 at D 360: Delta 1.44672438, solved on the retry from D 425.1 (first h9 step 9.97e-11, against 7.63e-8 in
  `D360_first/`, where h9 was not released: the guess held harmonics 9 to 13 too far off). Rows (`h_table.py D360/rls`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 2 | 1.4467243792381370370 | 6.2e-57 | 1.12e-35 (not taken) | -2.9e-37 | yes |
| 7 | 1 | 1.4467243792450589410 | 8.3e-45 | 4.28e-19 (not taken) | -1.4e-20 | yes |
| 9 | 1 | 1.4467243792421259515 | 3.4e-46 | 2.88e-20 (not taken) | -4.0e-22 | yes |
| 11 | 1 | 1.4467243792436912355 | 6.1e-46 | 2.90e-20 (not taken) | -5.8e-23 | yes |

  `disc_z1/`: at D 1291, 896, 747 and 519, kc+20, ks+200 and halved steps change max|dF| by at most 7e-63. The top theta
  harmonic (M = 32) is 4e-15 to 4e-14 relative.
  At D 425.1, 360 and 300 the ks+200 change is 7.9e-58 (ks 655), 8.8e-50 (557) and 2.2e-42 (467). At D 300, mob 1 gives
  5.9e-43 at ks 200 and 4.4e-50 at ks 300 (`D300_mob1_ks*`), with the same Delta to 40 digits.

  Harmonic 13 is held in every third row. A row's error is that harmonic's first-order step, not a bound: the change of
  Delta from freeing it at a held solution (`jump --held 1 --kfreeze 13`; `noise.sh` in `noise_z1/`, else `disc_z1/`).

| D | 1291 | 896 | 747 | 519 | 425.1 | 360 | 300 | 250 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dDelta | +1.79e-9 | +1.46e-10 | +1.95e-10 | +3.49e-10 | +4.69e-10 | +5.80e-10 | +3.14e-9 | +6.96e-10 |

  At D 360 a full solve with harmonic 13 free (`h13full.sh`, `h13_z1/D360_full`) moves Delta by +5.7948e-10 against the
  first-order +5.795e-10. Its |F| stops at 7.8e-30 and the solver reports NOT converged; later steps move Delta by
  3e-16 or less.
  At D 1291 the same full solve moves Delta by +1.7857e-9 against the first-order +1.786e-9 (`h13_z1/D1291_full`; |F|
  stops at 2.2e-31, later steps 1e-17 each). A release's own first step there, through a quad-double Jacobian, gave
  -9.7e-10, so its sign was wrong.
  Harmonic 15 freed the same way (`h15full.sh`, `h15_z1/`), from the harmonic 13 solve's end state: the first step moves
  Delta by -2.1e-16 at D 360 and +7.4e-18 at D 1291. Neither is larger than the steps at the floor (2.7e-16 and 1.4e-17),
  so the error of those two rows is the larger of the two, not a bound. With 13 and 15 both at the floor, the -5.6e-7
  that harmonics to 21 gave at D 1291 was noise.
  `fullq.sh` runs both full solves at the other D behind the walk.
  The same shift with harmonics to 21 free is not usable: converged again, D 360 went from -6.6e-10 to +1.36e-8 (gain
  1.3e45 to 2.5e46).

  Z1 at D 300: Delta 1.45894685, harmonic 13 not released (first step 2.93e-6). Rows (`h_table.py D300/rls`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 2 | 1.4589468541603378715 | 7.9e-56 | 8.32e-35 (not taken) | -3.4e-36 | yes |
| 7 | 2 | 1.4589468541668326611 | 6.5e-62 | 1.63e-36 (not taken) | -4.1e-38 | yes |
| 9 | 1 | 1.4589468541614085633 | 9.5e-45 | 1.05e-19 (not taken) | -1.5e-21 | yes |
| 11 | 1 | 1.4589468541653347257 | 5.2e-54 | 1.89e-19 (not taken) | -5.5e-22 | yes |


  Z1 at D 250: Delta 1.47359116, released from the guess with no held solve, harmonic 13 not released (first step
  1.00e-6). The next starts (`walk_z1/D222.2`, `D200`) had |F| of 4e-6 to 2e-5 (`diag/startF_old*`), and the settle of
  harmonic 1 did not converge there. Rows (`h_table.py D250/rls`):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 2 | 1.4735911578047060757 | 7.1e-47 | 5.87e-30 (not taken) | +2.3e-30 | yes |
| 5 | 2 | 1.4735911579304815404 | 1.2e-54 | 6.08e-34 (not taken) | -3.4e-35 | yes |
| 7 | 2 | 1.4735911579306555661 | 1.3e-60 | 9.65e-36 (not taken) | +7.0e-37 | yes |
| 9 | 1 | 1.4735911579202699275 | 1.5e-48 | 4.15e-19 (not taken) | -6.2e-21 | yes |
| 11 | 1 | 1.4735911579194409472 | 5.8e-46 | 1.74e-20 (not taken) | -1.2e-22 | yes |

  Below D 250 the walk restarted from starts fitted through the solved states in all eight parts (`second_walk.py
  --plain=1 --deg=5`, `walk_plain.sh`, `walk_z1p/`; each D has `forecast.txt` and `score.txt`). It stops when a miss is
  over 10 times the degree 4 to 6 spread. Harmonic 13 is held.

| D | 220 | 200 | 170 | 140 | 120 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| Delta | 1.485556093330 | 1.495516358961 | 1.514826556482 | 1.542365162885 | 1.568333851313 | 1.604645708966 |
| miss | 4.3e-10 | 2.8e-10 | 1.1e-9 | 5.9e-9 | 1.1e-8 | 4.0e-8 |
| spread | 5.8e-9 | 3.6e-9 | 1.3e-8 | 6.0e-8 | 1.0e-7 | 3.2e-7 |

- `z2_D1291/`, `z2low_D1291/`: held solves of Z2 from the seed and from the seed with Delta less 1.0e-3. None
  converged, and no Delta from them is a result; they are iterates. `jump/` (from the seed). `jump2/` (from jump's
  state, which `jump` rounded to float64; fixed in ab3f0071f). `jump_qq/` (`--jac qq --res od`; at 0014a466 `--own`
  was not passed with `--res od`; ended by itself, rc 1). `jump_qq2/` (`--jac qq` alone, stopped at its first step).
  `jump_qq3/` (bb34be16, `--own 1`: the same steps as the double-double Jacobian's, stopped by hand).
- `z2_D1291/h3first/`: `release_ls --settle 1` from the seed (main 0539ec4e): harmonic 3 held too, then released in its
  own step.
- `held_table.py`, `held_table.json`: A and harmonics 1 and 3 of each seed and held state.

Z2 at D 1291 by harmonic (`h_table.py z2_D1291/h3first`, so far):

| harmonic | steps taken | Delta | target max\|F\| | last step in the harmonic | its dDelta | released |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 3 | 1.3193393879886754500 | 6.2e-45 | 4.71e-25 (not taken) | +3.3e-25 | yes |
| 5 | 2 | 1.3193364927370158549 | 3.3e-33 | 2.17e-09 (taken at lam 0.5) | +4.2e-10 | no: not released by the rule |
| 7 | 2 | 1.3193360645652066657 | 1.2e-46 | 2.02e-18 (not taken) | -5.2e-19 | yes |

## Z2 at D 1291 with harmonic 13 held at zero: not converged

`third/z2_D1291/k11_from_h7/` (`jump --kfreeze 11 --own 1 --jac qq --res od` from the harmonic 7 state). 20 steps, |F|
stalls at 2.1e-33 with lam 0.0625. Delta 1.3193362316: **not converged**, not a result. The last step was not stored, so
`k11_step/` takes one more from the end state (same command, `--it_max 1`). Full step max |dz| 5.27e-16, dDelta -8.0e-18.
The accepted part (lam 0.0625) by harmonic, from `step_h.py`:

| k | step's largest harmonic k | in field | p1's harmonic k of the state |
| --- | --- | --- | --- |
| 1 | 1.67e-19 | p1 | 1.39e-01 |
| 3 | 2.70e-19 | p1 | 1.41e-02 |
| 5 | 6.63e-20 | p1 | 1.62e-03 |
| 7 | 7.54e-20 | p1 | 1.92e-04 |
| 9 | 4.71e-19 | p1 | 2.34e-05 |
| 11 | 3.29e-17 | p1 | 2.90e-06 |
| 13 | 1.40e-19 | mh | 1.10e-17 (held at zero) |

## Z1 by full solve at D 360: not converged

`third/full_z1/pilot/` (`hp/second_full.py`, harmonics 1 to 13 free, `jump --own 1`, ks 560, from D 1291, 896, 747, 519).
14 steps; |F| reaches 1e-25 and a fresh Jacobian throws it back to 1e-10. kc+20, ks+200 and halved steps change Delta by
at most 2.3e-28 to first order, so the series lengths are not the cause. The first such step (it 2, from `step360_it2/`
and `step360_it3/`, `step_h.py`):

| k | step's largest harmonic k | in field | p1's harmonic k before it |
| --- | --- | --- | --- |
| 1 | 1.71e-07 | p1 | 2.37e-01 |
| 3 | 5.12e-07 | p1 | 2.39e-02 |
| 5 | 8.70e-07 | p1 | 2.84e-03 |
| 7 | 1.61e-06 | p1 | 3.63e-04 |
| 9 | 5.19e-06 | p1 | 4.82e-05 |
| 11 | 9.39e-06 | p1 | 2.73e-05 |
| 13 | 1.18e-05 | p1 | 8.81e-06 |

The weak direction is in harmonics 9 to 13, most in 13, where the step is larger than the harmonic. The two steps before
it had already left the released states' sequence: they give 8.7e-6 and 5.9e-7 for harmonics 11 and 13 at D 360 (guess
extrapolated from them), the state above has 2.7e-5 and 8.8e-6 (`p1_harm.py`).

`third/full_z1/pilot200_*/`: the same at D 200 with `--mob 8 --ks 504` and `--mob 1 --ks 300`, stopped at step 4 from a
poor guess. Steps 1 to 3 agree in Delta to 3e-22. No ks+200 line, so the mob comparison is still to do.


## The walk from D 88.9 to D 47

Harmonics to 11 free, 13 held, each forecast in its folder before the solve. The walk was to stop at D 47 and did.

| D | 88.9 | 80 | 73 | 68 | 63 |
| --- | --- | --- | --- | --- | --- |
| Delta | 1.631829915639 | 1.659071000181 | 1.685168516615 | 1.707109449975 | 1.732551382496 |
| miss | 3.7e-8 | 3.3e-8 | 2.4e-8 | 1.2e-8 | 1.0e-8 |
| spread | 2.7e-7 | 2.2e-7 | 1.6e-7 | 8.4e-8 | 7.4e-8 |

| D | 58 | 54 | 50 | 47 |
| --- | --- | --- | --- | --- |
| Delta | 1.762413895833 | 1.790327701646 | 1.822769827030 | 1.850787718315 |
| miss | 1.3e-8 | 1.2e-8 | 1.6e-8 | 1.3e-8 |
| spread | 9.9e-8 | 9.4e-8 | 1.3e-7 | 1.0e-7 |

The first try at D 80, straight from D 100, did not release harmonic 11 (start |F| 9.2e-7; `walk_z1p/D80_first/`). The walk
retried through D 88.9 and then solved D 80 from a start of 1.1e-7.

## Series length (kc_check/)

`kc600.sh KC D KFREEZE STATE` evaluates |F| of a stored state at the same z with the centre series cut at KC terms, ks
raised to 400 where shorter, with no Newton step. At kc 600 every state checked has max |F| <= 2.3e-27
(`kc_check/summary.txt`, `summary54.txt`). D 47, 50 and 58 give the same |F| at kc 220 and 600. The control, kc 40 at
D 58, gives 2.1e-9. So no state was re-solved.

## Harmonics 13 and 15 free (h13_z1/, h15_z1/)

Full solves by `h13full.sh D STATE` and `h15full.sh D STATE`. Each stops at its floor above `--tol`, so none says
"converged". The first-order bound gain x |F| is not usable at several D (it reaches 6e-2 at D 80): the Jacobian's gain
for Delta jumps by many orders between steps. The table is `hp/data/third_solution.csv` on branch `wip/i1326-third-solve`.

| D | Delta, harmonic 13 free | minus held | harmonic 15 free minus that |
| --- | --- | --- | --- |
| 47 | 1.850787777220 | +5.89e-08 | +7.0e-09 |
| 58 | 1.762413879010 | -1.68e-08 | +3.8e-09 |
| 80 | 1.659070975157 | -2.50e-08 | -1.9e-10 |
| 250 | 1.473591158616 | +6.96e-10 | -2.8e-18 |
| 300 (out of line) | 1.458946857310 | +3.14e-09 | +2.6e-09 |
| 360 | 1.446724379823 | +5.79e-10 | -2.1e-16 |
| 425.1 | 1.437353003791 | +4.69e-10 | -3.4e-17 |
| 519 | 1.427965185660 | +3.49e-10 | 0 |
| 896 | 1.410047909001 | +1.46e-10 | +3.1e-21 |
| 1291 (out of line) | 1.402486272951 | +1.79e-09 | +8.7e-19 |

"Held" is the row with harmonics to 11 released. From D 250 up the harmonic 13 shift falls as D grows, except at 300 and
1291. The cause is not known. Those rows have error "open" in the table.

- D 1291: the release run passed harmonic 11 by its rule without applying the step (dDelta -5.1e-11). That is far
  smaller than the 1.8e-9 in question. A quad-double release of harmonic 13 there gave -9.7e-10 for its first step.
- D 300: a harmonic 15 solve straight from the held state (`h15held.sh`, `h15_from_held/`) did not converge in 12 steps.
  It decides nothing.

## Against t5's values

t5's values come from `ladder_reduce.py` and another start. The two share form S, the crates and the kernel. They were
sent after the walk's values at D 58 and 47 were on the branch.

| D | t5 | t5 free to | here, held | here, 13 free | here, 15 free |
| --- | --- | --- | --- | --- | --- |
| 58 | 1.76241389528146 | 11 | +5.5e-10 | -1.6e-08 | -1.2e-08 |
| 47 | 1.8507877840 | 23 | -6.6e-08 | -6.8e-09 | +2.7e-10 |

The last three columns are here minus t5. t5 has no value at D 80. t5 also gave D 46 (1.8609550370) and D 45
(1.8715837528), which were not solved here.

## The limit at D = infinity (limit/)

`hp/third_solution_limit.py`: polynomial in 1/(D - 2) through the 4 to 7 points of largest D. No D = infinity number goes
in. The +- is the spread over those fits, not a bound.

| rows | Delta | +- | w/w_inf | A | left-out test (1e-9) |
| --- | --- | --- | --- | --- | --- |
| harmonic 13 held, 23 points | 1.38529862 | 1.3e-7 | 1.186671 | 4.3651655 | PASS |
| harmonic 13 free, 10 points | 1.38529868 | 2.0e-7 | 1.186671 | 4.3651656 | FAIL |

With the held rows the known solution's limit on the same code is off by at most 9.2e-9 and the second's by 3.8e-8. The
table `hp/data/third_solution_limit.csv` holds the held fit only.

The free rows fail at D 58 and 80 (3.2e-5, 8.8e-6), where their spacing is too coarse for the test, and at D 250, 300 and
896 (2.1e-8, 2.5e-9, 3.8e-9). On D >= 250 alone, without D 300, the left-out points still miss by up to 1.5e-9
(`limit/without_D300.txt`). The bars were not changed.
