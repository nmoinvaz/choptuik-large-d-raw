# I1159-mac: the #1159 step-1 audit's Mac side (logged M = 1 box, Krawczyk and 6b1 row 11 runs)

Machine: this Mac (coordinator's, Apple silicon, macOS, Accelerate BLAS), Python 3.14 with python-flint 0.9.0 and FLINT
3.6.0 (`versions.txt`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Command, from `solver/proof/` of choptuik-large-d at 3740f4d0 (branch wip/1159-detla), 2026-12-03 07:10–07:21 UTC:
`PY=~/venv-314/bin/python bash audit_1159.sh <raw>/I1159-mac M`. All three runs exit 0.

Compared with `I1159-dh370/A_*.log.tsv` by `detla_audit.py compare`: box, first differing record seq 0 at
fixed_point_M.py:205 (numpy.linalg.eig, inputs equal, outputs differ), sources eig (3 calls), validated_int.py:280
argsort (2) and :281 qr (1); kr, the logs agree at every record; row, 5088 records, 26 sources (lemma6b1_disc.py:109
eig, 24 calls; validated_int.py:281 qr, 2), 5046 downstream.

## Second Mac run (2026-12-03 07:48–07:54 UTC, commit 1aee23f6)

`STANDIN=numpy.linalg.qr,numpy.argsort,numpy.linalg.eig,math.acos bash audit_1159.sh <raw>/I1159-mac MS` and
`bash audit_1159_r2.sh <raw>/I1159-mac MR`; every run exits 0. Compared with I1159-dh370's SA_* and R_*:

- box: 6030 records, 0 sources, 635 downstream; first differing record seq 3349, validated_int.py:280 argsort with
  inputs that differ (outputs equal). row: 5088 records, 0 sources, 355 downstream; first at seq 73, the same argsort.
  kr: the logs agree at every record. With the stand-ins no logged call is a source, but an upstream value still
  differs, through a call the audit does not log.
- R round (stored inputs, no stand-ins): chart3, source certify_M2.py:614 solve (2 calls); diag1, source
  certify_M2.py:678 inv (1); fpm1, sources fixed_point.py:275 eig (6) and fixed_point_M.py:205 eig (5); d2check, the
  logs agree at every record.

## Third Mac run (2026-12-03 08:05–08:08 UTC, commit 048e30db)

`bash audit_1159_w.sh <raw>/I1159-mac MW`: the box run with LohnerM2.step's whole arb state hashed at each step and
qr_pivot's raw arguments (`MW_box.dump.tsv`), exit 0. For the dh370 counterpart and the comparison see #1159.

## Fourth Mac run (2026-12-03, commit 9bd0a34c)

`bash audit_1159_t.sh <raw>/I1159-mac MT 484`: the repository calls inside LohnerM2.step call #484 traced with exact hashes (`MT_*`). For the comparison with dh370 see #1159.

## FLINT probe (2026-12-03, commit cd282938)

`python3 solver/proof/flint_probe.py > flint_probe_mac.txt`: arb and acb functions (exp, sin, cos and others) at several precisions, printed exactly. For the diff with dh370 see #1159.

## Fifth Mac run (2026-12-03, commit 07e219dc)

`bash audit_1159_t.sh <raw>/I1159-mac MT2 484`: step 484 traced again with ctx.prec and ctx.cap per row (`MT2_*`).

## FLINT probe of wide balls (2026-12-03, commit eda7c04a)

`python3 solver/proof/flint_probe.py --wide > flint_probe_wide_mac.txt`.

## FLINT probe of every function (2026-12-03, commit 9c6cece8)

`python3 solver/proof/flint_probe.py --all > flint_probe_all_mac.txt`.

## FLINT probe of exact arguments (2026-12-03, commit 91ae414e)

`python3 solver/proof/flint_probe.py --exact > flint_probe_exact_mac.txt`.

## FLINT probe of exact arguments, rerun (2026-12-03, commit 481e2ab8)

The first exact probe built its double arguments with a libm pow, which differs between platforms; this rerun builds them with ldexp. `flint_probe_exact2_mac.txt`.

## End-to-end stand-in run (2026-12-03 08:4x–08:54 UTC, commit 3f00dcca)

`STANDIN=numpy.linalg.qr,numpy.argsort,numpy.linalg.eig,math.acos,certify_M_sys:LegM.xi,certify_M_sys:LegM.__init__ bash audit_1159.sh <raw>/I1159-mac MX`: LegM.xi and LegM.__init__ through detla.cexp; box, krawczyk and row 11 exit 0. Compared with I1159-dh370/SX_* on #1159.

## Row-only stand-in run with the covering arcs through detla (2026-12-03, commit e7785df7)

`STEPS=row STANDIN=...,lemma6_usys_M:UArc.xi,lemma6_usys_M:URay.__init__ bash audit_1159.sh <raw>/I1159-mac MY`. Compared with I1159-dh370/SY_* on #1159.

## Step 3 runs (2026-12-03, commit 8656b9ab)

MF (`bash audit_1159.sh <raw>/I1159-mac MF`, la=flint default, 09:2x–09:26 UTC), ML (`DETLA_LA=numpy`, to 09:30), MO (`DETLA_LA_OFF=cexp STEPS=box row`, to 09:36); every step exits 0 (MO skips krawczyk). Compared with I1159-dh370 F2, N2, O2 on #1159.

## Row control and the review fixes (2026-12-03)

MR2 at 8656b9ab: `DETLA_LA_OFF=qr,norms,argsort,inv,solve,matmul STEPS=row bash audit_1159.sh <raw>/I1159-mac MR2`, exit 0 (09:41 UTC); compare with I1159-dh370/RC_*. At 3f185696: `flint_probe.py --tiny > probe_tiny_mac.txt` (exit 0) and the design tables' hash (`design_hash_mac.txt`, 758d0deb283947a8, equal to dh370 and win2).

MF3 at 3f185696 (flint, after the review fixes): box, krawczyk and row 11 exit 0 (to 10:31 UTC).
