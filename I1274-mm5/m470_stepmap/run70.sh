#!/bin/bash
# m470 step map: F(z66; D66 + k 2^-s), s = 24, 28, 32, 36, 40, k = 1, 2, and u51 = D66 + 2^-51, kt 36, through dscan70.py. One evaluation at a time, 4 threads, nice 10 (jobm3.sh),
# worktree choptuik-1274m, beside m455. Control first: s40_1 must equal m460's mut bit for bit (exit 3). A failed or non-finite evaluation stops the run (exit 2 / 5).
F=$HOME/Source/raw-1274/I1274-mm5/m470_stepmap
S=$HOME/Source/i1274-scratch
PY=$HOME/Source/venv-1274/bin/python
export HPDIR=$HOME/Source/choptuik-1274m/hp
export M470_ROWS=$F/evals.jsonl
V=$S/m470_vectors
lastrow() { $PY -B -I -c "import json; r=[json.loads(l) for l in open('$F/evals.jsonl')][-1]; print(r['name'], r['kt'], r['n_nonfinite'], r['F'])"; }
run() {   # run NAME
  echo "$1 kt 36 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  KT=36 bash $S/jobm3.sh $F/chk_$1.log $F/dscan70.py eval $1 --vecdir $V
  grep -q "^EVAL $1:" $F/chk_$1.log || { echo "$1 FAILED, no EVAL line $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 2; }
  set -- $1 $(lastrow)
  [ "$2" = "$1" ] && [ "$3" = 36 ] && [ "$4" = 0 ] || { echo "STOP: $1 has non-finite entries or the wrong row ($*) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 5; }
  echo "$1 kt 36 done $(date -u '+%H:%M:%S')" >> $F/eval.log
}
run s40_1
r=$($PY -B -I -c "import numpy as np; a=np.load('$V/s40_1.npz'); b=np.load('$S/m460_vectors/mut.npz'); print('identical' if (a['fh']==b['fh']).all() and (a['fl']==b['fl']).all() else 'differ')")
echo "s40_1 vs m460 mut: $r" >> $F/eval.log
[ "$r" = identical ] || { echo "STOP: s40_1 does not reproduce m460's mut (control 1) $(date -u '+%H:%M:%S')" >> $F/eval.log; exit 3; }
for n in u51 s40_2 s36_1 s36_2 s32_1 s32_2 s28_1 s28_2 s24_1 s24_2; do run $n; done
echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log
