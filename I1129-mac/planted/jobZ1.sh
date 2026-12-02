#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
lanes() { pgrep -f '^/Users/nathan/venv-314/bin/python (held|basin|freeze)\.py' | wc -l; }
wait_lane() {
  for i in $(seq 1 360); do
    if [ "$(lanes)" -lt 2 ]; then sleep 90; [ "$(lanes)" -lt 2 ] && return 0; fi
    sleep 60
  done
  return 1
}
wait_lane || { echo "jobZ1: no lane after 6 h $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
echo "jobZ1 start (F1, then the F2 screen) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nice -n 10 $PY freeze.py ident start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 > freeze/f1_ident.log 2>&1
r1=$?
echo "f1_ident rc $r1 $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nice -n 10 $PY freeze.py ident start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 --ictl=drop > freeze/f1_ident_drop.log 2>&1
r2=$?
echo "f1_ident_drop rc $r2 $(date -u '+%Y-%m-%d %H:%M') (rc 0 means the control fired)" >> runs_z.txt
[ $r1 -eq 0 ] && [ $r2 -eq 0 ] || { echo "jobZ1: F1 or its control did not do what it must; F2 not run" >> runs_z.txt; exit 1; }
for a in "--h0=1e-17" "--h0=1e-10" "--h0=1e-17 --vctl=random" "--h0=1e-17 --bar=0"; do
  t=$(echo "$a" | sed -e 's/--h0=/h/' -e 's/ --vctl=random/_random/' -e 's/ --bar=0/_bar0/')
  timeout 10800 nice -n 10 $PY freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz $a --tag=chord_$t > freeze/chord_$t.log 2>&1
  echo "chord_$t rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
done
exit 0
}
