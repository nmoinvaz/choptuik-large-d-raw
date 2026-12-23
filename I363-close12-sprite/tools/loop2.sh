#!/bin/bash
# usage: loop.sh SECTOR FILE DEADLINE_EPOCH EXTRA_OPTS...   one resume per pass (--tmax=1000), stop: exit 0 (done), no new point, two failed steps in a row, deadline
J=$1; F=$2; DL=$3; shift 3
cd ~/w363t/solver/inner_stokes
n=0
while [ $(date +%s) -lt $DL ]; do
  n=$((n+1))
  before=$(grep -c '"stage": "arc' $F)
  echo "pass $n start $(date -u '+%F %H:%M') records $before"
  nice -n 10 ~/venv/bin/python -u complex_amp_sector.py go 12 16 $J $F --tmax=1000 "$@" > $(dirname $F)/sector_${J}_loop$(date -u +%H%M)_$n.log 2>&1
  rc=$?
  after=$(grep -c '"stage": "arc' $F)
  echo "pass $n end $(date -u '+%F %H:%M') exit $rc records $after"
  [ $rc -eq 0 ] && { echo "sector $J done"; exit 0; }
  [ $after -le $before ] && { echo "sector $J: no new point"; exit 2; }
  lastfails=$(tail -n 2 $F | grep -c '"stage": "fail"')
  [ $lastfails -ge 2 ] && { echo "sector $J: two failed steps in a row"; exit 3; }
done
echo "sector $J: deadline"; exit 4
