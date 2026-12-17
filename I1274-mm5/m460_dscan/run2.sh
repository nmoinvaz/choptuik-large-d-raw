#!/bin/bash
# m460 continuation after deviation 1 (README): a_p2, a_p3, series d, series e; same stop rules as run.sh
F=$HOME/Source/raw-1274/I1274-mm5/m460_dscan
S=$HOME/Source/i1274-scratch
PY=$HOME/Source/venv-1274/bin/python
export HPDIR=$HOME/Source/choptuik-1274m/hp
run() {
  echo "$1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  bash $S/jobm3.sh $F/chk_$1.log $F/dscan.py eval $1
  grep -q "^EVAL $1:" $F/chk_$1.log || { echo "$1 FAILED, no EVAL line $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 2; }
  echo "$1 done $(date -u '+%H:%M:%S')" >> $F/eval.log
}
stopif() { if [ "$1" != 0 ]; then echo "STOP: $2 (rc $1) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit "$1"; fi; }
for k in p2 p3; do run a_$k; done
for k in m3 m2 m1 p1 p2 p3; do run d_$k; done
$PY -I $F/dscan.py report --series a,d > $F/report_d.out 2>&1; stopif $? "control on series d"
for k in m3 m2 m1 p1 p2 p3; do run e_$k; done
$PY -I $F/dscan.py report --series a,d,e > $F/report_de.out 2>&1; stopif $? "control on series e"
echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log
