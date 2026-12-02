#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
lanes() { pgrep -f '^/Users/nathan/venv-314/bin/python (held|basin|freeze|fcurv)\.py' | wc -l; }
wait_lane() {
  for i in $(seq 1 720); do
    if [ "$(lanes)" -lt 2 ]; then sleep 90; [ "$(lanes)" -lt 2 ] && return 0; fi
    sleep 60
  done
  return 1
}
nt() {
  timeout 46800 nice -n 10 $PY freeze.py newton start/D1000_zJ0.5.npz --h0=$1 --tag=newton_h$1 > freeze/newton_h$1.log 2>&1
  echo "newton_h$1 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
}
for i in $(seq 1 720); do pgrep -f jobZ1.sh > /dev/null || break; sleep 60; done
wait_lane || { echo "jobZ3: no lane for newton_h1e-17 $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
echo "jobZ3 start newton_h1e-17 $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nt 1e-17 &
sleep 300
wait_lane || { echo "jobZ3: no lane for newton_h1e-10 $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; wait; exit 1; }
echo "jobZ3 start newton_h1e-10 $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nt 1e-10 &
wait
exit 0
}
