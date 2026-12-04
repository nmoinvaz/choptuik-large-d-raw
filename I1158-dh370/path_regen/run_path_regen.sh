#!/bin/bash
# lemma6_path.py point and box (proof/A_certify.md section 11 "Reproduce") at origin/main 130ec6b3, from a git archive;
# the box is a premise check only (its output is kept here, the stored lemma6_path_box_1e-9.json is not replaced).
set -u
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/path_regen
W=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/path_work
cd $HOME/Source/choptuik-1158 || exit 9
C=$(git rev-parse origin/main); echo $C > $R/commit.txt
git archive --format=tar $C solver | tar -x -C $W
cd $W/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
run() {  # name, args...
  n=$1; shift
  date -u '+%Y-%m-%d %H:%M:%S' > $R/$n.start
  nice -n 10 $PY lemma6_path.py "$@" > $R/$n.log 2>&1
  echo $? > $R/$n.exit
  date -u '+%Y-%m-%d %H:%M:%S' > $R/$n.end
}
run point point --out=lemma6_path_point.json &
run box box --h=1e-9 --out=lemma6_path_box_1e-9.json &
wait
cp lemma6_path_point.json lemma6_path_box_1e-9.json $R/
date -u '+%Y-%m-%d %H:%M:%S' > $R/done.txt
