#!/bin/bash
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin:$PATH
export LEAN_NUM_THREADS=2
OUT=$HOME/outleandiag/oleans
export LEAN_PATH=$OUT:$(head -1 $HOME/outleandiag/dev/leanpath.txt)
export LD_PRELOAD=$HOME/outleandiag/dev/libmlockmmap.so
cd ~/wleandiag/lean
LOG=$HOME/outleandiag/out/review.log
: > $LOG
for f in Axioms_leandiag MustFail_leandiag MustFail_leandiag_2 MustFail_leandiag_3; do
  s=$(date +%s)
  nice -n 10 lean review/$f.lean > $HOME/outleandiag/out/$f.out 2>&1
  echo "== $f exit $? after $(( $(date +%s) - s )) s" >> $LOG
done
echo DONE >> $LOG
