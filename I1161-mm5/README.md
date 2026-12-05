# I1161-mm5: scoring D 32000's released h15 against the 1/n extrapolation (step 4) and refitting D 100000's tail starts (step 5), #1161

Machine: mm5 (Mac mini M5 Pro, arm64), runner under t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1161
Written 2026-12-05 02:49 UTC, before the scoring script was run on the released state.

Criteria are those posted by t5d on #1161 (comments 7370753802, 7370999301, 7371165695, 7371196291, 7371241869, 7371398756; the
step-3 result is 7371496346). Nothing here is new except the choices marked "mm5 chose", fixed below before the run.

## Bars (fixed before the run)

- **Score of the prediction.** Prediction: D 32000, k = 15, (a, b) sqrt(n) and eps from `I1161-mac/extrap_predictions.csv` (kind far).
  Error = |c_hat - c| / |c| over the (a, b) vector, c = the released h15 state (`release_ls_h15_D32000.0000.npz`).
  HIT within eps, WATCH within 3 eps, otherwise MISS. The patch's error (the cubic in 1/n through D 4628, 5555, 6666, 8000, the
  value the stage started from) is given beside it.
- **G test (criterion 5).** The stage's measured own shift s = taken + pending - carried (`I1146-mac/.../release_shifts.py`, the same
  definition G was calibrated with) against G_15 x |c| x e_patch, e_patch = the patch's relative distance to the released value.
  OK within 30%, WATCH within 100%, BAD beyond. mm5 chose G_15 = the D 20000 value, the one `outers_saved.py` uses as g15 (the D 50000
  value differs by 3.6%); both are printed, and a different verdict between them is reported as such.
- **Second check (h17 outer 0).** Step 3 gave h17's own shift at D 32000 on the patch start as 3.77e-26 (`outers_saved_table.csv`, s_patch).
  Its outer 0 pending dDelta also carries h15's untaken pending (-8.49e-27), so its magnitude lies between 2.9e-26 and 4.6e-26 by
  sign. mm5 chose the bands of the G test around 3.77e-26: OK within 30%, WATCH within 100%, BAD beyond; and h17 must take no step at
  outer 0 (|dDelta| at most B = 1e-25, "released" with no accepted step). A step with h15 released clean is a miss of the model.
- **Not scored:** D 100000's h13 (unreleased at the time of writing).
- **Controls (must fire):** `--selftest` runs the verdict functions on planted values (a HIT, a WATCH, a MISS; a G OK, WATCH, BAD; a
  planted h17 log line in each band, one taking a step). `--mutate=released` moves the released value by 1e-6 of itself (about 40 eps):
  the score must read MISS and the released-state cross-check must fail. `--mutate=shift` multiplies the measured shift by 3: the G test
  must read BAD.

Exit codes: 0 all checks pass and every verdict is HIT/OK; 2 a check passes and a verdict is WATCH/MISS/BAD or h17 is not yet scored;
1 an internal check fails or a control does not fire.

## Result (2026-12-05 02:56 UTC; every number is in `score_h15_D32000.log` or `plot_score_h15.log`)

| check | value | verdict |
|---|---|---|
| prediction error of D 32000's released h15 | 6.36985e-10 = 0.02517 eps (eps 2.53038e-8) | HIT |
| patch error, same value | 1.1310037e-7 = 4.47 eps, 177.6 times the prediction's error | |
| G test, G_15 from D 20000 | measured own shift -5.463551e-25, model 5.6050e-25, ratio 0.9748 | OK (2.5%) |
| G test, G_15 from D 50000 | model 5.4101e-25, ratio 1.0099 | OK (1.0%) |
| h17 outer 0 | not in the log | NOT SCORED |
| D 100000's h13 | unreleased | not scored |

The eps is a held-out error combined with a spread over fit choices, not an enclosure. The break-even start error
B / (G |c|) is 2.018e-8: the prediction's error is 0.03 times it and the patch's 5.60 times. The stated eps (2.53038e-8)
is above the break-even (2.018e-8), so step 3's table, which evaluates the extrapolation at eps, has h15 stepping at D 32000;
the measured error is below the break-even. A start from the prediction has a model own shift of 3.157e-27 = 0.032 B, so the
model says the stage would have been released at outer 0 with no step. That is a model result, not a measurement: the stage
started from the patch and took one step. `i1161_score_h15.svg` shows the three D (20000 and 50000 are step 2's retros;
at D 20000 the extrapolation is the patch, the same cubic).

## Outputs

| file | what |
|---|---|
| `far_shifts_D32000.csv`, `.log` | `release_shifts.py` on D 32000's tail folder: h13 and h15 own shifts (h15: taken -5.378614e-25, pending -8.493757e-27, carried -1.005126e-38) |
| `score_h15_D32000.log`, `.csv` | the checks, the score, the G test, break-even and the h17 line; `--out` row |
| `score_h15_D32000_mutate_released.log` | control: the released value moved by 1e-6 of itself: score MISS, the released-state check FAILS (exit 1) |
| `score_h15_D32000_mutate_shift.log` | control: the measured shift times 3: G test BAD (exit 2) |
| `score_selftest.log` | planted verdicts and planted h17 log lines, and D 50000's real log (0 wrong verdicts) |
| `i1161_score_h15.svg`, `plot_score_h15.log` | graph and its table; `plot_mutate.log` is its control (G doubled: the break-even check FAILS, exit 1) |
| `reproduce.sh` | rebuilds all of the above from the inputs and compares byte for byte (all "same" on mm5, 2026-12-05) |

## Reproduce

