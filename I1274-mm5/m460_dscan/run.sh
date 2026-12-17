#!/bin/bash
# m460: the evaluations one at a time, 4 threads, nice 10 (jobm3.sh), worktree choptuik-1274m; stops when a rule says so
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
stopif() { # rc label
  if [ "$1" != 0 ]; then echo "STOP: $2 (rc $1) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit "$1"; fi
}
run k0
$PY -I $F/dscan.py pipe > $F/pipe_k0.out 2>&1; stopif $? "pipeline check at k=0"
run mut
$PY -I $F/dscan.py pipe > $F/pipe.out 2>&1; stopif $? "pipeline mutation did not fire"
run ctl
for k in m3 m2 m1 p1 p2 p3; do run a_$k; done
$PY -I $F/dscan.py report --series a > $F/report_a.out 2>&1; stopif $? "control on series a"
for k in m3 m2 m1 p1 p2 p3; do run b_$k; done
$PY -I $F/dscan.py report --series a,b > $F/report_ab.out 2>&1; stopif $? "control on series b"
echo "main series done $(date -u '+%H:%M:%S')" >> $F/eval.log
for k in m3 m2 m1 p1 p2 p3; do run c_$k; done
$PY -I $F/dscan.py report --series a,b,c > $F/report_abc.out 2>&1
echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log
