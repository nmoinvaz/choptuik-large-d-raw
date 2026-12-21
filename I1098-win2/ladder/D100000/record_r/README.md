# I1098-win2/ladder/D100000/record_r: D 100000's ladder record with the k* bound after its re-converge

Made on the coordinator's Mac (single process, nice 10) from the raw files of win2's D 100000 run. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1098. Code: choptuik-large-d main 495efa0c (`hp/ladder_record.py`,
`hp/ladder_record_check.py`). Its `direct_s.jsonl` is copied to `../record/direct_s.jsonl`, which the Delta tables
read; `../record/direct_s_before_kstar_r.jsonl` keeps the record made from the bound before the re-converge.

## What it holds

- `direct_s.jsonl`: one `ladder_record.py` row for D 100000, from the same state, logs and start as `../record/`, with
  `--kstar_json ../kstar_r/kstar.json` (raw d5bc6f649) in place of `--F_kstar`.
- `make_record.sh`: `../record/make_record.sh` with that change; it blob-checks the inputs, makes the record and runs the
  checker. `check.log`, `record.log`.

The k* rerun (`../kstar_r/`) re-converged the harmonic-15 system from |F| 6.025e-58 to 4.224e-74, and moved Delta by
+1.185e-24. That is under the 2.2e-24 bar fixed before the run, and not the pending -2.21e-23 of the tail's h15 floor
record. err_resid is now gain 3.851076e34 x 4.224e-74 plus |shift| 1.185e-24, = 1.185e-24 (it was 2.3202e-23).

| field | `../record/` | here |
|---|---|---|
| Delta | 1.643997495140069416806709667938901419842 | the same |
| err_resid | 2.3202e-23 | 1.1854e-24 |
| err_tail | 1.2830e-24 | the same |
| err_sum | 2.4485e-23 | 2.4684e-24 |

## Checks

`bash make_record.sh <checkout> <raw>/I1098-win2/ladder/D100000 <python> <dir>` (`check.log`, exit 1): 5 of 6 pass.
The one failure is the same as `../record/`'s and has the same known source. The err_tail bar of 2e-26 fails at
1.2830e-24, because its geometric remainder is taken from h15's and h17's moves at h15's Delta floor
(`../record/README.md`). err_tail is an estimator. It is now the larger of the record's two terms.

| check | result |
|---|---|
| err_tail bar | FAIL: 1.2830e-24 against 2e-26 |
| err_tail recomputed from the logs | pass: 1.282995e-24 |
| F_final against h23's last record | pass: 1.472132e-67 |
| Delta against the last accepted step | pass |
| err_resid against kstar.json | pass: 1.185415e-24 |
| err_sum against the sum of its terms | pass: 2.468411e-24 |
