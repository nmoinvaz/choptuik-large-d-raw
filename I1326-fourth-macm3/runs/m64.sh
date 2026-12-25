#!/bin/bash
# after lr48.sh ends: one stage at M 64, kf 17, with the same tie as the M 48 kf 17 stage
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof
wait-arriba pid $1 || exit 1
start=$(date +%s)
perl -e 'alarm shift; exec @ARGV' 3600 ./hp.sh ladder_reduce.py pilot/lr46/m48_h15.npz pilot/lr46/m64_h17.npz --D=46 --M=64 --kf=17 --ks=500 --tail=15 --quot=pilot/lr46/quot.json --threads=3 --show=1
echo "M 64 stage exit $? after $(( $(date +%s) - start )) s"
