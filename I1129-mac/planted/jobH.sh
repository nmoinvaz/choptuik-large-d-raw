#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
ST=start/D1000_zJ0.5.npz
for i in $(seq 1 180); do grep -q 'h21_main rc' runs_s2.txt && break; sleep 30; done
grep -q 'h21_main rc' runs_s2.txt || { echo "h0_D1000 not started: main still running after 90 min $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; exit 1; }
timeout 7200 nice -n 10 $PY held.py h0 $ST s2/h21/main_it1.npz --c=13 --cctl=31 > held/h0_D1000.log 2>&1
rc=$?
echo "h0_D1000 rc $rc $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
[ $rc -eq 0 ] || exit 1
timeout 3600 nice -n 10 $PY basin.py b0 $ST s2/K_D1000.npz s2/h21/main_it0.npz s2/h21/main.jsonl --it=0 --bmut=kcolx > basin/b0_D1000_it0_kcolx.log 2>&1
echo "b0_D1000_it0_kcolx rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 0 means the control fired as predicted)" >> runs_b.txt
for i in $(seq 1 240); do grep -q 'b1_D1000 rc' runs_b.txt && break; sleep 30; done
grep -q 'b1_D1000 rc 0' runs_b.txt || { echo "h1_D1000 not started: B1 has not passed $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; exit 1; }
timeout 7200 nice -n 10 $PY held.py h1 $ST basin/Kfull_D1000.npz --c=31 --cctl=13 --parts=2 > held/h1_D1000.log 2>&1
rc=$?
echo "h1_D1000 rc $rc $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
[ $rc -eq 0 ] || exit 1
timeout 46800 nice -n 10 $PY held.py run $ST --h0=1e-17 --stages=31 --tag=ctl_c31_h1e-17 > held/ctl_c31_h1e-17.log 2>&1
rc=$?
echo "ctl_c31_h1e-17 rc $rc $(date -u '+%Y-%m-%d %H:%M') (rc 1 means the control fired)" >> runs_h.txt
[ $rc -eq 1 ] || { echo "control did not fire (rc $rc): a finding; the starts wait for t5 $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt; exit 1; }
for h in 1e-17 1e-10; do
  timeout 46800 nice -n 10 $PY held.py run $ST --h0=$h --stages=13:31 --tag=held_h$h > held/held_h$h.log 2>&1
  echo "held_h$h rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_h.txt
done
exit 0
}
