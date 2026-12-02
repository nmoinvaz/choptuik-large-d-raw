#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P
for i in $(seq 1 240); do
  if grep -q 'chord_main rc' runs_s2.txt && grep -q 'chord_c1 rc' runs_s2.txt; then break; fi
  sleep 30
done
PYTHONPATH=$S/site1129b nice -n 10 /Users/nathan/venv-314/bin/python jaccheck.py start/D1000_zJ0.5.npz s2/K_D1000.npz > s2/jaccheck_D1000.log 2>&1
echo "jaccheck_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
exit
}
