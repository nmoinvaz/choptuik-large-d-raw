#!/bin/bash
# final.sh: at the committed head, a fresh pilot and a second rebuild byte-compared with the committed files, then the checks
T=/home/nathan/Source/choptuik-1191; PY=/home/nathan/Source/venv-1169/bin/python
K=/home/nathan/Source/i1191-dh370-work/k8; RD=/home/nathan/Source/i1191-raw-stage/I1191-dh370/audit/runs3
cd $T
git rev-parse --short HEAD
nice -n 10 $PY $T/solver/proof/float64_audit.py --json=$K/pilot3.json check_numbers.py > $K/pilot3.log 2>&1; echo "pilot3 exit $?"; tail -1 $K/pilot3.log
cmp $K/pilot1.json $K/pilot3.json && echo "pilot3 equals pilot1"
bash $K/../k6/rebuild2.sh $T $RD $K/pilot3.json $K/rb3 > $K/rb3.log 2>&1; tail -2 $K/rb3.log
cmp $K/rb3/float64_audit.csv $T/data/float64_audit.csv && cmp $K/rb3/float64_audit_runs.csv $T/data/float64_audit_runs.csv && echo "SECOND REBUILD: both files byte for byte"
nice -n 10 $PY check_numbers.py > $K/cn_rebuild.log 2>&1; echo "check_numbers exit $?"; tail -1 $K/cn_rebuild.log
nice -n 10 $PY check_numbers.py --selftest > $K/cn_selftest_rebuild.log 2>&1; echo "selftest exit $?"; tail -2 $K/cn_selftest_rebuild.log
nice -n 10 $PY solver/proof/float64_audit_table.py --selftest > $K/table_selftest.log 2>&1; echo "table selftest exit $?"; tail -1 $K/table_selftest.log
nice -n 10 $PY solver/proof/check_la_sites.py > $K/la_sites.log 2>&1; echo "la_sites exit $?"; tail -1 $K/la_sites.log
echo FINAL DONE
