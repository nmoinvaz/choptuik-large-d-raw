#!/bin/bash
# Part 2 logs: closed form, hierarchy, identification, real-D check
source ~/venv/bin/activate
cd ~/wac22c/solver/harmony/brownian
O=$HOME/outac22c; F=$O/final
run() { name=$1; shift; echo "\$ $*" > $F/$name.log; nice -n 10 "$@" >> $F/$name.log 2>&1; echo "exit $?" >> $F/$name.log; }
run symbolic           python large_d_symbolic.py
run symbolic_mut_geom  python large_d_symbolic.py --mutate=geom
run symbolic_mut_alpha1 python large_d_symbolic.py --mutate=alpha1
run hier_mut_geom      python large_d_hierarchy.py 6 500 600 64 0.5 --mutate=geom
run hier_mut_alpha1    python large_d_hierarchy.py 6 500 600 64 0.5 --mutate=alpha1
run identify           python identify_rational.py $O/hier/hierB2.csv $O/hier/hierC2.csv --tol=1e-40 --qmax=15 --csv=$F/alpha_max_rational.csv
run identify_mut       python identify_rational.py $O/hier/hierB2.csv $O/hier/hierC2.csv --tol=1e-40 --qmax=15 --mutate=digit
cp $F/alpha_max_rational.csv data/alpha_max_rational.csv
run realD              python check_series_realD.py
run realD_mut          python check_series_realD.py --mutate=a7
run pslq_a4            python large_d_pslq.py
run pslq_a4_mut        python large_d_pslq.py --mutate=digit