Code: branch `wip/i1161-score-mm5` at 06540ef8 (adds `hp/score_extrap_release.py` and `hp/plot_score_h15.py` on top of `wip/i1161-extrap-start` d50f2cfa).
Raw: a checkout holding `I1098-dh610/ladder/D32000/tail`, `I1146-mac`, `I1161-mac` and this folder (sparse is fine). From this folder:

    bash reproduce.sh <code checkout> <raw checkout> <python with mpmath and numpy> <new empty dir>

mm5 ran it with `~/venv-314/bin/python` (3.14.10, numpy 2.5.4, mpmath 1.3.0), single process under `nice -n 10`, a few seconds.

## Inputs (git blob prefixes)

| blob | file |
|---|---|
| 242b0c69b, cb2ee7947, b42b24124 | `I1098-dh610/ladder/D32000/tail/release_ls_h15_D32000.0000.npz`, `..._step.npz`, `release_ls_h13_D32000.0000.npz` |
| 9c9548b5d, a1fef71cf | `I1098-dh610/ladder/D32000/tail/rls.log`, `release_ls.jsonl` (pushed by push_far.sh in 86f0a7952, 2026-12-04 03:49 UTC) |
| bf77a8718, 34e9d47f5, e35faebeb, 18b51d42c, ff0fed101 | `I1161-mac/extrap_predictions.csv`, `moved_flags.csv`, `harmonics_vs_D_k23.csv`, `outers_saved.log`, `outers_saved_table.csv` (3f7074610) |
| 0a58279b2, 1d51f710c, 6de2f43f0, 27550c297 | `I1146-mac/far_shifts.csv`, `live_0203b/far_shifts_D50000_0203b.csv`, `live_0203b/run_0203b/release_shifts.py`, `live_0203b/D50000_live_0203b/rls.log` |
| 004668961 | `hp/data/harmonics_vs_D.csv` of the code checkout |

## Not done, and what mm5 saw

- **h17 outer 0 is NOT SCORED.** The live log is read-only on dh610 and `hc exec --on dh610-fedora` answers `machine_unknown` here
  (`hc machine ls` is empty). The pushed `rls.log` ends at "h17 outer 0 (qq Jacobian) starts 03:03:31 UTC, predicted end 18:20 UTC".
  mm5 did not guess an ssh target or add a machine. To score it: read the live log, then
  rerun the `score` command of `reproduce.sh` with `--rls=<that log>`; the script reads the `h17 outer 0:` decision line itself.
- **Time.** mm5's clock is right (`date -u` agrees with the machine's PST time and the commit times). The session itself stalled: its first records are at 11:47 UTC 2026-12-04 and the next at 02:46 UTC 2026-12-05, nothing between; the cause was a permission dialog waiting for an answer (t5, 2026-12-05). So mm5 did not read h17's outer 0 at its predicted end (18:20 UTC 2026-12-04), as the order asked. No push of D 32000's tail has reached the raw repo after 2026-12-04 03:49 UTC.
- The h19 fix job on mm5 (not mine) ended with rc 124 at 02:19:25 UTC 2026-12-05; its run.log ends with h23 "not released". Not touched.

## Step 5: D 100000's tail starts (2026-12-05, desk only)

Inputs and code are those above plus `I1098-mm5/ladder/D50000/kstar_r` and `I1146-mm5/h19fix2` (states only). Single process,
`nice -n 10`, stored data. `refit_d100000.py` refits the 1/n extrapolation (extrap_tail.py's pool and estimators, unchanged)
with these released values added: k 15 at D 32000 and D 50000 (kstar_r's re-converged state), k 17 and k 19 at D 50000 (the
#1146 h19 fix's state). Bars, written after a scratch run of the same fit showed the numbers (so they are not blind): the k 15
start is usable when its held-out error at D 50000 from the pool below it (D 32000 included) is a HIT and its stated eps at
D 100000 is below the break-even 2.05e-8 (`I1161-mac/outers_saved.log`); `--mutate` flips the sign of one b of D 32000's h15 and
the start must then read not usable. k 17 and k 19 get a stated eps and no verdict (one released value each beyond D 8000, no
held-out check at their own distance).

| k | target | pool top | selected | stated eps | patch vs prediction | held-out error | patch error |
|---|---|---|---|---|---|---|---|
| 15 | D 50000 (held out) | 32000 | d 3, m 4 | 1.31e-8 | 1.59e-7 | 1.99e-9 = 0.15 eps (HIT) | 1.58e-7 |
| 15 | D 32000 (held out) | 20000 | d 3, m 4 | 5.8e-8 | 1.0e-7 | 1.31e-8 = 0.23 eps (HIT) | 1.13e-7 |
| 15 | D 100000 | 50000 | d 3, m 4 | 2.6e-9 | 2.06e-7 | | |
| 17 | D 100000 | 50000 | d 3, m 4 | 8.18e-7 | 1.04e-6 | | |
| 19 | D 100000 | 50000 | d 3, m 4 | 1.46e-4 | 1.85e-4 | | |

`refit_d100000.csv` holds the predictions (a, b)sqrt(n) to 30 digits; `refit_d100000.log` the table above; `refit_d100000_mutate.*`
the control (eps 0.734 at D 100000, not usable, exit 0 as designed). Run: `<python with mpmath, numpy> refit_d100000.py <code
checkout 06540ef8> <raw checkout with I1161-mac, I1098-dh610, I1098-mm5, I1146-mm5> . [--mutate]`. mm5 ran it through a directory
of symlinks into its two clones (the sparse one lacks `kstar_r`).
