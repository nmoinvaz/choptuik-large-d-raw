#!/bin/bash
# lemma6_path.py point (A_certify.md section 11's row "point at x^", 285 s) at the branch head, from a git archive; the output is
# kept here only (the stored lemma6_path_point.json is not replaced).
set -u
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/b7_regen2/lemma6_path_point_head
W=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/l6p_work
cd $HOME/Source/choptuik-1158 || exit 9
git rev-parse HEAD > $R/commit.txt
git archive --format=tar HEAD solver | tar -x -C $W
cd $W/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 $HOME/Source/venv-i800/bin/python lemma6_path.py point --out=lemma6_path_point.json > $R/point.log 2>&1
echo $? > $R/point.exit
cp lemma6_path_point.json $R/
