# I361-box-low-review-sprite: logs, records and samples of the review of the second certificate on e in [1/2000, 9/2500]

Machine: a Fly sprite (x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0), for the coordinator t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/361. Branch `wip/i361-box-lower-review` of choptuik-large-d, made from
76b82bd53; the review is `proof/A_all_box_low_review.md`. The records and centres reviewed are in folder
`I361-box-lower-macm3` of this repository (commit 39377f3ad) and `I361-box-second-macm3` (commit 843bd052c).

| folder or file | what |
|---|---|
| `forecast.md` | the forecasts made before the runs and their scores |
| `parts.txt` | the `--parts` string of the covers, with this sprite's paths |
| `samples/sample_*.json`, `logs/sample_*.log` | `nk_box_low_check.py sample` at four values of e, none a node; `sample_mut_*` the four mutations (each exits 1) |
| `records/rerun_r2b`, `records/rerun2_r2b` | interval 16 of 17 of range 2b (largest Z) made again by `nk_box_low_lean.py`, on 8 and on 4 BLAS threads |
| `records/rerun_r1` | interval 6 of 7 of range 1 made again; `records/small_orig`, `small_lean`: a small block (J = 12) by the program and by the lean wrapper |
| `logs/compare_*.log` | `nk_box_low_check.py compare` of those records with the raw ones |
| `logs/rerun*.log` | the runs, with the peak resident set (3.70 GB and 4.62 GB) |
| `covers`, `logs/cover_*.log` | the covers of the stored records, their mutations, perturbed centres (`pert_*`) and records left out or moved (`e_*`), by the program (`theirs`) and by `nk_box_low_check.py cover` (`mine`) |
| `logs/fault_*.log`, `logs/faults_all.log` | `nk_box_low_faults.py`, one planted fault per file |
| `logs/delta_*.log`, `logs/table_*.log`, `logs/selftest*.log` | the stored Delta, the tables of section 14 against the CSV, the self test |

The perturbed centres are made up by `nk_box_low_check.py perturb` (not kept: 3.9 MB each, reproducible). The inverses of the
blocks cached by `--cache` (160 MB each) are not kept.
