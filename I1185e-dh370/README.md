# I1185e-dh370: pinned raw tree run of export_delta_all.py under the float64 audit, rebuilt tables, amp_flint_par.py pricing and K 27 run

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1185-pinned` on main a65a488c.

| folder | what |
|---|---|
| `runs/` | the audit runs behind the tables (specs.txt, NAME.{json,log,out,err,exit,time}): every run of I1185d-dh370's runs7 plus `raw_export_delta_all` (audited, `--verify`, exit 0, 8 s, 2541 of 2541 rows equal their sources) and `amp_node_w099_K27` (audited, exit 0, 4611 s); the spec line of the node run names `@RAW@/I1185e-dh370/amp_node/...`, it ran with that path under `/home/nathan/Source/raw-run-1185e` |
| `pilot/` | check_numbers.py under the audit (pilot_1185e), `second/` a second pilot (pilot_1185e2, the one the rebuilds read) |
| `rebuild/` | rb7c (tables after export_delta_all.py's run, second rebuild byte-equal), rb8b and rb8c (tables after the K 27 run, byte-equal; the committed files) |
| `checks/` | the checks after export_delta_all.py's run (check_numbers 2536 of 2536, selftests; each `--mutate` fails as it must); `checks8/` the same after the K 27 run |
| `probes/` | polyfit_reach.py: the 124 chain_fit rows' err with `extrapolate_fits`' coefficients as they are (base), scaled by 1 + 1e-9 (pert) and switched off (off) |
| `amp_pilot/` | K 15 pilots of amp_flint_par.py at procs 2 and 6 (wf 0.99, J 1000, 960 bits, `--fit phys --mf 6:12`): 984 s and 577 s, outputs equal bit for bit apart from timing |
| `amp_test/` | the K 5 test of the audit with spawn workers (0 calls audited, exit 0, 54 s) |
| `amp_node/` | the node file `sigF_w0.9900_K27_J1000_p960.json` of the K 27 run, and its partial snapshot |
| `scripts/` | run_prod2.sh (a line of specs.txt under float64_audit.py), summ.py, run_amp_pilots.sh, stage_raw.sh, cmp_node.py (node file against the stored one) |

The pinned raw tree is built with `bash hp/pinned_raw.sh <raw clone> <dest>` (about 2.0 GB).
