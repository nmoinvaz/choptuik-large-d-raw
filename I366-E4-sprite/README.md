# I366-E4-sprite: second reader of chain E4, two levers on its threshold, and chain E7 (#366)

Machine: Fly sprite (x86-64 Linux, 8 cores), for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366 (the task "second reader of
Theorem B(1)'s lowest chain (E4), and what sets its threshold"). Branch `wip/i366-e4-review` from 2afa13e05; write-up `proof/B1_ustar_E4_review.md`.

- `chain_e4/`   my rerun of `b1_ustar_chain.sh` at E4 (u* 0.01359556, L0 63.7), records, logs, `done.txt`, 18:15 to 19:10 UTC; `chain.stdout.log`
- `h8rerun/`    B8 scan and (H8) at L0 63.7, zb 0.0089, equal to `h8_E4_from_coordinator.json`
- `M/`          `b1_ustar_M_second.py` and `b1_ustar_M_rev.py` at E4 (first run there), `j1_inputs.py` at E4
- `check/`      `b1_ustar_E4_check.py` on the coordinator's records (`check_rawE4`), on mine (`check_myE4`), the five mutations (`ctl_check_*.log`), E7
- `lev/`        the levers: per-cell constants (`cells_*.json`), flows (`flow_*`, `flowchain_*`), B7 (`jump_*`, `ift_*`), the split of the flow sum (`flow_split_*`),
                the tight-ball runs (`tight_path.json`, `flow_tight*`), scratch scripts and logs (`eta_scale`, `kscan`, `series_tail`), `run_*.sh`
- `E7/`         chain E7 (`chain/`: records, logs, `done.txt`), `b5_bounds_tight.py` and `.diff` (the one-line change of lemma S's ball), `chain_E7.sh`, B8 at 62.5,
                (M) and `j1_inputs` at E7
- `patches/`    `git format-patch 2afa13e05..HEAD`;  `REPORT.md`, `forecast.md`, `start.txt`, `cmp_chain.py`
