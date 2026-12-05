# I1185g-dh370: amp_flint_par.py K 29 node run under the float64 audit (finished, sigma bit-identical to the stored node)

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Code: main bc8032ab (`~/Source/choptuik-1185e-run`), nice 10, `--procs 6`, beside other jobs.

Run: `float64_audit.py amp_flint_par.py 0.99 29 1000 960 --procs 6 --fit phys --mf 6:12`, the node `scan29J1000/sigF_w0.9900_K29_J1000_p960.json`
(stored: 21132 s at procs 2). Estimate 6950 s at procs 6 (the K 27 ratio of 3.04), stop at 2 times: 13900 s.
Started 2026-12-05 14:43 UTC, exit 0 after 10860 s (1.56 times the estimate; the load of other jobs was 12 to 16).

| file | what |
|---|---|
| `amp_node/sigF_w0.9900_K29_J1000_p960.json` | the node file of this run (`.partial.json`: its checkpoint) |
| `runs/amp_node_w099_K29.{err,exit,json,log,out,time}` | the audit wrapper's files (`json`: 0 float64 sites audited, the solver is python-flint), `out` the run's log |
| `runs/specs.txt`, `runs/runs.txt` | the spec line and the run line |
| `cmp_node.py`, `cmp_node.txt` | the node file against the stored one, key by key |

Result (`cmp_node.txt`): `sigma_str` equal as strings at 15 of 15 orders, worst relative difference of sigma 0, `sigma_err` equal,
`J`, `K`, `f`, `fit`, `fit_step`, `mf`, `phys_prec`, `prec`, `sigma`, `sigma_rad`, `wf` equal. `fit_info` differs at 16 of 120
entries (k 23, 25, 27, 29; the quoted fit err at most 2.6e-31, some with another Mf): the stored file is from before #246 (64914d80) and
was made at procs 2. Three keys (`fit_S`, `fit_at_floor`, `fit_floor_log2`) are only in the new file. Time 10859 s against 21132 s stored
(products 1756 s, fit setup 39 s, fits 9038 s). The old code at K 29 was not run, so the `fit_info` differences are not traced to it.
