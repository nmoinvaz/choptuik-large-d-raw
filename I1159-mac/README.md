# I1159-mac: the #1159 step-1 audit's Mac side (logged M = 1 box, Krawczyk and 6b1 row 11 runs)

Machine: this Mac (coordinator's, Apple silicon, macOS, Accelerate BLAS), Python 3.14 with python-flint 0.9.0 and FLINT
3.6.0 (`versions.txt`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Command, from `solver/proof/` of choptuik-large-d at 3740f4d0 (branch wip/1159-detla), 2026-12-03 07:10–07:21 UTC:
`PY=~/venv-314/bin/python bash audit_1159.sh <raw>/I1159-mac M`. All three runs exit 0.

Compared with `I1159-dh370/A_*.log.tsv` by `detla_audit.py compare`: box, first differing record seq 0 at
fixed_point_M.py:205 (numpy.linalg.eig, inputs equal, outputs differ), sources eig (3 calls), validated_int.py:280
argsort (2) and :281 qr (1); kr, the logs agree at every record; row, 5088 records, 26 sources (lemma6b1_disc.py:109
eig, 24 calls; validated_int.py:281 qr, 2), 5046 downstream.
