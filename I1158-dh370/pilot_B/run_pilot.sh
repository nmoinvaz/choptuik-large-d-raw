#!/bin/bash
# 6a pilot of proof/A_lemmas_M.md, run as documented, with the fixed code at the branch head
set -u
RAWD=$HOME/Source/choptuik-large-d-raw/I1158-dh370/pilot_B
cd $HOME/Source/choptuik-1158/solver/proof || exit 9
git rev-parse HEAD > $RAWD/commit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/start.txt
export OPENBLAS_NUM_THREADS=1
nice -n 10 env -u LOHNER_ORDER $HOME/Source/venv-i800/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.2 --rho=0.2 \
  --save-B=$RAWD/lemma6a_pilot_M3_B.json --json=$RAWD/lemma6a_pilot_M3_xi0.2.json > $RAWD/lemma6a_pilot_M3_xi0.2.log 2>&1
echo $? > $RAWD/exit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/end.txt
