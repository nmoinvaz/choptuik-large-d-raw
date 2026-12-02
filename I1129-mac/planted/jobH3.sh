#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
ST=start/D1000_zJ0.5.npz
echo "jobH3 replaces jobH.sh after kcolx: the control runs beside H1 in the free lane; verdicts are still read in the written order (H1, control, starts) $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
ctl() {
  timeout 46800 nice -n 10 $PY held.py run $ST --h0=1e-17 --stages=31 --tag=ctl_c31_h1e-17 > held/ctl_c31_h1e-17.log 2>&1
  echo "ctl_c31_h1e-17 rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 1 means the control fired)" >> runs_h.txt
}
h1() {
  for i in $(seq 1 360); do grep -q 'b1_D1000 rc' runs_b.txt && break; sleep 30; done
  grep -q 'b1_D1000 rc 0' runs_b.txt || { echo "h1_D1000 not started: B1 has not passed $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; return 1; }
  timeout 7200 nice -n 10 $PY held.py h1 $ST basin/Kfull_D1000.npz --c=31 --cctl=13 --parts=2 > held/h1_D1000.log 2>&1
  echo "h1_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
}
ctl &
h1 &
wait
grep -q 'h1_D1000 rc 0' runs_h.txt || { echo "starts not begun: H1 did not pass $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; exit 1; }
grep -q 'ctl_c31_h1e-17 rc 1 ' runs_h.txt || { echo "control did not fire: a finding; the starts wait for t5 $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; exit 1; }
st() {
  timeout 46800 nice -n 10 $PY held.py run $ST --h0=$1 --stages=13:31 --tag=held_h$1 > held/held_h$1.log 2>&1
  echo "held_h$1 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
}
st 1e-17 &
st 1e-10 &
wait
exit 0
}
