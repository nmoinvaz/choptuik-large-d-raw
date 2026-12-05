#!/bin/bash
# final.sh: at the committed head, a fresh pilot and a second rebuild byte-compared with the committed files
T=/home/nathan/Source/choptuik-1185a; PY=/home/nathan/Source/venv-1169/bin/python
K=/home/nathan/Source/i1185a-dh370-work/k1; RD=/home/nathan/Source/i1191-raw-stage/I1191-dh370/audit/runs3
cd $T; git rev-parse --short HEAD; git status --short | head -3
nice -n 10 $PY $T/solver/proof/float64_audit.py --json=$K/pilot3.json check_numbers.py > $K/pilot3.log 2>&1; echo "pilot3 exit $?"; tail -1 $K/pilot3.log
cmp $K/pilot2.json $K/pilot3.json && echo "pilot3 equals pilot2"
bash /home/nathan/Source/i1191-dh370-work/k6/rebuild2.sh $T $RD $K/pilot3.json $K/rb4 > $K/rb4.log 2>&1; tail -2 $K/rb4.log
echo FINAL DONE
