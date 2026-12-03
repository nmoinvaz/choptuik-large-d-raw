#!/bin/bash
# The B_chain.md section 11 commands of the point, from the start (`point` first, which makes b7_box_point.json), with the code of
# the branch head (a `git archive`; the only .py change since aa6375cc is step5_inventory.py). The stored box is kept as
# b7_box_point_stored.json for the comparison. Each command's stdout and exit status are kept. b7_point.log, b7_checks.log are
# composed from them afterwards in the stored files' layout (compose.sh).
set -u
RAWD=$HOME/Source/choptuik-large-d-raw/I1158-dh370/b7_regen2
WORK=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/b7_work2
cd $HOME/Source/choptuik-1158 || exit 9
git rev-parse HEAD > $RAWD/commit.txt
git status --short > $RAWD/status.txt
git archive --format=tar HEAD solver | tar -x -C $WORK
cd $WORK/solver/proof || exit 9
cp b7_box_point.json $RAWD/b7_box_point_stored.json
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
run() {  # name, args...
  n=$1; shift
  date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/$n.start
  nice -n 10 $PY "$@" > $RAWD/$n.log 2>&1
  echo $? > $RAWD/$n.exit
  date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/$n.end
}
run point b7_adjoint.py point
cp b7_box_point.json $RAWD/b7_box_point.json
( run adjoint b7_adjoint.py adjoint --box=b7_box_point.json --out=b7_adjoint_point.json
  run check b7_adjoint.py check --adj=b7_adjoint_point.json --start=b7_box_point.json ) &
( run adjoint_mutT b7_adjoint.py adjoint --box=b7_box_point.json --out=b7_adjoint_point_mutT.json --mutate=transpose
  run check_mutT b7_adjoint.py check --adj=b7_adjoint_point_mutT.json --start=b7_box_point.json --mutate=transpose ) &
( run ift_mutJD b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --mutate=JD ) &
wait
cp b7_adjoint_point.json b7_adjoint_point_mutT.json $RAWD/
date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/done.txt
