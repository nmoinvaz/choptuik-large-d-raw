#!/bin/bash
# the four stored b7_ift outputs (b8_chain_regen.sh lines 71-74, proof/B_chain.md section 11) at origin/main 130ec6b3, from a git
# archive. usage: run_ift.sh <outdir> <workdir> [<lemma6_path_point.json to put in the work copy>]
set -u
O=$1; W=$2; P=${3:-}
cd $HOME/Source/choptuik-1158 || exit 9
C=$(git rev-parse origin/main); echo $C > $O/commit.txt
git archive --format=tar $C solver | tar -x -C $W
cd $W/solver/proof || exit 9
[ -n "$P" ] && cp "$P" lemma6_path_point.json
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
md5sum lemma6_path_point.json lemma6_path_box_1e-9.json b7_adjoint.json b5_jump_d0_1e7.json b5_jump_d0_1e6.json b5_jump.json > $O/inputs.md5
rc=0
t() { date -u '+%Y-%m-%d %H:%M:%S'; }
echo "$(t) b7_ift.log" > $O/times.txt
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --json=b7_ift.json > b7_ift.log 2>&1; echo $? > $O/b7_ift.exit
echo "$(t) b7_ift_mutJD.log" >> $O/times.txt
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --mutate=JD > b7_ift_mutJD.log 2>&1; echo $? > $O/b7_ift_mutJD.exit
echo "$(t) b7_ift_d0_1e6.log" >> $O/times.txt
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e6.json > b7_ift_d0_1e6.log 2>&1; echo $? > $O/b7_ift_d0_1e6.exit
echo "$(t) b7_ift_d0_0.log" >> $O/times.txt
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump.json > b7_ift_d0_0.log 2>&1; echo $? > $O/b7_ift_d0_0.exit
echo "$(t) done" >> $O/times.txt
cp b7_ift.json b7_ift.log b7_ift_mutJD.log b7_ift_d0_1e6.log b7_ift_d0_0.log $O/
touch $O/done.txt
