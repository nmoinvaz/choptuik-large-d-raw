#!/bin/bash
# review_p2/p2_b7.py in the layout of the stored p2_b7.log (default run, then the sections "== <args>") at origin/main 130ec6b3, from a
# git archive. usage: run_p2b7.sh <outdir> <workdir> [<lemma6_path_point.json to put in the work copy>] [<b7_ift.json to put in>]
set -u
O=$1; W=$2; P=${3:-}; I=${4:-}
cd $HOME/Source/choptuik-1158 || exit 9
C=$(git rev-parse origin/main); echo $C > $O/commit.txt
git archive --format=tar $C solver | tar -x -C $W
cd $W/solver/proof/review_p2 || exit 9
[ -n "$P" ] && cp "$P" ../lemma6_path_point.json
[ -n "$I" ] && cp "$I" ../b7_ift.json
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
{
  nice -n 10 $PY p2_b7.py; echo "exit $?" > $O/default.exit
  for a in "--mutate=JD" "--mutate=conj" "--mutate=CE5" "--mu=lo --nsub=40"; do
    case "$a" in "--mu=lo --nsub=40") h="== --mu=lo --nsub=40 (b5_jump.py's exponent, b7_ift.py's subdivision)";; *) h="== $a";; esac
    echo "$h"
    nice -n 10 $PY p2_b7.py $a; echo "exit $?" >> $O/sections.exit
  done
} > $O/p2_b7.log 2>&1
cp $O/p2_b7.log $O/p2_b7.log.keep
touch $O/done.txt
