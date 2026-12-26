#!/bin/bash
# sequential module builds with warnings as errors, olean output in ~/outleandiag/oleans, one lean process at a time
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin:$PATH
export LEAN_NUM_THREADS=2
OUT=$HOME/outleandiag/oleans
mkdir -p $OUT/DSS
export LEAN_PATH=$OUT:$(head -1 $HOME/outleandiag/dev/leanpath.txt)
export LD_PRELOAD=$HOME/outleandiag/dev/libmlockmmap.so
cd ~/wleandiag/lean
LOG=$HOME/outleandiag/out/build_mods.log
: > $LOG
for m in "$@"; do
  s=$(date +%s)
  nice -n 10 lean -DwarningAsError=true -DautoImplicit=false DSS/$m.lean -o $OUT/DSS/$m.olean -i $OUT/DSS/$m.ilean >> $LOG 2>&1
  rc=$?
  echo "== $m exit $rc after $(( $(date +%s) - s )) s" >> $LOG
  [ $rc -ne 0 ] && break
done
echo DONE >> $LOG
