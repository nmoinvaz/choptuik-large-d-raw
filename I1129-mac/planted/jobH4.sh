#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
ST=start/D1000_zJ0.5.npz
echo "jobH4 replaces jobH3 after the control: held_h1e-17 starts in the free lane before H1 (2 parts as written); if H1 fails it is stopped and rerun with 4 parts $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
st() {
  timeout 46800 nice -n 10 $PY held.py run $ST --h0=$1 --stages=13:31 --tag=held_h$1 > held/held_h$1.log 2>&1
  echo "held_h$1 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
}
h1() {
  for i in $(seq 1 360); do grep -q 'b1_D1000 rc' runs_b.txt && break; sleep 30; done
  grep -q 'b1_D1000 rc 0' runs_b.txt || { echo "h1_D1000 not started: B1 has not passed $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; return 1; }
  timeout 7200 nice -n 10 $PY held.py h1 $ST basin/Kfull_D1000.npz --c=31 --cctl=13 --parts=2 > held/h1_D1000.log 2>&1
  rc=$?
  echo "h1_D1000 rc $rc $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
  [ $rc -eq 0 ] || { echo "held_h1e-10 not started: H1 did not pass $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; return 1; }
  st 1e-10
}
st 1e-17 &
h1 &
wait
exit 0
}
