#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
ST=start/D1000_zJ0.5.npz
for i in $(seq 1 360); do grep -q 'b1_D1000 rc' runs_b.txt && break; sleep 30; done
grep -q 'b1_D1000 rc 0' runs_b.txt || { echo "h1_D1000 not started: B1 has not passed $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; exit 1; }
timeout 7200 nice -n 10 $PY held.py h1 $ST basin/Kfull_D1000.npz --c=31 --cctl=13 --parts=2 > held/h1_D1000.log 2>&1
echo "h1_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
exit 0
}
