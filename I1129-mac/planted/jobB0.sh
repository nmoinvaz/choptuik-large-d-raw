#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
nice -n 15 $PY basin.py b0 start/D1000_zJ0.5.npz s2/K_D1000.npz s2/h21/main_it0.npz s2/h21/main.jsonl --it=0 > basin/b0_D1000_it0.log 2>&1
echo "b0_D1000_it0 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
nice -n 15 $PY basin.py b0 start/D1000_zJ0.5.npz s2/K_D1000.npz s2/h21/main_it0.npz s2/h21/main.jsonl --it=0 --mutate=kcol > basin/b0_D1000_it0_kcol.log 2>&1
echo "b0_D1000_it0_kcol rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
exit 0
}
