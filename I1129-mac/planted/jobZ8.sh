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
wait_lane || { echo "jobZ8: no lane after 6 h $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
echo "jobZ8 start (two-cut floor rule: n 24 rerun, its random-V control, n 22, its control) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
run() {
  timeout 10800 nice -n 10 $PY freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 "$@" > freeze/$T.log 2>&1
  echo "$T rc $? $(date -u '+%Y-%m-%d %H:%M')$C" >> runs_z.txt
}
C=""
T=chord_h1e-17_n24_f2; run --bar=1.144e-25 --nmax=24 --ritz_k=28 --tag=$T
nice -n 10 $PY same_path.py freeze/chord_h1e-17_n24.jsonl freeze/chord_h1e-17_n24_f2.jsonl 3 > freeze/same_path_n24.log 2>&1
echo "same_path_n24 rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 0: it 0-2 equal the 07:45 run's and the control fired)" >> runs_z.txt
C=" (rc 1 means the control failed as it must)"
T=chord_h1e-17_n24_random; run --bar=1.144e-25 --nmax=24 --ritz_k=28 --vctl=random --tag=$T
C=""
T=chord_h1e-17_n22_f2; run --bar=2.29e-30 --nmax=22 --tag=$T
C=" (rc 1 means the control failed as it must)"
T=chord_h1e-17_n22_random; run --bar=2.29e-30 --nmax=22 --vctl=random --tag=$T
exit 0
}
