#!/bin/bash
# the 6a pilot as documented, on the exact old expressions (DETLA_LA=numpy, #1159); $1 = output folder, $2 = LOHNER_ORDER (unset for the default 24)
set -u
OUT=$1
cd $HOME/Source/choptuik-1158/solver/proof || exit 9
git rev-parse HEAD > $OUT/commit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $OUT/start.txt
export OPENBLAS_NUM_THREADS=1 DETLA_LA=numpy
if [ -n "${2:-}" ]; then export LOHNER_ORDER=$2; else unset LOHNER_ORDER; fi
nice -n 10 $HOME/Source/venv-i800/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.2 --rho=0.2 \
  --save-B=$OUT/lemma6a_pilot_M3_B.json --json=$OUT/lemma6a_pilot_M3_xi0.2.json > $OUT/lemma6a_pilot_M3_xi0.2.log 2>&1
echo $? > $OUT/exit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $OUT/end.txt
