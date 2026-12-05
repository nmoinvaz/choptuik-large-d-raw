# I1177-win2/step3/item8: the chain_fit rows of D 216.13 to 245.14 take the ladder fit's value (branch wip/i1177-fit216)

`d216_246.*`: predict.py of main, the 36 D of the chain rows from 216.13125 to 245.1366177558899, 40 seeds, `--shift_record=250` (all 36 coverage checks pass, controls fire, exit 0; E 2.9e-19 to 4.07e-18).
Gate logs: `cn_216_*` (check_numbers with the README and paper edited on copies and data/float64_audit.csv rebuilt in the working tree for the gate only; the committed file is main's, left for dh370), `mut9_summary.log`
(all 37 `export_delta_all --verify --mutate=` controls: rc 1 except chain, projector, qd_neighbours, one_sided, which exit 2 (no rows of their kind) on main too), `errc216.log`, `verify_216.log`, `jsc216*.log`, `cmp_readers_216.py`.
README and paper diff: `../readme_fit216.diff`.
