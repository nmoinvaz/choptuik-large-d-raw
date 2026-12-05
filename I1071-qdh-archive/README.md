# I1071-qdh-archive: the 78 log files that only the quad-double horizon branches held (T52 to T71, Mac)

Machine: mac (the runs T52 to T71 of 2026-10-25 and 10-26); copied from the tags on dh170 (Linux x86-64).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1071. Date of the copy: 5 Dec 2026 (UTC).

Source: the tags `archive/claude-qd-mac-on-main` (b7fa1eb2) and `archive/wip-t101-mac` (0129a65a) of the code repository.
Every file below is in the first tag, under its path in `hp/data/`, which this folder keeps (`hp/data/...`). The other 570
data files that the branches added are already in this repository, byte for byte (T73 holds 518 of them). Each file
here is byte-identical to its blob at the tag (`git hash-object`, 0 mismatches).

`MANIFEST.tsv` has one row per file: the path, the commit that added it, the commit that last changed it (the one whose
content is here; 13 files were changed once after they were added), the first 10 characters of its blob and its size.

| folder under `hp/data/` | files | commits (last change) | what |
|---|---|---|---|
| `qdh/` | 20 | a68b7500 (T52), f1235f82 (T53), 4a00651a (T55), b8a02996 (T62), c364b79a (T63), 9291d57b (T65) | build, `cargo test`, `ref` and `scaled` comparison logs of the multidouble switches, and the `qdh_check` and `qdh_diag` logs |
| `large_d/` (top level) | 9 | a68b7500, c7c0226e (T56), c2906d47 (T60), 0c653aa6 (T59), 9a394bd9 (T57) | `qdh_check`, `qdh_diag`, `qdh_delta_check` (versions 1 and 2), `qdh_delta_diag` and `qdh_corrector_test` records |
| `large_d/t64/` | 6 | b3ad5dc3 | the pinned large-D pilot from D 67.7224 and its control |
| `large_d/t67/` | 15 | ceb2acb0, 9bbb38ee | Levenberg-Marquardt with the pin and the quad-double horizon (the first run and its rerun) |
| `large_d/t69/` | 18 | ab3a74c8, c1d7f6ce, b05a09f5 | `predictor_diag.py`: each predictor's seed residual, the tangents and their controls, the Hermite seeds |
| `large_d/t71/` | 10 | 45897735, 90f71c3c | `corrector_diag.py` from T67's failed seed, and the `--pin_from` smoke runs |

The scripts that wrote these files (`qdh_check.py`, `qdh_diag.py`, `qdh_delta_check.py`, `qdh_delta_diag.py`,
`qdh_corrector_test.py`, `predictor_diag.py`, `corrector_diag.py`, `scan_hp.py --qdh`) are at the tag
`archive/claude-qd-mac-on-main`.
