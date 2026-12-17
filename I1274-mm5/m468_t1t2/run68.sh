#!/bin/bash
# m468 T2: the m462 line (z66, stored plan, D_j = D66 + j 2^-20, j = -20..20) at kt 48 (KT env, dscan68.py), and the control (z + w late at D66).
# usage: run68.sh pilot   kt 36 j = 0 (must equal m462's k0 bit for bit), then kt 48 j = 0 (must differ from it): exit 3 / 4
#        run68.sh main    ctl, then j = -1, +1, ..., -20, +20 at kt 48 (k0 from the pilot is reused). Stops on a non-finite entry (exit 5).
# One evaluation at a time, 4 threads, nice 10 (jobm3.sh), worktree choptuik-1274m, beside m455.
F=$HOME/Source/raw-1274/I1274-mm5/m468_t1t2
S=$HOME/Source/i1274-scratch
PY=$HOME/Source/venv-1274/bin/python
export HPDIR=$HOME/Source/choptuik-1274m/hp
V36=$S/m468_pilot36
V48=$S/m468_vectors
export M468_ROWS=$F/evals.jsonl
lastrow() { $PY -B -I -c "import json; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; print(r['name'], r['kt'], r['n_nonfinite'], r['F'])"; }
run() {   # run NAME KT VECDIR
  echo "$1 kt $2 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  KT=$2 bash $S/jobm3.sh $F/chk_$1_kt$2.log $F/dscan68.py eval $1 --vecdir $3
  grep -q "^EVAL $1:" $F/chk_$1_kt$2.log || { echo "$1 FAILED, no EVAL line $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 2; }
  set -- $1 $2 $(lastrow)
  [ "$3" = "$1" ] && [ "$4" = "$2" ] && [ "$5" = 0 ] || { echo "STOP: $1 has non-finite entries or the wrong row ($*) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 5; }
  echo "$1 kt $2 done $(date -u '+%H:%M:%S')" >> $F/eval.log
}
cmpvec() {  # cmpvec A.npz B.npz -> prints "identical" or "differ"
  $PY -B -I -c "import numpy as np,sys; a=np.load('$1'); b=np.load('$2'); print('identical' if (a['fh']==b['fh']).all() and (a['fl']==b['fl']).all() else 'differ')"
}
case "$1" in
pilot)
  run k0 36 $V36
  r=$(cmpvec $S/m462_vectors/k0.npz $V36/k0.npz); echo "pilot36 vs m462 k0: $r" >> $F/eval.log
  [ "$r" = identical ] || { echo "STOP: kt 36 through dscan68.py does not reproduce m462's k0 $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 3; }
  run k0 48 $V48
  r=$(cmpvec $V36/k0.npz $V48/k0.npz); echo "pilot48 vs pilot36 k0: $r" >> $F/eval.log
  [ "$r" = differ ] || { echo "STOP: kt 48 vector equals kt 36 (kt did not reach the solver) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 4; }
  echo "pilot done $(date -u '+%H:%M:%S')" >> $F/eval.log ;;
main)
  run ctl 48 $V48
  for j in $(seq 1 20); do run f_m$j 48 $V48; run f_p$j 48 $V48; done
  echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log ;;
*) echo "usage: run68.sh pilot|main"; exit 1 ;;
esac
