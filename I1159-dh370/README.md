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

## The cause of the divergence that the stand-ins left (2026-12-03)

Mac side: I1159-mac (MS, MW, MT, MT2 runs and `flint_probe_*_mac.txt`), same commands, python-flint 0.9.0, FLINT 3.6.0.

| step | file here | result |
|---|---|---|
| all four stand-ins, box | `SA_*`, `SN_*`; Mac `MS_*` | dh370 default == Nehalem at every record; Mac against dh370: 0 sources, 635 downstream; box JSON bit-identical (only timings differ) |
| whole `LohnerM2.step` and `qr_pivot` logged with exact arb state hashes (`--wrap`, `--dump`) | `W_box.*`, `DB_box.*`; Mac `MW_box.*` | the first step with equal input state and different output state is call 484 (a second at 564) |
| the repository calls inside step 484 (`--trace`) | `T_box.trace.tsv`, `T2_box.trace.tsv`; Mac `MT*`, `MT2*` | 2305 rows, same structure; `ctx.prec`/`ctx.cap` equal in every row; the first function with equal arguments and a different return value is `LegM.xi` (`certify_M_sys.py:220`), called by `apriori` with a wide ball `T = t0 + [0, h]` |
| `flint_probe.py` (exact arguments, six precisions) | `flint_probe_dh370.txt` | 133 lines identical on both platforms |
| `flint_probe.py --wide` | `flint_probe_wide_dh370.txt` | 437 of 1400 cases differ: arc `xi` 426, `sin` 4, `cos` 6, `acb exp` 1; real `exp`, `log`, `atan`, `sqrt`, `pow` of wide balls agree |
| `flint_probe.py --all` | `flint_probe_all_dh370.txt` | 322 of 6040 cases differ, 16 of 72 functions: `arb` `sin`, `cos`, `sin_cos`, `sin_pi`, `cos_pi`; `acb` `sin`, `cos`, `tan`, `cot`, `sin_pi`, `cos_pi`, `exp_pi_i`, `sinh`, `cosh`, `tanh`, `gamma`; nothing differs for exact balls or radius 1e-30 |
| `flint_probe.py --exact` (first version) | `flint_probe_exact_dh370.txt` | differs in about half of the blocks of doubles for all five functions at once and in no random block: the probe built its arguments with `10.0 ** x` (libm `pow`) |
| `flint_probe.py --exact` (fixed, `math.ldexp`) | `flint_probe_exact2_dh370.txt` | 800 blocks of 500 exact arguments (`sin`, `cos`, `exp`, `atan`, `log`; 128, 256, 320, 1024 bits) identical on both platforms |

The proposal for deterministic ball functions, with its measurements and controls, is on the issue (comment 7372414962).

## win2 (x86-64 Windows) against dh370 and the Mac

t5's I1159-win2 (1e609188): the four probes give 0 differing lines against dh370 in every mode (133, 801, 1401, 6041 lines) and
against the Mac 0 (plain, `--exact`) and 437 (`--wide`), 322 (`--all`). The two x86-64 builds agree; the Mac (arm64) differs for
sin, cos and the functions built on them with balls of radius 1e-5 and wider. Step 2's criteria are on the issue.

## P5, the end-to-end test (2026-12-03)

The stand-in audit with every source replaced: `numpy.linalg.qr`, `numpy.argsort`, `numpy.linalg.eig`, `math.acos` (FLINT stand-ins) and
`certify_M_sys:LegM.xi`, `certify_M_sys:LegM.__init__`, `lemma6_usys_M:UArc.xi`, `lemma6_usys_M:URay.__init__` (detla.cexp in place of arb's exp).

| run | runs compared | result |
|---|---|---|
| M = 1 box, SX (dh370) against MX (Mac), commit 3f00dcca | 6030 records, Krawczyk step, box JSON | **equal at every record, JSON identical** |
| row 11, SY (dh370) against MY (Mac), commit e7785df7 (STEPS=row) | 5088 records, row JSON | **equal at every record, JSON identical** |
| win2 WS against dh370 SA (stand-ins for qr, argsort, eig, acos only) | 6030 and 5088 records | equal at every record (x86-64 Windows and Linux agree) |
| controls: Mac MS against dh370 SA (no replacement of the legs) | box | first difference at seq 3349 |
| MX against SX on the row without the u-system stand-ins | row | 355 downstream records, first at seq 73 |
| LA against LN (eig left unreplaced) | box, row | the eig sources reappear and nothing else |

SY's log shows "box exit 1, krawczyk exit 1": those steps were skipped (STEPS=row); the script printed the status of the skipped test.
Fixed in commit 956504e0 (skipped steps say skipped).

## Step 3: the call sites behind la.py (2026-12-03, commit 8656b9ab)

dh370 runs of audit_1159.sh at 8656b9ab: F2 (flint, the default), N2 (`DETLA_LA=numpy`), P2 (flint, `DETLA_LA_PERTURB_QR=3`, box only), O2
(flint, `DETLA_LA_OFF=cexp`, box and row); earlier at a mid-state of the tree: L1 (numpy), F1 (flint). Mac MF, ML, MO and win2 WF are in
I1159-mac and I1159-win2.

| comparison (leaves of the JSON, timing aside) | box | row 11 | Krawczyk output |
|---|---|---|---|
| N2 (numpy) against the runs before the change (A) | 0 | 0 | equal (the recorded sha of fixed_point_M.py aside) |
| Mac MF (flint) against F2 | **0** | **0** | **equal** |
| win2 WF (flint) against F2 | **0** | (WF_runs not pushed; the 12 printed disc lines equal) | **equal** |
| control: Mac ML (numpy) against N2 | 807 | 24 | differs |
| control: Mac MO (cexp off) against O2 (cexp off) | 28 | 0 | (skipped) |
| control: Mac MO against F2 | 161 | 33 | |
| F2 (flint) against N2 (numpy) | 823 | 35 | |
| P2 (one ulp in a Q) against F2 | 0 (absorbed from step 6 on: P2's per-step state differs at steps 0 to 5) | | |

## Fixes for the independent review 7374707002 (2026-12-03, commit 3f185696, then one reasons-only commit)

dh370 F3 (flint) and N3 (`DETLA_LA=numpy`), box, Krawczyk and row 11 at 3f185696; Mac MF3, win2 WF3 (row) at the same commit;
`probe_tiny_dh370.txt` (flint_probe.py --tiny), with `probe_tiny_mac.txt` and `probe_tiny_win2.txt` in their folders; RC is the
row-11 control with `DETLA_LA_OFF=qr,norms,argsort,inv,solve,matmul` (Mac: MR2).

| comparison (leaves of the JSON, timing aside) | box | row 11 | Krawczyk output |
|---|---|---|---|
| Mac MF3 against dh370 F3 (flint) | 0 | 0 | equal |
| win2 WF3 against F3 | not run | 0 | not run |
| N3 (numpy, new commit) against N2 (numpy, old commit) | 1 (the recorded sha of fixed_point_M.py) | 0 | equal |
| N3 against the runs before step 3 (A) | 1 (the same sha) | 0 | equal |
| F3 against F2 (flint, old commit) | 116, all in the final bases Q, QV, QW (the enclosures are equal) | 0 | equal |
| row control, linear algebra off: dh370 RC against F2 | | 0 | |
| row control: Mac MR2 against RC, and against F2 | | 0 and 0 | |
| tiny-radius probe, Mac against dh370 | 10 of 280 lines (all at radius 1e-6 or 1e-5) | | |
| tiny-radius probe, win2 against dh370 | 0 of 280 lines | | |
