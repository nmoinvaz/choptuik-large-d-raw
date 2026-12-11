#!/bin/bash
# final analysis logs with exit codes, from solver/harmony/brownian with ~/venv active; O=~/outac22c
source ~/venv/bin/activate
cd ~/wac22c/solver/harmony/brownian
O=$HOME/outac22c; F=$O/final; NODES=${1:-$O/cc/c050_r040_M128_final.jsonl}
run() { name=$1; shift; echo "\$ $*" > $F/$name.log; nice -n 10 "$@" >> $F/$name.log 2>&1; echo "exit $?" >> $F/$name.log; }
# Part 1: shooting
run planted_sqrt      python series_reexpand.py 0.05 0.04 128 $NODES $O/an/planted_sqrt.csv --Kcap=125 --planted=sqrt
run planted_pair      python series_reexpand.py 0.05 0.04 128 $NODES $O/an/planted_pair.csv --Kcap=125 --planted=pair
run planted_shift5    python series_reexpand.py 0.05 0.04 128 $NODES $O/an/planted_shift.csv --Kcap=125 --planted=sqrt --mutate=shift
run planted_mut_node  python series_reexpand.py 0.05 0.04 128 $NODES $O/an/planted_node.csv --Kcap=125 --planted=sqrt --mutate=node
run planted_mut_geom  python series_reexpand.py 0.05 0.04 128 $NODES $O/an/planted_geom.csv --Kcap=125 --planted=sqrt --mutate=geom
run real_M128         python series_reexpand.py 0.05 0.04 128 $NODES $O/an/series_step4.csv --Kcap=125 --kmax=12 --subset_compare=$HOME/outac22b/an/three/b_0.05.csv --routeB=$O/hier/hierB.csv --routeB_err=$O/hier/hierC.csv
run dyadic_check_8    python dyadic_check.py $O/an/series_step4.csv --kmax=8
run dyadic_check_6    python dyadic_check.py $O/an/series_step4.csv --kmax=6
run dyadic_check_mut  python dyadic_check.py $O/an/series_step4.csv --kmax=6 --mutate=a4
