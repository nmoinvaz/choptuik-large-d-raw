# I1098-win2/ladder/D100000/record: D 100000's ladder record (direct_s.jsonl), with the k* bound before its re-converge

Made on the coordinator's Mac (single process, nice 10) from the raw files of win2's D 100000 run. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1098. Code: choptuik-large-d main 4c175b8c (`hp/ladder_record.py`,
`hp/ladder_record_check.py`).

## What it holds

- `direct_s.jsonl`: one `ladder_record.py` row for D 100000. Its state is the tail's final state,
  `release_ls_h23_D100000.0000.npz` (copied here), from `../tail_r2/`. The logs are `../tail/release_ls.jsonl`
  and `../tail_r2/release_ls.jsonl`, in that order, and `--start` is `../tail/h13_M48_ph.npz`.
- `kstar_before.json`: `../kstar_r/kstar.json` as the k* rerun wrote it at 13:39 UTC, before its re-converge (that
  file is rewritten when the re-converge ends).
- `make_record.sh`: blob-checks the inputs, makes the record and runs the checker; `check.log`, `record.log`.

err_resid is the k* stage's bound before its re-converge: gain 3.851076e34 (`../kstar/gain.log`) x the |F| of h15's
Delta-floor record, 6.0247e-58, = 2.3202e-23 (`--gain`, `--F_kstar`). The tail's h15 was not released: it ended at
release_ls's Delta floor at outer 1, with a pending dDelta of -2.21e-23 (`../kstar_r/README.md`).

## Checks

`bash make_record.sh <checkout> <raw>/I1098-win2/ladder/D100000 <python> <new dir>` remade the record in a new directory
and printed "same" (every key equal to the stored one). The checker, at its default err_tail bar of 2e-26
(`check.log`, exit 1):

| check | result |
|---|---|
| err_tail bar | FAIL: 1.2830e-24 against 2e-26 |
| err_tail recomputed from the logs | pass: 1.282995e-24 = pending 5.4381e-26 + remainder 1.2286e-24 |
| F_final against h23's last record | pass: 1.472132e-67 |
| Delta against the last accepted step | pass: 1.643997495140069416806709667938901419842 |
| err_sum against the sum of its terms | pass: 2.448462e-23 |

The err_tail bar's failure has a known source: its geometric remainder is taken from the changes of h15 (-2.187e-24)
and h17 (+1.136e-24, r 0.52), and both are moves at h15's Delta floor, the same floor that sets err_resid. So the
record's err_sum, 2.45e-23, is set by h15's floor. `../kstar_r` re-converges the k* system to tell whether the
floor's pending step is the system's own move. If it passes, this record is remade with its `kstar.json`.

## Replaced, 2026-12-21

The k* rerun ended (`../kstar_r/`, raw d5bc6f649), and `direct_s.jsonl` is now the record remade with its `kstar.json`
(`../record_r/`, where its make script, logs and README are). Its err_resid is 1.1854e-24 and its err_sum 2.4684e-24,
for the same Delta. The record described above is kept as `direct_s_before_kstar_r.jsonl`. `make_record.sh` here
remakes that earlier record, so it now prints "DIFFERS" against `direct_s.jsonl`.

## Replaced again, 2026-12-21

`direct_s.jsonl` is now `../record_r2/`'s record, which takes h15's change to the k* re-converge's Delta and h17's
from it (-1.0014e-24 and -4.926e-26, in place of the floor's -2.187e-24 and +1.136e-24). Its err_tail is 5.693e-26
and its err_sum 1.2423e-24, for the same Delta; the checker's err_tail bar still fails, now by h19-h23's steps not taken
(5.44e-26) alone. `../record_r/`'s record is kept as `direct_s_before_record_r2.jsonl`.
