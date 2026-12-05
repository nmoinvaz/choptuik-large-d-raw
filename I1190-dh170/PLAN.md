# I1190-dh170 plan: pass criteria, written before the planted run

Written 2026-12-05 03:25 UTC (file mtime), before `sing_sigma_check.py` was run on any planted data.

## Rule under test

`sing_core.sigma_eff` for kind `qd`. Main (24b2a3b2) returns 1e-16 for every qd row. The 54 qd rows of
`data_main.json` have two error patterns (`delta_all.csv` err column):

| rows | source | table err | scatter against their neighbours (`sing_noise.py`, `noise_real_main.log`) |
|---|---|---|---|
| 29 | `delta_qd.csv`, D 67.74 to 73.0 | 9.3e-16 to 1.0e-15 | rms 1.2e-16, most rows 1e-17 to 1e-16 |
| 25 | `delta_kf21.csv`, D 68.0 to 70.11 | 2.8e-23 | rms 1.1e-16 |

Fix under test: sigma = max(err, 1e-16) for qd. The floor stays because the kf21 rows' err is a solver tolerance,
below their measured scatter.

## Planted test

Truth `pole@-0.061` (`sing_core.truth_spec`, residue about -2e-3). Points: the real points of each cut, thinned as
`sing_types.data()` thins them, so the qd rows keep their real D and err. Noise on each row, Gaussian (seed s):

| rows | noise sd |
|---|---|
| ladder, dd, chain_fit | `sigma_eff(p)` (their rule is not under test) |
| qd | max(table err, 1e-16): the table's err where it is above the measured scatter, the scatter elsewhere |

The fit sigma is `S.sigma_eff` as the checkout has it, so the test goes through `S.load`, `T.ratscan` and
`T.front_summary` unchanged. Cuts: D >= 16 without run up6 (the issue's ratscan row) and D >= 36. Ms 2 to 6, extra 1,
thin_dd 120. Seeds 1 to 6.

The test cannot show that the real err is the right scale: the planted noise follows the table by construction. It
shows that sigma_eff matches a noise that follows the table and that the pipeline then recovers the pole. The real
residuals (below) answer the other question.

## Pass criteria (plain run, exit 0 only if all hold)

1. Acceptance: every seed at both cuts has at least 6 accepted fits (the grid allows 10).
2. Pole: at D >= 16, each seed's front pole (median over its accepted fits) is within 5% of -0.061, and the median
   over seeds within 2%.
3. Calibration: the median of chi2/dof over all accepted fits of all seeds and both cuts is in [0.8, 1.25]
   (expected 1 when sigma equals the noise).

## Controls (each must exit 1)

- `--mutate=qd_fixed`: sigma_eff returns 1e-16 for qd again (main's rule). The 29 high-err rows then scatter at up to
  10 sigma.
- `--mutate=qd_err`: sigma = err with no floor. The 25 kf21 rows get 2.8e-23 against a noise of 1e-16.
- The plain script run with main's `sing_core.py` (checkout 24b2a3b2) must also exit 1.

A control that exits 0 stops the work until the cause is known.

## Real fits (after the planted test)

Four data states on `data_main.json`, each at the cuts D >= 16, 20, 25 (all without up6) and 36 for ratscan and
taylor, and D >= 36 for reach:

| state | qd rows | sigma of qd |
|---|---|---|
| A before | dropped (`--kinds=ladder,dd`) | |
| B main | kept | 1e-16 |
| C fix | kept | max(err, 1e-16) |
| D pure err | kept | err (information only) |

Reported for each state: accepted fits, the front pole and its spread, reach's [L/M], taylor's a0, a3 and their
ranges. A spread over fit choices is an estimator range, not a bound. The qd rows' residuals against the fits are
reported per source (delta_qd, delta_kf21).

Logs and outputs: this folder. Commands: `run_real.sh` (HP_DIR OUTDIR [args]).

## Amendment, 2026-12-05 03:44 UTC (after the planted runs)

Written after seeing the controls' results; the criteria above were not changed, the control list was.

- `qd_fixed` fires as planned: 0 accepted fits at D >= 16 for both seeds (`planted/qd_fixed.log`, exit 1).
- `qd_err` does not fire: it passes all three criteria (10 accepted fits per seed, pole -0.06100 to -0.06104, median
  chi2/dof 0.89; `planted/qd_err.log`, exit 0). The fit has `sigma` = 2.8e-23 on the five thinned kf21 rows and
  interpolates them (raw residuals 1e-25, normalized 1e-3) at the cost of five of its 33 parameters. The planted kf21
  rows differ from the truth only by noise of 1e-16, and the neighbouring delta_qd rows (sigma 1e-15) are too loose to
  conflict with it. The mutation could fire only if the planted kf21 block carried an offset against the other rows, as
  the real one does (+9.8e-16, `noise_real_main.log`); the planted test has none, so it cannot see this failure.
- Consequence: the planted check requires `qd_fixed` to fail and reports `qd_err` without requiring it to fail
  (`--controls`). Whether "sigma = err alone" is wrong on the real kf21 rows is decided by the real fits (state D).
