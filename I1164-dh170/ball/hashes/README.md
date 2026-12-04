# I1164-dh170/ball/hashes: SHA-256 of every output of the seven routed chains (la flint mode), dh170

Machine: dh170 (x86-64 Linux, python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0). Only this machine was run.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164. Script: `solver/proof/la_chain_hashes.py`, branch `wip/i1164`,
commit ba21dfd4 (the full run used the same file, uncommitted, with the tree at b183eaf8; ba21dfd4 adds only that file).

| file | what |
|---|---|
| `hashes_dh170.txt` | full run, 24 commands, `--procs=7`, 863 s wall; the `ALL` line hashes the lines above it |
| `hashes_dh170.time.txt` | its stderr (wall time) |
| `rerun_ABE_ba21dfd4.txt` | chains A, B, E again at ba21dfd4 (`--procs=3`, 263 s): its 20 lines equal the same lines of the full run |
| `control.out` | `--control`: five commands in numpy and flint mode with and without `DETLA_LA_PERTURB_BALL`; numpy changes, flint does not |
| `b5_label_{stored,flint,numpy_dh170}.json` | A.1's `!=stored`: see below |

A.1 `b5_label.json` is `!=stored`. Its two bound fields differ from the stored file in the last digits, the rest is equal:
`lemmaS_lip` 0.9519359916209678 (stored), ...664 (numpy mode, dh170), ...661 (flint mode); `flat_Lambda` ...793 (stored), ...793
(numpy), ...795 (flint). Both are `.upper()` of arb balls. The stored file therefore is not what numpy mode gives on dh170 either.
b5_jump (A.3 to A.5) and b7_ift read it and are `=stored` with the flint output in place.
