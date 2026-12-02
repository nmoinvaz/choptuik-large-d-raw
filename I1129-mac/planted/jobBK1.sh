#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
for i in $(seq 1 120); do
  grep -q 'jaccheck_D1000 rc' runs_s2.txt && break
  sleep 30
done
grep -q 'jaccheck_D1000 rc' runs_s2.txt || { echo "kfull_D1000 not started: jaccheck still running after 60 min $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt; exit 1; }
timeout 14400 nice -n 10 $PY basin.py kfull start/D1000_zJ0.5.npz basin/Kfull_D1000.npz > basin/kfull_D1000.log 2>&1
echo "kfull_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
nice -n 10 $PY basin.py b1 start/D1000_zJ0.5.npz basin/Kfull_D1000.npz s2/K_D1000.npz s2/h21/main_it0.npz > basin/b1_D1000.log 2>&1
echo "b1_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
exit 0
}
