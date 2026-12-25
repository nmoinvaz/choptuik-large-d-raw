#!/bin/bash
# one ladder_reduce stage per call at M 48, each capped at 60 min
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof
prev=pilot/lr46/m32_h21.npz tail=13
for k in 13 15 17 19 21 23; do
  out=pilot/lr46/m48_h$k.npz
  start=$(date +%s)
  perl -e 'alarm shift; exec @ARGV' 3600 ./hp.sh ladder_reduce.py $prev $out --D=46 --M=48 --kf=$k --ks=500 --tail=$tail --quot=pilot/lr46/quot.json --threads=4 --show=1
  rc=$?
  echo "stage $k exit $rc after $(( $(date +%s) - start )) s"
  [ $rc -eq 0 ] && [ -f $out ] || break
  prev=$out tail=$k
done
