#!/bin/bash
cd ~/w1128b
for m in qmax nyq nomean strip0 signc rho centre unreduced; do
  nice -n 10 ~/venv/bin/python solver/lit_gaps_dss/slaving_review.py --fast=1 --mutate=$m > ~/out1128b/mut_$m.log 2>&1
  echo "partA $m exit $? : $(grep -c '^FAIL' ~/out1128b/mut_$m.log) checks fail"
done
for m in xder weightC theta gauge; do
  nice -n 10 ~/venv/bin/python solver/lit_gaps_dss/slaving_review.py --part=map --Ds=250,1000,4000,32000 --mutate=$m > ~/out1128b/mut_$m.log 2>&1
  echo "partB $m exit $? : $(grep -c '^FAIL' ~/out1128b/mut_$m.log) checks fail"
done
nice -n 10 ~/venv/bin/python solver/lit_gaps_dss/slaving_review.py --part=map --Ds=250,1000,4000,32000 > ~/out1128b/map_final.log 2>&1
echo "partB none exit $?"
