#!/bin/bash
# the 6a pilot as documented, with the code of 4e987d15 (the commit that stored lemma6a_pilot_M3_B.json); $1 = output folder, $2 = LOHNER_ORDER (unset for the default)
set -u
OUT=$1
SP=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
cd $SP/old4e/solver/proof || exit 9
echo 4e987d15 > $OUT/commit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $OUT/start.txt
export OPENBLAS_NUM_THREADS=1
if [ -n "${2:-}" ]; then export LOHNER_ORDER=$2; else unset LOHNER_ORDER; fi
nice -n 10 $HOME/Source/venv-i800/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.2 --rho=0.2 --verbose \
  --save-B=$OUT/lemma6a_pilot_M3_B.json --json=$OUT/lemma6a_pilot_M3_xi0.2.json > $OUT/lemma6a_pilot_M3_xi0.2.log 2>&1
echo $? > $OUT/exit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $OUT/end.txt
