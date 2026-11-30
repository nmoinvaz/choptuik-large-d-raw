#!/bin/bash
# evalA.sh TAG SERIES.npz N: band1_join.py and a0tail.py at z_J 2/3 and 1/2 on one series (nice 15, one process)
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
tag=$1; ser=$2; N=$3
X() { t=$1; shift; echo "== $t start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 15 $PY "$@" > $t.log 2>&1; echo "== $t rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
for z in 0.667 0.5; do
  zz=$([ $z = 0.667 ] && echo 0.6666666666666667 || echo 0.5)
  X band1_${tag}_zJ$z band1_join.py $ser --N=$N --zJ=$zz --json=band1_${tag}_zJ$z.json
  X a0tail_${tag}_zJ$z a0tail.py $ser --N=$N --zJ=$zz --json=a0tail_${tag}_zJ$z.json
done
echo "== evalA $tag done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
