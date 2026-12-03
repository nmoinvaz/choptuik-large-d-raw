#!/bin/bash
# usage: run_point_at_commit.sh COMMIT -> `b7_adjoint.py point` from a git archive of the commit (the .py files of solver/proof);
# the box (without `sec`) is kept as COMMIT.box.json, and a summary line is written to COMMIT.line
SP=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
RAWD=$HOME/Source/choptuik-large-d-raw/I1158-dh370/b7_regen2/bisect_point
C=$1; D=$SP/b7bis_point/$C
mkdir -p $D/x && cd ~/Source/choptuik-1158 || exit 9
git archive $C -- ':(glob)solver/proof/*.py' | tar -x -C $D/x
cd $D/x/solver/proof || exit 9
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 ~/Source/venv-i800/bin/python b7_adjoint.py point --out=$D/box.json > $D/out.log 2>&1
e=$?
jq 'del(.sec)' $D/box.json > $RAWD/$C.box.json 2>/dev/null
echo "$C exit $e state_rad $(jq -c .state_rad $D/box.json 2>/dev/null) md5 $(md5sum < $RAWD/$C.box.json | cut -c1-8)" > $RAWD/$C.line
