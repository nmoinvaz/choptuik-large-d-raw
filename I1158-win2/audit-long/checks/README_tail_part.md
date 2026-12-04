
## Slips, kept in the folder (nothing was loosened to pass)

| what | effect | kept as |
|---|---|---|
| `--timeout` default of the runner is 1800 s and it caps every unit's own limit (`min(timeout, limit)`) | the two mutated boxes were killed at 1800 s (exit 124) in the first batch; rerun with `--timeout=86400` at main (03:06 to 03:52), a unit's own cap is now what applies | `results_old/superseded/*timeout_1800_default_cap*` |
| `b3_outer_M.py 3 100` without `--prec=512` (its default is 400) | 3598 of 10810 leaves differ; with `--prec=512`, the stored JSON's precision, bit-identical | `results_old/superseded/*prec400_default*` |
| the first launch of the old-code control used the default timeout | killed by exact pid, relaunched | `results_old/superseded/old_control__killed_at_start_timeout_cap.out` |
| the first `control_compare.py` run had no `AUDIT_CHECKOUT` | the import of `step5_compare` failed; rerun with `tools/run_control_compare.sh` | `checks/control_compare__first_try_no_env.out`, `checks/exit_codes__first_try.txt` |
| `DETLA_LA_PERTURB_QR=1` | changes nothing in the output of the certified ray (the first `qr` call does not reach it); N = 50 fires | `perturb_ctl_N1_no_effect/`, `perturb_N1.out` |
| `merge_classify.sh` had an `rm -rf` of its work area | replaced by `mv` to a dated name before the last run | `tools/merge_classify.sh` |

## Time

The units ran 2 to 23 min, the two mutated chains 36 to 46 min, beside the D 100000 tail (commit headroom 74.8 GB at the lowest, no alert).
dh370 skipped them as "over 30 min" from the stored `sec` fields, which are inflated: the pilot `xi0.2` stored 3014 s here took 170 to
190 s; the certified cover ray stored 1100 s took 150 s (F3 on Fedora: 283 s).

## Proposed text (nothing edited)

`proposed_classify_notes.txt`: entries for `NOTES` of `classify.py`, the command of `b3_outer_M3_K100` (`--prec=512`), and the
case-sensitivity fix of its two `fnmatch` calls. README.md and the papers are not touched; no number of them depends on these files.

## Layout

```
audit-long/
  README.md  findings_table.md  proposed_classify_notes.txt
  results/ new/                   the first batch at main (flint), with rcs.txt of each unit (new/<id>/keep__rcs.txt)
  old_4d24b2c6/{results,new}      the same units at 4d24b2c6 (D:\choptuik-i1158o), work copy D:\choptuik-i1158-audit-work-old
  la_numpy_main/{results,new}     main with DETLA_LA=numpy
  perturb_ctl/ perturb_ctl_N1_no_effect/   the one-ulp control of the F3 comparison
  merge_base/ merge_full/         classify.py alone / with the 34 rows (audit_new.tsv, audit_long_rows.tsv, audit_changed_rows.txt)
  checks/                         control_compare, check_numbers/check_links outputs, three_way.tsv, box_align.txt, b3 structural control
  validation/                     the port check and the planted controls
  results_old/superseded/         the slips above
  tools/                          runner port (audit_run_win.py), units_w.py, control_compare.py, three_way.py, box_align.py, run_*.sh
```
