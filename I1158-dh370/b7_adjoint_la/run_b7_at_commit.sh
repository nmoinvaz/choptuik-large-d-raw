#!/bin/bash
# usage: run_b7.sh COMMIT  -> $SP/b7bis/COMMIT/out.json and a one-line summary
SP=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
C=$1; D=$SP/b7bis/$C
mkdir -p $D/x && cd ~/Source/choptuik-1158 || exit 9
git archive $C -- ':(glob)solver/proof/*.py' | tar -x -C $D/x
cp ~/Source/choptuik-1158/solver/proof/b7_box_point.json $D/x/solver/proof/
cd $D/x/solver/proof || exit 9
OPENBLAS_NUM_THREADS=1 nice -n 10 ~/Source/venv-i800/bin/python b7_adjoint.py adjoint --box=b7_box_point.json --out=$D/out.json > $D/out.log 2>&1
echo "$C exit $? $(jq -c '[.steps,.state_rad,.chi_rad_rel]' $D/out.json 2>&1) chi_md5 $(jq -c .chi $D/out.json 2>/dev/null | md5sum | cut -c1-8)"
