# I1098-mm5/ladder/D50000/record: D 50000's ladder record (direct_s.jsonl) from the h19-fixed state, with its controls

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB, arm64), runner claude-me, single process at nice 10. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1098 (order from t5, 2026-12-05). Written 2026-12-05 06:54 UTC, before the
stored run. Code: wip/i1098-record-mm5 (ladder_record.py patch 8e64ee1f; ladder_record_check.py in 10baf9e9).

## What it makes

`direct_s.jsonl`: one `ladder_record.py` row for D 50000. Its state is the #1146 h19 fix's final state
(`release_ls_h19_D50000.0000.npz`, copied here), which holds h19 released from the tail's h23 state. The logs are the
tail's `release_ls.jsonl` and the fix's, in that order. k* = 15 with the re-converged bound of `../kstar_r/kstar.json`
(`--kstar_json`, bound_after 2.11518e-25). h21 and h23 are not released by the fix (Delta floor at its outer 1);
their pending dDelta, first record of the later log (1.51e-28 and 1.12e-28), goes into err_tail. The unpatched
ladder_record.py counts the tail's stale pendings of those two instead (8.22e-26), so the 9-line patch is part of this.

## Inputs (raw main blobs, checked by controls.sh before it runs)

| Path | blob |
|---|---|
| `I1098-mm5/ladder/D50000/tail/release_ls.jsonl` | 82f661503633e4d9bb163f22d4b29985a4d18960 |
| `I1098-mm5/ladder/D50000/tail/h13_M48_ph.npz` (`--start`) | bbf5929b95dd34acf1e88d648ad74f16b4a10908 |
| `I1098-mm5/ladder/D50000/tail/release_ls_h23_D50000.0000.npz` (control A's state) | 9677634def0ddfacd6e6b0b793c88bb89b0b1910 |
| `I1098-mm5/ladder/D50000/kstar_r/kstar.json` | 1c190196d82de8f44795ca633251064a9bc461c9 |
| `I1146-mm5/h19fix2/release_ls.jsonl` | 544940b943d32c250c4a3c1822279bdd028cc35d |
| `I1146-mm5/h19fix2/release_ls_h19_D50000.0000.npz` (the record's state) | b984b1d115b69c9087f3c58dbc6a037848423921 |
| `I1098-mac-a/ladder_records/D10000/{direct_s.jsonl, kstar.json, tail_release_ls.jsonl, start.npz, release_ls_h23_D10000.0000.npz}` | e2c05543e839839fd6433b378651b537b723e198, b650930a4e2e6f22da4692ffe3ebbcad40ce278f, db39c55b8643fb7d82d3f8f4bc431cf37f243bc9, df52ad72f30ec51d77df4fc82b4966609a618ca7, d0640b4f79e54ea1d0c3e2b9633b5053b1b61b3b |

## Bars, fixed before the stored run

The numbers come from a dry run of the same command (not stored). The stored run must equal it.

| Quantity | Bar |
|---|---|
| Delta | 1.644101239472611795919200045109568503219 (the fix's accepted Delta at h19, all 40 digits) |
| F_final | 1.4800987727492544e-66 (the h19 record of the fix's log) |
| err_resid | 2.11518e-25 (kstar.json bound_after, a first-order bound at kfree 15) |
| err_tail | below 2e-26; expected 8.27e-27 = pending 1.51e-28 + geometric remainder 8.12e-27 (an estimator) |
| err_sum | 2.1979e-25 to 4 digits |
| `ladder_record_check.py check` | 6 of 6 pass, exit 0 |

Controls, each of which can fail:

1. A (patched = unpatched where the patch does not apply): tail log only, state h23. The patched output is
   byte-identical (`cmp`) to the unpatched one.
2. B (the err_tail check can fail): `check` with err_tail < 2e-26 exits 0 on the stored record and exits 1 on the
   unpatched script's record of the same inputs (8.22e-26). The check's pendings of h21 and h23 are the later log's.
   It also exits 1 on the stored record at `--err_tail_max=1e-27`.
3. D 10000 (the patched script reproduces a stored record): the stored record re-made from its stored inputs equals the
   stored one in every key (`compare`, 0 differ). Its mutation, the same re-make with `--kstar 13`, must differ (exit 1).
   The checker is also run on the stored D 10000 record at `--err_tail_max=3e-26`; its result is recorded as it comes.

## Results (2026-12-05 06:56 UTC)

`bash controls.sh <code at 10baf9e9> <raw checkout> <python 3.14 with mpmath, numpy> <site_A_d50k> <new dir>` exits 0 and
reports every output "same" as the stored copy (run 2026-12-05 06:55 UTC; the run takes about 1 s). Python 3.14.10,
mpmath 1.3.0, numpy 2.5.4, multidouble 5.1.0 (`~/venv-314`), and the far points' `hpkernel` (`~/Source/site_A_d50k`, hp 16166226),
which `form_s.py` and `octo_corrector.py` import; the record reads the state's Delta only.

The record (`direct_s.jsonl`) meets every bar. It equals the dry run in every key but `note`.

| Quantity | Value | What it is |
|---|---|---|
| Delta | 1.644101239472611795919200045109568503219 | the h19-fixed state's, 40 digits |
| F_final | 1.4800987727492544e-66 | od residual of that state |
| err_resid | 2.11518004488843e-25 | bound, first order at kfree 15 (gain 2.868015e33 x 2.619e-78, plus the re-converge's move of Delta, 2.11518e-25) |
| err_tail | 8.266609672625524e-27 | estimator: pending 1.51e-28 (h21, h23 held at the later log's first records) + geometric remainder 8.12e-27 from h17 (-2.490e-25) and h19 (-4.108e-26), ratio 0.165 |
| err_xcheck_* | none | no horizon, M, machine or kernel check was run for this point |
| err_steps, err_ks, err_kc, err_kt | 0.0 each | measured at D 300 and D 1000, as in every ladder record |
| err_arith | 1e-30 | measured at D 300 and D 1000 |
| err_sum | 2.197856141614685e-25 | 96% is err_resid; the sum has no err_xcheck term |

Per-harmonic changes: h13 -1.1573e-17, h15 -5.5177e-25 (ended at the Delta floor, released_by empty), h17 -2.48969e-25,
h19 -4.1075e-26. changes_beyond_kstar -2.90044e-25 is a measured value with no bound of its own.

Controls (each in `controls/`):

| Control | Result |
|---|---|
| C passes `check` (err_tail < 2e-26, F_final, Delta, err_resid, err_sum) | 6 of 6, exit 0 |
| C at `--err_tail_max=1e-27` | exit 1 (the bar fires) |
| 1. A, the tail alone, patched against unpatched | byte-identical (`cmp`); err_tail 2.4584e-25 in both |
| 2. B, the unpatched script on C's inputs | err_tail 8.2218e-26 and F_final 5.609e-49 (the h23 value, not h19's): `check` exits 1 on 3 of 6 |
| 3. D 10000 re-made from its stored inputs | 0 of 51 keys differ from the stored record |
| 3. same with `--kstar 13` | 2 keys differ (kstar, err_tail_basis), exit 1 |
| `check` on D 10000's stored record at 3e-26 | 6 of 6, exit 0: an old record, made by the unpatched script, passes the new check |

What the check shares with `ladder_record.py`: the definition of err_tail (pending dDelta of each release once, plus a
geometric remainder from the last two harmonics with a change) and the log format. It reads the logs and the record
again with its own code. It does not test that definition; D 10000's err_tail (2.24e-26) and this one are estimators.
