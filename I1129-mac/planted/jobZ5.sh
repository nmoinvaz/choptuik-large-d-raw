#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
lanes() { pgrep -f '^/Users/nathan/venv-314/bin/python (held|basin|freeze|fcurv)\.py' | wc -l; }
wait_lane() {
  for i in $(seq 1 360); do
    if [ "$(lanes)" -lt 2 ]; then sleep 90; [ "$(lanes)" -lt 2 ] && return 0; fi
    sleep 60
  done
  return 1
}
wait_lane || { echo "jobZ5: no lane after 6 h $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
echo "jobZ5 start (configuration 4: chord at n 22 from 1e-17, then its random-V control) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
timeout 10800 nice -n 10 $PY freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 --bar=2.29e-30 --nmax=22 --tag=chord_h1e-17_n22 > freeze/chord_h1e-17_n22.log 2>&1
echo "chord_h1e-17_n22 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
wait_lane || { echo "jobZ5: no lane for the control after 6 h $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
timeout 10800 nice -n 10 $PY freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 --bar=2.29e-30 --nmax=22 --vctl=random --tag=chord_h1e-17_n22_random > freeze/chord_h1e-17_n22_random.log 2>&1
echo "chord_h1e-17_n22_random rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 1 means the control failed as it must)" >> runs_z.txt
exit 0
}
