# I1159-dh370: audit of the platform-dependent float calls on the M = 1 certificate and one 6b1 row (#1159, step 1)

Machine: dh370 (Fedora Linux, i7-8700, shared with other projects). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Runner t5r, worktree choptuik-oldtasks-1159, branch wip/1159-detla. Tool: solver/proof/detla_audit.py (commit in the issue's comments).
python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4, Python 3.14, nice 10, one BLAS thread, at most four processes.
Chains: A (default), B (default, repeat), N (OPENBLAS_CORETYPE=Nehalem), U (no logger), X (--perturb=qr:3). Each logged chain:
M = 1 box (certify_M2.py box 1), its Krawczyk step, and row 11 of the M = 3 covering from the stored ray.json. Scripts: run_audit.sh.

## Results (2026-12-03, all as expected)

Tool commits on wip/1159-detla: 45bbf308 (the runs below), 3740f4d0 (adds `inventory` and `audit_1159.sh`; the logging code is unchanged,
chain S ran the script and reproduces chain A's logs byte for byte).

| criterion | result |
|---|---|
| P1 logging changes nothing | `A_box.json` equals the unlogged `U_box.json` in every leaf, timing aside; the row 11 JSON and the Krawczyk output are equal too. Control: `--perturb=qr:3` (chain X) changes 312 leaves of the box JSON |
| P2 determinism | A and B logs are byte-identical: 6030 records (box), 5088 (row 11), none (Krawczyk makes no numpy call) |
| P3 coverage | wrappers and monitoring agree: 0 unwrapped sites in both runs. Control: `--drop=numpy.linalg.qr` (D_row) reports `validated_int.py:281` unwrapped. Operator sites in functions that ran: arb or int powers, except `lemma6b1_cover_M.py:622` (`rho ** -0.5`, the print-only `design` command); no `@` |
| P4 sensitivity | A against N (`OPENBLAS_CORETYPE=Nehalem`): box, first source `fixed_point_M.py:205 perron np.linalg.eig` (seq 0, 3 calls), then `validated_int.py:281 qr_pivot np.linalg.qr` (3 calls with equal inputs); row 11: `lemma6b1_disc.py:109 perron_weights np.linalg.eig` (24 calls), `qr` (2 calls). Control: A against B, no source |

Sites the two runs reach (all wrapped): `fixed_point_M.py:205,207 perron` (`np.linalg.eig`, complex `np.abs`),
`lemma6b1_disc.py:109,111 perron_weights` (the same), `validated_int.py:277,280,281 qr_pivot` (`np.linalg.norm`, `np.argsort`,
`np.linalg.qr`), `lemma6b1_cover_M.py:161 design` (`math.acos`). `inventory.tsv`: the static inventory of the entry scripts'
import closure, with the sites these runs exercised marked `ran`.
