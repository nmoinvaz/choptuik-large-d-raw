#!/bin/bash
# the unmutated run and the three mutations on the short path u* = 0.0072, z1 = 4.524881427043898e-3 against the author's tube_x1.json
cd ~/w364t/solver/proof
RAW=~/choptuik-large-d-raw/I364-labrev-sprite
AUTH=~/choptuik-large-d-raw/I364-labelflow-sprite
for m in none dropP stiff gen; do
  if [ $m = none ]; then MU=""; else MU="--mutate=$m"; fi
  nice -n 10 ~/venv/bin/python j1_labelflow_M3_rev.py flow --M=3 --ustar=0.0072 --z1=4.524881427043898e-3 --compare=$AUTH/tube_x1.json $MU > $RAW/mut_$m.log 2>&1
  echo "$m exit $?" >> $RAW/mut_exit.txt
done
echo done >> $RAW/mut_exit.txt
