#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
ST=start/D250_zJ0.5.npz
nice -n 15 $PY basin.py trunc $ST > basin/trunc_D250.log 2>&1
rc=$?
echo "trunc_D250 rc $rc $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
[ $rc -eq 0 ] || exit 1
for i in $(seq 1 120); do
  grep -q 'h21_main rc' runs_s2.txt && break
  sleep 30
done
timeout 14400 nice -n 10 $PY basin.py kfull $ST basin/Kfull_D250.npz > basin/kfull_D250.log 2>&1
rc=$?
echo "kfull_D250 rc $rc $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
[ $rc -eq 0 ] || exit 1
for i in $(seq 1 240); do
  grep -q 'b1_D1000 rc' runs_b.txt && break
  sleep 30
done
grep -q 'b1_D1000 rc 0' runs_b.txt || { echo "chords_D250 not started: B1 has not passed $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt; exit 1; }
for h in 1e-21 1e-23; do
  timeout 14400 nice -n 10 $PY basin.py chord $ST basin/Kfull_D250.npz --h0=$h --tag=chord_D250_h$h > basin/chord_D250_h$h.log 2>&1
  echo "chord_D250_h$h rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
done
exit 0
}
