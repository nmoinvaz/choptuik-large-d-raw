#!/bin/bash
# The four documented b7_adjoint.py commands of the point (proof/B_chain.md section 11) with the code of the branch head (flint la,
# the default), from a `git archive` of it. The inputs are the stored b7_box_point.json. Each command's stdout and exit status are kept.
set -u
RAWD=$HOME/Source/choptuik-large-d-raw/I1158-dh370/b7_regen
WORK=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/b7_work
cd $HOME/Source/choptuik-1158 || exit 9
git rev-parse HEAD > $RAWD/commit.txt
git archive --format=tar HEAD solver | tar -x -C $WORK
cd $WORK/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
run() {  # name, args...
  n=$1; shift
  date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/$n.start
  nice -n 10 $PY b7_adjoint.py "$@" > $RAWD/$n.log 2>&1
  echo $? > $RAWD/$n.exit
  date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/$n.end
}
run adjoint adjoint --box=b7_box_point.json --out=b7_adjoint_point.json
run check check --adj=b7_adjoint_point.json --start=b7_box_point.json
run adjoint_mutT adjoint --box=b7_box_point.json --out=b7_adjoint_point_mutT.json --mutate=transpose
run check_mutT check --adj=b7_adjoint_point_mutT.json --start=b7_box_point.json --mutate=transpose
cp b7_adjoint_point.json b7_adjoint_point_mutT.json $RAWD/
