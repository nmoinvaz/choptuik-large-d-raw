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
wait_lane || { echo "jobZ4: no lane after 6 h $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
echo "jobZ4 start (fcurv rerun after the parser fix, then its control) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
timeout 5400 nice -n 10 $PY fcurv.py start/D1000_zJ0.5.npz s2/K_D1000.npz > freeze/fcurv.log 2>&1
echo "fcurv rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
timeout 3600 nice -n 10 $PY fcurv.py start/D1000_zJ0.5.npz s2/K_D1000.npz --hs=1e-17 --ns=20 --k=24 --hscale=1.001 > freeze/fcurv_hscale.log 2>&1
echo "fcurv_hscale rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 0 means the control fired)" >> runs_z.txt
exit 0
}
