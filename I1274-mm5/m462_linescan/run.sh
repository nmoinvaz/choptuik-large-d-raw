#!/bin/bash
# m462: the line scan F(z66; D_j), D_j = D66 + j 2^-20, j = -20..20, and the control (z + w late at D66). One evaluation at a time, 4 threads,
# nice 10 (jobm3.sh), worktree choptuik-1274m. Order: j = 0 (pipeline check), ctl, then j = -1, +1, -2, +2, ... Stops when a rule says so.
F=$HOME/Source/raw-1274/I1274-mm5/m462_linescan
S=$HOME/Source/i1274-scratch
PY=$HOME/Source/venv-1274/bin/python
export HPDIR=$HOME/Source/choptuik-1274m/hp
last() { $PY -B -I -c "import json; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; print(r['name'], r['n_nonfinite'], r['F'])"; }
run() {
  echo "$1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  bash $S/jobm3.sh $F/chk_$1.log $F/dscan.py eval $1
  grep -q "^EVAL $1:" $F/chk_$1.log || { echo "$1 FAILED, no EVAL line $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 2; }
  set -- $1 $(last)
  [ "$2" = "$1" ] && [ "$3" = 0 ] || { echo "STOP: $1 has non-finite entries or the wrong row ($*) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 5; }
  echo "$1 done $(date -u '+%H:%M:%S')" >> $F/eval.log
}
run k0
$PY -B -I -c "import json,sys; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; sys.exit(0 if r['name']=='k0' and abs(r['F']/2.745e-28-1)<2e-3 else 3)"
rc=$?; [ $rc = 0 ] || { echo "STOP: pipeline check at j=0 (rc $rc) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit $rc; }
run ctl
for j in $(seq 1 20); do run f_m$j; run f_p$j; done
echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log
