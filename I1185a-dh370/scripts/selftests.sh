#!/bin/bash
cd ~/Source/choptuik-1185a/solver/proof; PY=~/Source/venv-1169/bin/python; K=~/Source/i1185a-dh370-work/k1
echo "== audit"; nice -n 10 $PY float64_audit.py --selftest 2>&1 | tail -1
for m in ufunc math poly fft linalg scipy_linalg fit blas reduce tol rewrite stage anchor; do nice -n 10 $PY float64_audit.py --selftest --mutate=$m > $K/fa_$m.txt 2>&1; echo "audit --mutate=$m exit $?"; done
echo "== table"; nice -n 10 $PY float64_audit_table.py --selftest 2>&1 | tail -1
for m in margin exclude notrun transcription resolved stages anchors; do nice -n 10 $PY float64_audit_table.py --selftest --mutate=$m > $K/fat_$m.txt 2>&1; echo "table --mutate=$m exit $?"; done
echo "== stages"; nice -n 10 $PY float64_audit_stages.py --selftest 2>&1 | tail -1
echo "== anchors"; nice -n 10 $PY float64_audit_anchors.py --selftest 2>&1 | tail -1
for m in resolve guard stale; do nice -n 10 $PY float64_audit_anchors.py --selftest --mutate=$m > $K/faa_$m.txt 2>&1; echo "anchors --mutate=$m exit $?"; done
echo SELFTESTS DONE
