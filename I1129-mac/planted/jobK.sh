#!/bin/bash
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
n=0
until grep -q "jobC done\|jobH2 done" runs_i.txt || [ $n -ge 1440 ]; do sleep 15; n=$((n+1)); done
echo "== k0_data_D1000 start $(date -u '+%Y-%m-%d %H:%M:%S') (after: $(grep -o 'jobC done\|jobH2 done' runs_i.txt | head -1), waited $n x 15 s)" >> runs_i.txt
nice -n 10 $PY k0_data.py $ST/D1000.npz --K=300 --bits=640 --json=k0_data_D1000.json > k0_data_D1000.log 2>&1
echo "== k0_data_D1000 rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
echo "== jobK done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
