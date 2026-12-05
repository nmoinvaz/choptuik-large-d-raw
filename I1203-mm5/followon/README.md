# I1203-mm5/followon: scripts, criteria and the D 3.05 Newton test of the follow-on to the pilot (D 3.3, 3.2, 3.1, 3.075)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Code: origin/main 0ba3e99b (worktree `choptuik-i1203`), interpreter `~/venv-i1157`.
The per-D records are in `../D3.3/`, `../D3.2/`, `../D3.1/`, `../D3.075/`; the pilot's are in `../pilot/`.

## Files

| file | what it is |
|---|---|
| `criteria_followon.md` | settings, predictions and the Newton test's design and decision rule, written before the runs |
| `params_D*.sh` | per-D settings (source state, L, s0, M′ chain, band, scan points) |
| `run_chain.sh`, `state_of.sh` | the mapped chain M′ 160/128/96 and the path of a saved state |
| `run_scanA.sh`, `run_scanB.sh` | scan A (D_m and D_out) and scan B (D_m only) at M′ 96 |
| `run_root_m96.sh`, `run_root_m128.sh` | the D_m roots |
| `run_accept.sh` | `../pilot/accept_step3m.py check` on a D's records, then its five controls |
| `score_D.py` | a D's roots against the predictions typed from `criteria_followon.md` |
| `newton_matched.py`, `run_newton.sh` | the Newton re-converge on the matched plan, and the run with its two determinants |
| `newton_report.py` | reads the Newton run's records: F_m, Δλ, the checks |
| `state_diff.py` | max \|z_new − z_old\| of two saved states, high and low parts apart |
| `run_newton_controls.sh`, `ctl_newton*` | `newton_matched.py --mutate=skip` and `--mutate=tamper` |
| `selftests.log` | the pilot's step 0 rerun here (18:21 UTC): the same exits as the pilot's |
| `control_I1083_four_out.jsonl` | #1072's record (a copy of `I1083-dh370/four_out.jsonl`), the control that must fail check 2 |

## The Newton test at D 3.05, M′ 128 (2026-12-05, 18:2x to 18:56 UTC)

Question: does re-converging the pilot's M′ 128 state on its matched plan move λ? Its F_m was 3.14e-27, 3.1 times win2's bar of 1e-27.
Files: `newton_D3.05_M128/` (`newton.jsonl`, `det_new.jsonl`, `det_old.jsonl`, the logs and the new state), `newton_D3.05_M128.log`,
`newton_report.txt` (the report on the real records).

| quantity | before | after |
|---|---|---|
| F_m (matched plan) | 3.137e-27 | 6.745e-29 (46.5× in 2 calls: 3.14e-27 → 1.09e-28 → 6.74e-29) |
| F_out (outward plan) | 5.009e-29 | 6.745e-29 |
| matched plan steps | 986 | 955 |
| max \|Δz\| (by `state_diff.py`) | | 3.433e-24 (all in the low part; relative 1.5e-26) |
| Δ of the state | | +2.465e-31 |
| D_m at λ_b = 6.125170139637507 | sign +1, ln 945.6751859528508, pivot ratio 5.23e-15 | sign +1, ln 945.6751732874878, pivot ratio 1.55e-26 |

- The second call cut F_m by 1.6× only, below the floor rule's 10×, and returned converged (F_m below the 1e-28 tolerance): either ends the run. A third call
  was not made, so whether F_m would reach the 3.1e-29 that a 100× cut needs is not known; the chain solves of the follow-on end at 3.2e-29 to 3.4e-29.
- Control B: D_m on the stored state at λ_b reproduces the stored sign and ln\|det\| bit for bit.
- λ: D_m is linear through its root. The stored bracket's last two points give f′ = 5.929e15 per unit λ, and f_new(λ_b) = 0.9999873347. The linear model gives
  Δλ = +2.136e-21, Δγ = −5.7e-23, which is 8.7e-15 of the M′ 96 → 128 change (+2.464e-7 in λ).
- The new determinant fails the pivot gate: its ratio 1.55e-26 is below 1e-20 (my S3 gate). By my own rule that determinant is no measurement. Its smallest pivot is
  good to about 6.5e-7 relative at the double-double floor (Δλ ≈ 1.1e-22), against the relative change of f seen, 1.3e-5.
  One evaluation also cannot separate a root shift from a change of the matched plan or of the regular part. A root shift of one double (8.9e-16) would have
  flipped the sign, and it did not.
- Decision rule (written before): a cut of 100× or more with \|Δλ\| below 1e-11 labels F_m as not moving the root; \|Δλ\| above 1e-9 labels F_m as mattering. Here the
  cut is 46.5× and the figure is 2e-21, so the rule gives no label. What the run shows: λ_b stays on the same side of the root, and any move is below about 1e-21
  (a bound from one determinant that has lost its gate, not a measurement).

Controls (each fired, with a FAIL line, exit 1 and no traceback):

| control | result |
|---|---|
| `newton_matched.py --mutate=skip` | check B fails |
| `newton_matched.py --mutate=tamper` | check A fails |
| `newton_report.py --mutate=badold` | control B fails |
| `newton_report.py --mutate=fmbar` | the F_m bar check fails |
| `newton_report.py --plant=2e-12 --mutate=fprime` | the planted shift is returned as 1.980198e-12 and fails |
| `newton_report.py --plant=2e-12`, `--plant=-3e-12` | the planted shift is returned to 1e-6 relative (PASS) |

## Discrepancies, reported and not quietly fixed

1. `criteria_followon.md` first said "Written 2026-12-05 18:25 UTC". I had not read that time from the clock. The file's last write was 18:20:38 UTC, before the first
   follow-on run (the D 3.3 chain, 18:24:04 UTC). The header now says so.
2. `newton_matched.py` computed `max_dz` as `|(zh + zl) − (z0h + z0l)|`. An f64 sum drops the low part, where the whole change of 3.4e-24 sits, so the log line
   "max|dz| 0.000e+00" and the `max_dz` of `newton.jsonl`'s verdict row (0.0) are wrong. The script now differences the parts first (`(zh − z0h) + (zl − z0l)`) and gives
   3.433e-24 on the stored pair, as `state_diff.py` does. The stored `newton.jsonl` and the log still carry the 0.0: the real run was not repeated.
3. `newton_report.py`'s first planted control used a shift of 5e-9, far outside the stored bracket's linear range, so its "linear model valid" check failed even though
   the planted shift came back exactly. The check now compares \|f_new − 1\| with the range the stored bracket interpolates (a root move below 5e-12), and the plants
   are 2e-12 and −3e-12. `newton_report_plant5e-9.txt` is kept as the file that shows the flaw (rc 1 for that reason).
4. The determinant of the new state fails my pivot-ratio gate (above). The Δλ figure is quoted as a bound of order 1e-21, not as a measurement.

Optional follow-ups, not run: a second D_m evaluation on the new state at λ_a (two points would give its own f′ and root); D_m on the stored state at another `--hmax`,
to separate a change of the plan from a change of the state.
