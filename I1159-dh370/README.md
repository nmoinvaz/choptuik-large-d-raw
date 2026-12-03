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

## Cross-platform, stand-ins and round 2 (2026-12-03)

Mac side: raw I1159-mac (d1054325c), macOS 27 arm64, Accelerate, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0, tool commit 3740f4d0.
Stand-ins (`--standin=`, commit 53273f7e): FLINT at 212 bits, `float()` to nearest, for `numpy.linalg.qr` (Gram-Schmidt with one
reorthogonalization), `numpy.argsort` (stable), `numpy.linalg.eig` (the Perron eigenpair of a positive matrix by power iteration on
midpoints) and `math.acos`. Round 2 (`audit_1159_r2.sh`, commit 1aee23f6): `fixed_point_M.py --check-m1`, `certify_M2.py diag1`,
`d2check`, `chart`, on stored inputs.

| comparison | box (6030 records) | row 11 (5088) |
|---|---|---|
| A (dh370) against M (Mac) | 4 equal, 6 sources: `eig` x3, `argsort` x2, `qr` x1; first differing record seq 0 is the first `eig` | 16 equal, 26 sources: `eig` x24, `qr` x2; first at seq 12, an `eig` |
| A against N (Nehalem) | 6 sources: `eig` x3, `qr` x3 | 26 sources: `eig` x24, `qr` x2 |
| A against B (default twice) | identical | identical |
| SA against SN (all four stand-ins, default and Nehalem) | identical at every record, box JSON and row 11 JSON identical | identical |
| LA against LN (stand-ins for qr, argsort, acos, not eig) | 6021 equal, 3 sources, all `eig` | 5016 equal, 24 sources, all `eig` |

Round 2 on dh370 (`R`, `R2` default twice, `RN` Nehalem): R against R2 identical in all four commands; R against RN: `fixed_point.py:275 eig`
(6 calls) and `fixed_point_M.py:205 eig` (5 calls) are sources; `diag1` (`inv`, `einsum`, `abs`), `d2check` (`abs`) and `chart`
(`solve`) agree at every record.
