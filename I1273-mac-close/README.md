# I1273-mac-close: beta and abs(F1) toward D = 3 on the rows resolved in M, the second registration and its scoring

Machine: the coordinator's Mac (Apple M5), 2026-12-22 02:56 to 03:30 UTC. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1273. The text is notes/LOW_D.md section 21.

Code: `solver/lowD_beta_resolved.py`, `solver/lowD_spectrum.py` and `solver/lowD_endgame.py` of choptuik-large-d. The
states are this repository's at the commit in `raw_commit.txt`. `states.csv` lists the 83 the new table reads, with the
record that says each converged. No state is copied here.

## Order of the work

| step | file | time (UTC) |
|---|---|---|
| the reader tested on one field held on both grids at W56 | `two_grids_w56.py`, `two_grids.log` (rc 0), `two_grids_ctl.log` (map left in, rc 1) | before 03:05 |
| differences between two M, no value printed | `mcheck.py`, `mcheck.log`, `mcheck_triples.log` | 03:02 |
| the 2026-12-17 fits' values below D 3.0092 | `frozen_pred.py`, `frozen_pred.log` | 03:04 |
| two planted pilots, after each of which the rule was changed | `planted_pilot20.log`, `planted_pilot20b.log` | 03:10, 03:12 |
| planted runs and four controls | `run_planted.sh`, `planted/` | 03:12 to 03:20 |
| the criteria, committed and pushed as d5d5820a (wip/i1273-lowd-close) | `criteria.md`, sha256 b11193fa568f5914... | 03:20 |
| the score, the peak, the rule for abs(F1) | `score.log`, `peak.log`, `peak_ctl.log`, `f1_fit.log` | 03:20 |
| post hoc readings, outside the rule | `sens.py`, `sens.log`, `note_numbers.py`, `note_numbers.log` | 03:21 |

The control `sigma` first exited 1 from a crash in its own path (`planted/ctl_sigma_crashed.log`). It was fixed and rerun
before the criteria were committed. The planted test was repeated on the committed script (`planted/planted_final.log`).

The M 384 states of the pairs at D 3.0145 and 3.015 stopped at |F| 2.4e-11 and 2.8e-11 (their solve records say not
converged). They serve the M differences only, and the estimates do not change without them, since D 3.017 has the largest
difference there.

## Forecasts scored

| forecast | probability | result |
|---|---|---|
| test A: S1B fails with P 2 to 6 | | hit, 4.76 |
| test A: S1, LG, PW and LS fail with P above 20 | | hit, 59 to 133 |
| test B: no form | 0.5 | miss: S1B picked (given 0.25) |
| the peak at D 3.0135 is truncation | 0.75 | hit |
| a maximum between D 3.009 and 3.012 | 0.6 | hit, D 3.0097 to 3.0104 |
| M 320 at D 3.0145: +6e-5 to +1.4e-4 above the curve | | miss: +9e-7 to +1.5e-5 |
| the rule for abs(F1) reads undecided | 0.6 | miss: logarithm, 1.7% against its bar of 2% |
| -d abs(F1)/d ln e at the lowest D, 52 to 58 | | hit, 55.7 |

## Commands, from the checkout's root

    python3 solver/lowD_beta_resolved.py mcheck RAW
    python3 solver/lowD_beta_resolved.py table RAW states.csv      # controls --mutate=unconverged, --mutate=nomap
    python3 solver/lowD_beta_resolved.py planted                   # controls --mutate=swap, design, sigma, truncated
    python3 solver/lowD_beta_resolved.py score
    python3 solver/lowD_beta_resolved.py peak                      # --mutate=peak must read REAL
    python3 solver/lowD_endgame.py fit hp/data/f1_beta_resolved_lowD.csv
    python3 solver/lowD_spectrum.py --selftest                     # controls --mutate=nomap, --mutate=nogp
