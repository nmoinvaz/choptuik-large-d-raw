# I1185f-dh370: export_delta_all.py's audited run on main bc8032ab, the extrapolate_fits probe, rebuilt float64 audit tables

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1185-pinned-r2` on main bc8032ab.

| folder | what |
|---|---|
| `runs/` | the audit runs behind the tables: every run of I1185e-dh370's `runs/` with `raw_export_delta_all` rerun on main bc8032ab (audited, `--verify`, exit 0, 7 s, 2541 of 2541 rows equal their sources, pinned raw tree built from raw 75cb96b8a with `hp/pinned_raw.sh`); `rerun.txt` is `rerun_log.txt` here |
| `probes/` | `extrap_reach.py` (solver/proof, the control of the EXCLUDE of extrapolate_fits for full_solves): `reach_full_solves.log` (exit 0, PASS), `reach_mutate_chain_dM.log` (`--check=chain_dM_table`, exit 1, FAIL as it must), `drv.py`, `items_base.json`, `items_0.5.json`, `w_0.5.log` (an earlier hand-made variant at 0.5) |
| `pilot/` | check_numbers.py under the audit at the branch head 574980fb (`pilot_a`), which the final rebuild reads |
| `rebuild/` | `rb9a` (tables with export_delta_all.py's run), `rb9b` (with the K 27 run too; the first and second commit), `final` (rebuild at the head with the fresh pilot, byte-equal to the committed files) |
| `checks/` | check_numbers.py, its selftest, the table builder's selftest and each of its 9 `--mutate` modes, the anchors selftest and check_la_sites.py at the head |
| `scripts/` | rebuild2.sh (items, build, byte comparison), run_prod2.sh (a spec line under float64_audit.py), run.sh (pilot and checks) |

The pinned raw tree is built with `bash hp/pinned_raw.sh <raw clone> <dest>` from raw origin/main 75cb96b8a (it holds
`I1177-win2/check256_records`, which the first pinned tree of #1185 lacked). The node run of amp_flint_par.py (K 27) is in I1185e-dh370.
