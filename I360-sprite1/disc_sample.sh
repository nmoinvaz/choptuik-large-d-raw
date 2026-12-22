#!/bin/bash
R=$HOME/raw360r/I360-win2/m7_cert015/cover/lemma6b1_runs_M7_cert015
S=$HOME/w360r/solver/proof/review_360/check_6b1_m7.py
O=$HOME/out360r/discs; mkdir -p $O; cd /tmp
one() { # row, discs
  nice -n 10 $HOME/venv/bin/python $S --inputs=$R --rows=$1 --discs=$2 --out=$O >> $O/sample_$3.log 2>&1; echo "row $1 discs $2 exit $?" >> $O/sample_$3.out; }
if [ "$1" = A ]; then one 21 0,7,13 A; one 19 0,7,13 A; one 17 0,8,15 A; one 15 0,8,15 A
else one 20 0,8,15 B; one 18 0,8,15 B; one 16 0,8,16 B
  nice -n 10 $HOME/venv/bin/python $S --inputs=$R --rows=21 --discs=13 --mutate=sign >> $O/sample_B.log 2>&1; echo "sign exit $?" >> $O/sample_B.out
  nice -n 10 $HOME/venv/bin/python $S --inputs=$R --rows=21 --discs=13 --r_scale=2 >> $O/sample_B.log 2>&1; echo "rscale2 exit $?" >> $O/sample_B.out
fi
